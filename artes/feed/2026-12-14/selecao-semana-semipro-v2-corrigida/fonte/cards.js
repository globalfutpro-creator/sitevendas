const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD='node_modules/@fontsource/';
let css='';
for(const [fam,dir,ws] of [['Inter','inter',[400,500,600,700]],['Rajdhani','rajdhani',[500,600,700]],['Teko','teko',[500,600,700]]]) for(const w of ws){css+=`@font-face{font-family:'${fam}';font-weight:${w};font-style:normal;src:url(https://fonts.gstatic.com/x/${dir}-latin-${w}-normal.woff2) format('woff2');}\n`}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000},deviceScaleFactor:6});
await p.route(/fonts\.googleapis\.com/,r=>r.fulfill({status:200,contentType:'text/css',body:css}));
await p.route(/fonts\.gstatic\.com\/x\//,r=>{const f=r.request().url().split('/').pop();const dir=f.split('-latin')[0];r.fulfill({status:200,contentType:'font/woff2',body:fs.readFileSync(FD+dir+'/files/'+f)})});
await p.route(/flagcdn\.com/,r=>r.fulfill({status:200,contentType:'image/png',body:fs.readFileSync('br.png')}));
await p.goto('https://globalproesports.com/selecao-da-semana?semana=2026-12-07&campeonato=22',{waitUntil:'networkidle',timeout:90000});
await p.evaluate(()=>document.fonts.ready);await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,150))}});await p.evaluate(()=>{document.querySelectorAll('*').forEach(e=>{const ps=getComputedStyle(e).position;if((ps=='fixed'||ps=='sticky')&&!e.closest('.wsx-slot'))e.style.display='none'})});await p.waitForTimeout(2000);await p.waitForTimeout(1500);
const slots=await p.$$('.wsx-slot');fs.mkdirSync('cards',{recursive:true});
for(const s of slots){const name=(await s.textContent()).replace(/\s+/g," ").match(/·\s*(.+?)\s+—\s+Índice/)[1];const a=await s.$('a.weekly-selection-card');await a.scrollIntoViewIfNeeded();await p.waitForTimeout(300);
await a.screenshot({path:'cards/'+name.replace(/\s+/g,'_')+'.png',omitBackground:true,animations:'disabled'});console.log(name)}
await b.close()})();
