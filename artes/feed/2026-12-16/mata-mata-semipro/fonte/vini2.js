const {A,T,css,pano,fs}=require('./lib');const {chromium}=require('playwright');const cp=require('child_process');
const W=1080,TH=3840;A.c1912='data:image/png;base64,'+fs.readFileSync('c_1912.png').toString('base64');
// fundo alto: emenda 2 faixas cor azul/magenta embaixo -> violeta/escuro no topo (taça)
const tall=`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="${TH}"><defs><linearGradient id="h"><stop offset=".05" stop-color="#1633e6"/><stop offset=".5" stop-color="#5a20c2"/><stop offset=".95" stop-color="#c8117f"/></linearGradient><linearGradient id="t" x2="0" y2="1"><stop offset="0" stop-color="#150a52" stop-opacity=".95"/><stop offset=".35" stop-color="#2a1490" stop-opacity=".6"/><stop offset=".75" stop-color="#05041c" stop-opacity=".05"/><stop offset="1" stop-color="#05041c" stop-opacity=".5"/></linearGradient><radialGradient id="c" cx=".5" cy=".13" r=".6" gradientTransform="translate(0 0)"><stop offset="0" stop-color="#8a6bff" stop-opacity=".55"/><stop offset="1" stop-color="#8a6bff" stop-opacity="0"/></radialGradient><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 -.22"/></filter></defs><rect width="100%" height="100%" fill="url(#h)"/><rect width="100%" height="100%" fill="url(#t)"/><rect width="1080" height="1500" fill="url(#c)"/>
<g fill="none" stroke-width="112">${['#04031a;.24;16','#ffffff;.07;0'].map(s=>{const [c,o,d]=s.split(';');return `<path transform="translate(${d} ${d})" stroke="${c}" stroke-opacity="${o}" d="M-40 3500H260V2500H540M1120 3500H820V2500H540M540 2560V1500M-40 1900H220V1180H540M1120 1900H860V1180H540"/>`}).join('')}</g><rect width="100%" height="100%" filter="url(#n)" opacity=".16"/></svg>`;
// chave vertical no fundo alto: equipes y~3300, vagas 2750, semis 2300, final 1500, taça ~700
const P=[[160,400],[680,920]];const ks=[['vibe','valhalla','evolution','cabuloso'],['connect','armenio','joga10','criciuma']];
// 4 confrontos: painéis em 2 alturas de cada lado (x centro 290/790)
const L=[];const cx=[290,790],yq=[3330,2730];// painéis 440x300
const lines=`M290 3180V2880M790 3180V2880 M290 2580V2180H540M790 2580V2180H540 M540 2180V1250`;
const svgL=(f)=>`<svg class="abs" style="left:0;top:0" width="1080" height="${TH}" fill="none">${f}</svg>`;
const J=[];const add=(n,w,h,html,jpg)=>J.push([n,w,h,html,jpg]);
add('02-fundo-alto-2160x7680',1080,TH,tall,1);
add('03a-linhas-apagadas-2160x7680',1080,TH,svgL(`<path d="${lines}" stroke="#fff" stroke-opacity=".35" stroke-width="5"/>`));
add('03b-linhas-acesas-2160x7680',1080,TH,svgL(`<path d="${lines}" stroke="#b9c6ff" stroke-opacity=".35" stroke-width="26" style="filter:blur(12px)"/><path d="${lines}" stroke="#fff" stroke-width="8"/>`));
const tie=['vibe-x-valhalla','evolution-x-cabuloso','connect-x-clube-armenio','joga10-x-criciuma'];
tie.forEach((t,i)=>{const m=i>1;add(`05-painel-vazio-${i+1}-${t}`,480,300,`<div class="abs" style="left:20px;top:20px;width:440px;height:260px;background:#0a0726d0;border-${m?'right':'left'}:10px solid ${m?'#ff4fae':'#5f7bff'};box-shadow:inset 0 0 0 2px #ffffff30"></div><div class="abs" style="left:239px;top:62px;width:2px;height:176px;background:#ffffff55"></div>`)});
for(const k in T)add('04-escudo-'+k,512,512,`<img src="${A[k]}" style="width:512px;height:512px;object-fit:contain">`);
add('06a-card-jaykauzz',860,1180,`<img class="card" src="data:image/png;base64,${fs.readFileSync("cards/153.png").toString("base64")}" style="width:780px;margin:30px 40px">`);
add('06b-card-wdonnati-sem-foto-no-site',860,1180,`<img class="card" src="data:image/png;base64,${fs.readFileSync("cards/1912.png").toString("base64")}" style="width:780px;margin:30px 40px">`);
const let_=(n,h)=>add('07-'+n,1080,1920,`<div class="abs" style="left:0;right:0;top:0;height:1920px;display:flex;flex-direction:column;justify-content:center;text-align:center">${h}</div>`);
let_('letra-20-comecaram',`<div class="ti" style="font-size:164px;line-height:1;white-space:nowrap">20 começaram.<br><span class="pr">Só 8 ficaram.</span></div>`);
let_('letra-mata-mata',`<div class="ti" style="font-size:230px;line-height:.9"><span class="pr">Mata-mata</span></div><div class="ti" style="font-size:96px;margin-top:14px">Division Semi-Pro</div>`);
let_('letra-quinta-22h10',`<div class="ti" style="font-size:200px;line-height:.9">Quinta, 17/12</div><div class="ti" style="font-size:280px;line-height:.95;margin-top:34px"><span class="pr">22h10</span></div>`);
let_('letra-quem-leva',`<div class="ti" style="font-size:250px;line-height:.9"><span class="pr">Quem leva?</span></div><div class="ti" style="font-size:130px;margin-top:14px">Comenta</div>`);
let_('letra-jaykauzz-17-gols',`<div style="font:900 130px/1 BS">JayKauZz</div><div class="ti" style="font-size:230px;line-height:1"><span class="pr">17 gols</span></div><div class="k" style="font-size:46px">artilheiro da Semi-Pro</div>`);
let_('letra-wdonnati-11-assistencias',`<div style="font:900 130px/1 BS">wDONNATI</div><div class="ti" style="font-size:170px;line-height:1.12;white-space:nowrap"><span class="pr">11 assistências</span></div><div class="k" style="font-size:46px">líder da Semi-Pro</div>`);
add('08a-trofeu-semipro',707,1000,`<img src="${A.trofeu}">`);
add('08b-logo-global',1000,386,`<img src="${A.global}">`);add('08c-logo-ulisses-tv',398,324,`<img src="${A.ulisses}">`);add('08d-logo-fc27',1676,396,`<img src="${A.fc27}">`);
const capa=`<div class="abs" style="left:0;top:-480px">${tall}</div><div class="hd" style="top:250px">${require('./lib').hd.replace(/^<div class="hd">|<\/div>$/g,'')}</div>
<div class="abs" style="left:0;right:0;top:400px;text-align:center"><div class="ti" style="font-size:208px;line-height:.88"><span class="pr">Mata-mata</span></div><div class="ti" style="font-size:98px;margin-top:8px">Division Semi-Pro</div></div>
<img class="abs card" src="${A.c153}" style="width:430px;left:60px;top:800px"><img class="abs card" src="${A.c2278}" style="width:430px;right:60px;top:800px">
<div class="abs" style="left:0;right:0;top:1440px;text-align:center"><div class="ti" style="font-size:130px">Só 8 ficaram</div><div class="k" style="font-size:44px;margin-top:8px">Quinta, 17/12, às 22h10</div></div>`;
add('09-capa-reels',1080,1920,capa,1);
(async()=>{const b=await chromium.launch();fs.mkdirSync('v2',{recursive:true});const D=n=>/^0[48]/.test(n)?1:2;
for(const [n,w,h,html,jpg] of J){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:D(n)});await p.setContent(`<style>${css}</style><div class="f" style="width:${w}px;height:${h}px">${html}</div>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot(jpg?{path:`v2/${n}.jpg`,type:'jpeg',quality:94}:{path:`v2/${n}.png`,omitBackground:true});await p.close()}
await b.close()})()
