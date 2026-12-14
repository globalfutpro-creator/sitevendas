const {chromium}=require('playwright');const fs=require('fs');
const FD='node_modules/@fontsource/';
const b64=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');
const font=(fam,dir,w)=>`@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(FD+dir+'/files/'+dir+'-latin-'+w+'-normal.woff2').toString('base64')}) format('woff2');}`;
const CSS=[font('BC','barlow-condensed',600),font('BC','barlow-condensed',700),font('BC','barlow-condensed',800),font('IN','inter',500),font('IN','inter',600)].join('\n')+`
*{margin:0;padding:0;box-sizing:border-box}body{width:1440px;height:1800px;position:relative;overflow:hidden;font-family:BC;color:#fff}
.bg{position:absolute;inset:0}
.panel{position:absolute;border-radius:40px;border:1.5px solid rgba(190,180,255,.20);background:linear-gradient(180deg,rgba(255,255,255,.045) 0%,rgba(255,255,255,.045) 36%,rgba(10,8,38,.30) 36.2%,rgba(10,8,38,.38) 100%);box-shadow:0 20px 60px rgba(5,3,25,.35)}
.pill{display:inline-flex;align-items:center;height:46px;padding:0 20px;border:2.5px solid rgba(225,220,255,.9);border-radius:30px;font-weight:700;font-size:29px;letter-spacing:4.5px;color:#fff;line-height:1}
.pill.solid{background:#ecebff;color:#1b1446;border-color:#ecebff}
.name{font-weight:800;font-size:92px;line-height:1;letter-spacing:-.5px;text-shadow:0 6px 24px rgba(0,0,0,.45)}
.team{display:flex;align-items:center;gap:18px;font-family:IN;font-weight:500;font-size:34px;color:#ece9ff}
.team img{width:64px;height:64px;object-fit:contain}
.num{font-weight:800;line-height:.9;background:linear-gradient(180deg,#ffffff 30%,#b8b2ea 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 22px rgba(170,150,255,.45)) drop-shadow(0 6px 10px rgba(0,0,0,.4))}
.lab{font-weight:700;font-size:31px;letter-spacing:5px;color:#cdc8f2}
.card{position:absolute;filter:drop-shadow(0 18px 30px rgba(0,0,0,.5)) drop-shadow(0 0 18px rgba(150,130,255,.25))}
.abs{position:absolute}
.stat{position:absolute;width:130px;height:138px;border-radius:22px;border:1.5px solid rgba(190,180,255,.25);background:linear-gradient(180deg,rgba(255,255,255,.06) 0 46%,rgba(10,8,38,.35) 46.2%);text-align:center}
.stat b{display:block;font-weight:800;font-size:58px;margin-top:10px}.stat span{display:block;font-weight:700;font-size:26px;letter-spacing:4px;color:#d6d2f6;margin-top:12px}
`;
const C=n=>b64('cards/'+n+'.png'), L=n=>b64('L_'+n+'.png');
const card=(n,x,y,w)=>`<img class="card" src="${C(n)}" style="left:${x}px;top:${y}px;width:${w}px">`;
const S={};
S['02-ataque']=`
<div class="panel" style="left:88px;top:522px;width:1266px;height:544px"></div>
${card('JayKauZz',130,552,348)}
<div class="abs" style="left:537px;top:582px;display:flex;gap:14px"><span class="pill">ATA · 20 GOLS NA CARREIRA</span><span class="pill solid">★ LÍDER SEMANAL</span></div>
<div class="abs name" style="left:535px;top:648px">JayKauZz</div>
<div class="abs team" style="left:537px;top:752px"><img src="${L('evo')}">Evolution Team</div>
<div class="abs num" style="left:535px;top:852px;font-size:150px">16,20</div>
<div class="abs lab" style="left:541px;top:1008px">ÍNDICE SEMANAL</div>
<div class="panel" style="left:88px;top:1092px;width:1266px;height:544px"></div>
${card('wHenrico',962,1122,348)}
<div class="abs" style="left:147px;top:1152px"><span class="pill">ATA · 11 GOLS NA CARREIRA</span></div>
<div class="abs name" style="left:145px;top:1218px">wHenrico</div>
<div class="abs team" style="left:147px;top:1322px"><img src="${L('con')}">Connect</div>
<div class="abs num" style="left:145px;top:1422px;font-size:150px">14,70</div>
<div class="abs lab" style="left:151px;top:1578px">ÍNDICE SEMANAL</div>`;
const small=(n,x,name,logo,idx,pos)=>`${card(n,x,1030,280)}
<div class="abs" style="left:${x}px;top:1432px;width:280px;text-align:center"><div style="font-weight:800;font-size:46px;line-height:1;text-shadow:0 4px 14px rgba(0,0,0,.4)">${name}</div>
<div style="display:flex;justify-content:center;align-items:center;gap:12px;margin-top:20px"><img src="${L(logo)}" style="width:44px;height:44px;object-fit:contain"><span class="num" style="font-size:44px">${idx}</span></div>
<div class="lab" style="font-size:24px;letter-spacing:4px;margin-top:16px">${pos} · ÍNDICE</div></div>`;
S['03-meio-campo']=`
<div class="panel" style="left:88px;top:492px;width:1266px;height:494px"></div>
${card('AndreXD090',130,520,312)}
<div class="abs" style="left:497px;top:534px"><span class="pill solid">★ DESTAQUE DO MEIO</span></div>
<div class="abs name" style="left:495px;top:600px;font-size:86px">AndreXD090</div>
<div class="abs team" style="left:497px;top:700px"><span class="pill" style="height:40px;font-size:26px;padding:0 14px">MC</span><img src="${L('vibe')}">Vibe eSports</div>
<div class="abs num" style="right:130px;top:520px;font-size:120px;text-align:right">9,20</div>
<div class="abs lab" style="right:132px;top:665px">ÍNDICE</div>
<div class="stat" style="left:497px;top:800px"><b>16</b><span>GOL</span></div>
<div class="stat" style="left:641px;top:800px"><b>5</b><span>AST</span></div>
<div class="stat" style="left:785px;top:800px"><b>3</b><span>MVP</span></div>
<div class="stat" style="left:929px;top:800px"><b>7,4</b><span>NOTA</span></div>
${small('yHLD_18',88,'yHLD_18','evo','6,80','MC')}
${small('HaphazardMoney8',416,'HaphazardMoney8','blk','4,60','VOL')}
${small('Meireles2323',744,'Meireles2323','mx','0,50','ALA')}
${small('ySenna011',1072,'ySenna011','arm','0,00','ALA')}`;
const zag=(n,x,name,logo,team,idx)=>`${card(n,x,518,334)}
<div class="abs" style="left:${x-40}px;top:996px;width:414px;text-align:center"><div style="font-weight:800;font-size:50px;line-height:1;text-shadow:0 4px 14px rgba(0,0,0,.4)">${name}</div>
<div class="team" style="justify-content:center;font-size:24px;margin-top:22px;gap:12px"><img src="${L(logo)}" style="width:42px;height:42px">${team}</div>
<div class="num" style="font-size:64px;margin-top:18px">${idx}</div></div>`;
S['04-defesa']=`
${zag('TheGordoX77',87,'TheGordoX77','evo','Evolution Team','4,60')}
${zag('BaloDeus45',553,'BaloDeus45','evo','Evolution Team','1,80')}
${zag('BNZ_LeoReis',1020,'BNZ_LeoReis','arm','Clube Armenio','1,50')}
<div class="panel" style="left:88px;top:1287px;width:1266px;height:348px"></div>
${card('casticini_gk',124,1307,220)}
<div class="abs" style="left:393px;top:1322px"><span class="pill">GOLEIRO</span></div>
<div class="abs name" style="left:392px;top:1382px;font-size:76px">casticini gk</div>
<div class="abs team" style="left:393px;top:1468px"><img src="${L('cri')}">Criciuma ES</div>
<div class="abs num" style="right:130px;top:1335px;font-size:120px;text-align:right">2,70</div>
<div class="abs lab" style="right:132px;top:1478px">ÍNDICE SEMANAL</div>
<div class="abs" style="right:130px;top:1534px;display:flex;gap:14px">
${[['NOTA','6,3'],['JOGOS','17'],['MVP','0']].map(([a,v])=>`<div style="width:128px;height:70px;border-radius:18px;border:1.5px solid rgba(190,180,255,.25);background:rgba(10,8,38,.35);display:flex;align-items:center;justify-content:space-between;padding:0 14px"><span class="lab" style="font-size:22px;letter-spacing:3px">${a}</span><b style="font-weight:800;font-size:38px">${v}</b></div>`).join('')}</div>`;
const tm=(x,y,logo,name,q)=>`<div class="panel" style="left:${x}px;top:${y}px;width:281px;height:318px;border-radius:30px"></div>
<div class="abs" style="left:${x}px;top:${y}px;width:281px;text-align:center"><img src="${L(logo)}" style="width:160px;height:160px;object-fit:contain;margin-top:26px"><div style="font-family:IN;font-weight:500;font-size:24px;color:#ece9ff;margin-top:14px">${name}</div><div class="lab" style="font-size:27px;letter-spacing:3.5px;margin-top:14px;color:#c9c2ff">${q} NA SELEÇÃO</div></div>`;
const box=(x,v,l)=>`<div class="panel" style="left:${x}px;top:1222px;width:296px;height:140px;border-radius:20px"></div><div class="abs" style="left:${x}px;top:1228px;width:296px;text-align:center"><div style="font-weight:800;font-size:58px">${v}</div><div class="lab" style="font-size:22px;letter-spacing:4px;margin-top:12px;color:#d6d2f6">${l}</div></div>`;
S['05-numeros-e-site']=`
${tm(128,518,'evo','Evolution Team',4)}${tm(429,518,'arm','Clube Armenio',2)}${tm(730,518,'cri','Criciuma ES',1)}${tm(1031,518,'mx','MX GAMING',1)}
${tm(279,860,'vibe','Vibe eSports',1)}${tm(580,860,'blk','BLK ESPORTS',1)}${tm(881,860,'con','Connect',1)}
${box(87,'5,7','NOTA MÉDIA')}${box(403,'16,2','MAIOR NOTA')}${box(719,'7','EQUIPES')}${box(1035,'57','JOGOS ANALISADOS')}
<div class="panel" style="left:88px;top:1404px;width:1266px;height:198px;border-radius:32px;border:2px solid rgba(225,220,255,.55)"></div>
<div class="abs" style="left:88px;top:1438px;width:1266px;text-align:center;font-weight:800;font-size:44px;letter-spacing:2px">VEJA OS CARDS E A SELEÇÃO COMPLETA</div>
<img class="abs" src="${b64('url.png')}" style="left:${260}px;top:1500px">`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1800}});
for(const k of (process.argv[2]?[process.argv[2]]:Object.keys(S))){await p.setContent(`<html><head><style>${CSS}</style></head><body><img class="bg" src="${b64('base-'+k+'.png')}">${S[k]}</body></html>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'out/'+k+'.png'});console.log(k)}
await b.close()})();
