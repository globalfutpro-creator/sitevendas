const {chromium}=require('playwright');const fs=require('fs');const FD='node_modules/@fontsource/';
let css='';for(const [fam,dir,ws] of [['Inter','inter',[400,500,600,700,800]],['Rajdhani','rajdhani',[500,600,700]],['Teko','teko',[500,600,700]],['Sora','sora',[400,600,700,800]]])for(const w of ws)css+=`@font-face{font-family:'${fam}';font-weight:${w};src:url(https://fonts.gstatic.com/x/${dir}-latin-${w}-normal.woff2) format('woff2');}\n`;
const ids=['1015','2502'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000},deviceScaleFactor:5});
await p.route(/fonts\.googleapis\.com/,r=>r.fulfill({status:200,contentType:'text/css',body:css}));
await p.route(/fonts\.gstatic\.com\/x\//,r=>{const f=r.request().url().split('/').pop();r.fulfill({status:200,contentType:'font/woff2',headers:{'access-control-allow-origin':'*'},body:fs.readFileSync(FD+f.split('-latin')[0]+'/files/'+f)})});
await p.route(/flagcdn\.com/,r=>r.fulfill({status:200,contentType:'image/svg+xml',body:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 28" width="40" height="28"><rect width="40" height="28" fill="#009739"/><path d="M20 3 36 14 20 25 4 14z" fill="#FEDD00"/><circle cx="20" cy="14" r="6" fill="#012169"/></svg>'}));
fs.mkdirSync('cards',{recursive:true});
for(const id of ids){if(fs.existsSync('cards/'+id+'.png'))continue;let ok=0;for(let t=0;t<3&&!ok;t++)await p.goto('https://globalproesports.com/player-info/'+id,{waitUntil:'commit',timeout:15000}).then(()=>ok=1).catch(()=>{});await p.waitForSelector('article.gpc',{timeout:15000}).catch(()=>{});await p.waitForTimeout(2500);await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const c=[...document.querySelectorAll('article.gpc')].sort((a,b)=>b.offsetWidth-a.offsetWidth)[0];if(!c)return null;
 let w=c;document.querySelectorAll('[data-x]').forEach(e=>e.removeAttribute('data-x'));
 const k=c.cloneNode(true);const W=c.offsetWidth,H=c.offsetHeight;c.setAttribute('data-x',1);
 // isola: esconde tudo menos o card
 const st=document.createElement('style');st.textContent='*{visibility:hidden!important} html,body{background:transparent!important} [data-x],[data-x] *{visibility:visible!important}';document.head.append(st);c.scrollIntoView({block:'center'});return [W,H]});
await p.waitForTimeout(700);const c=await p.$('[data-x]');if(!c){console.log(id,'sem');continue}
await c.screenshot({path:'cards/'+id+'.png',omitBackground:true,animations:'disabled'});console.log(id,r)}
await b.close()})()
