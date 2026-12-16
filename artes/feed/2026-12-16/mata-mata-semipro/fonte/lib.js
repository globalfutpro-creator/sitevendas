const fs=require('fs');const R='/tmp/w/';const u=(f,m='image/png')=>`data:${m};base64,`+fs.readFileSync(R+f).toString('base64');
const ff=(n,d,w)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(${u(`node_modules/@fontsource/${d}/files/${d}-latin-${w}-normal.woff2`,'font/woff2')})}`;
const A={};for(const n of ['vibe','joga10','connect','evolution','cabuloso','armenio','criciuma','valhalla','trofeu','global','ulisses','fc27'])A[n]=u('as/'+n+'.png');
for(const i of [419,2463,153,2630,1015,1197,2562,2278])A['c'+i]=u('c_'+i+'.png');
const T={vibe:['Vibe eSports','1º'],valhalla:['Valhalla Club','8º'],evolution:['Evolution Team','4º'],cabuloso:['Cabuloso ES','5º'],connect:['Connect','3º'],armenio:['Clube Armenio','6º'],joga10:['JOGA10 ES','2º'],criciuma:['Criciuma ES','7º']};
const Q=[
 {a:'vibe',b:'valhalla',ca:419,cb:2463,na:'AndreXD090',nb:'TTK-Leo_Erick',sa:[19,11,5],sb:[17,9,3],t:['A LÍDER CONTRA','A ÚLTIMA VAGA'],s:'47 pontos na liga de um lado, 34 do outro',c:'az'},
 {a:'evolution',b:'cabuloso',ca:153,cb:2630,na:'JayKauZz',nb:'wFerreira_CRF',sa:[15,17,9],sb:[9,3,1],t:['O MELHOR ATAQUE','CONTRA A MURALHA'],s:'Evolution fez 53 gols. Cabuloso só sofreu 15',c:'az'},
 {a:'connect',b:'armenio',ca:1015,cb:1197,na:'zKratosTheSatxn',nb:'lBugado',sa:[15,1,null],sb:[15,7,5],t:['3º CONTRA 6º','SALDO QUASE IGUAL'],s:'Connect fechou a liga com +22, Clube Armenio com +25',c:'mg'},
 {a:'joga10',b:'criciuma',ca:2562,cb:2278,na:'Dieguinho01_',nb:'luccaisgod',sa:[18,10,5],sb:[13,15,5],t:['DUAS EQUIPES','82 GOLS NA LIGA'],s:'JOGA10 marcou 43, Criciuma marcou 39',c:'mg'}];
const css=`${ff('BS','big-shoulders-display',900)}${ff('BS','big-shoulders-display',800)}${ff('SC','saira-condensed',500)}${ff('SC','saira-condensed',600)}${ff('SC','saira-condensed',700)}${ff('SC','saira-condensed',800)}
*{box-sizing:border-box;margin:0;padding:0}body{background:transparent;font-family:SC;color:#fff;-webkit-font-smoothing:antialiased}
.f{position:relative;overflow:hidden}.abs{position:absolute}
.ti{font:900 112px/.9 BS;letter-spacing:-.5px;text-transform:uppercase}
.pr{background:linear-gradient(180deg,#fff 8%,#dfe3f0 45%,#a9b0c8 62%,#f2f4fb 95%);-webkit-background-clip:text;color:transparent}
.hd{position:absolute;left:60px;right:60px;top:52px;height:74px;display:flex;align-items:center;justify-content:space-between}
.hd .l{display:flex;align-items:center;gap:20px}.hd i{width:2px;height:54px;background:#ffffff88}
.k{font:700 31px/1 SC;letter-spacing:.5px}
.cr{object-fit:contain;filter:drop-shadow(0 6px 14px #0007)}
.card{border-radius:6.4%/4.6%;filter:drop-shadow(0 22px 34px #0009)}`;
const hd=`<div class="hd"><div class="l"><img src="${A.global}" style="height:66px"><i></i><img src="${A.ulisses}" style="height:72px"></div><img src="${A.fc27}" style="height:40px"></div>`;
// fundo panorâmico: 7 lâminas. cor corre azul>magenta>azul>magenta>violeta; a chave gigante atravessa tudo
function pano(W,H,n){const tot=W*n,y=H/1350;const ch=[];
 // trilhos da chave, contínuos entre lâminas
 const P=(a,b,c,d)=>`M${a} ${b*y}H${c}V${d*y}`;
 let d='';for(let i=0;i<n;i++){const x=i*W;const up=i%2==0;d+=`M${x-40} ${(up?250:1130)*y}H${x+W*.62}V${(up?1130:250)*y}H${x+W+40}`;d+=`M${x-40} ${(up?760:560)*y}H${x+W*.3}`}
 return `<svg xmlns="http://www.w3.org/2000/svg" width="${tot}" height="${H}" style="position:absolute;top:0"><defs>
 <linearGradient id="g" x1="0" x2="1">${(n==7?[[0,'#1633e6'],[.05,'#2a2bd6'],[.095,'#a3168f'],[.143,'#c01283'],[.2,'#5a22c4'],[.286,'#1438ea'],[.42,'#1a2fe0'],[.545,'#6a1fc0'],[.62,'#c8117f'],[.8,'#b81488'],[.9,'#5b21bd'],[1,'#3a1fb0']]:[[0,'#1633e6'],[.5,'#5f20c0'],[1,'#c8117f']]).map(s=>`<stop offset="${s[0]}" stop-color="${s[1]}"/>`).join('')}</linearGradient>
 <linearGradient id="v" x2="0" y2="1"><stop offset="0" stop-color="#05041c" stop-opacity=".62"/><stop offset=".38" stop-color="#05041c" stop-opacity=".12"/><stop offset=".7" stop-color="#05041c" stop-opacity=".2"/><stop offset="1" stop-color="#05041c" stop-opacity=".78"/></linearGradient>
 <filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 -.22"/></filter></defs>
 <rect width="100%" height="100%" fill="url(#g)"/>
 <g fill="none" stroke-linejoin="miter"><path d="${d}" stroke="#04031a" stroke-opacity=".26" stroke-width="112" transform="translate(16 20)"/><path d="${d}" stroke="#fff" stroke-opacity=".075" stroke-width="112"/><path d="${d}" stroke="#fff" stroke-opacity=".10" stroke-width="3"/></g>
 <rect width="100%" height="100%" fill="url(#v)"/><rect width="100%" height="100%" filter="url(#n)" opacity=".16"/></svg>`}
const bg=(i,W=1080,H=1350,n=7)=>`<div class="abs" style="left:${-i*W}px;top:0">${pano(W,H,n)}</div>`;
module.exports={A,T,Q,css,hd,bg,pano,fs};
