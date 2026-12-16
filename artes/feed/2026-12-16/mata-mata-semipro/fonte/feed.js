const {A,T,Q,css,hd,bg}=require('./lib');
const im=(k,s,x='')=>`<img class="cr" src="${A[k]}" style="width:${s}px;height:${s}px;${x}">`;
const foot=(l,r)=>`<div class="abs k" style="left:60px;right:60px;bottom:50px;display:flex;justify-content:space-between;font-size:29px;font-weight:600"><span>${l}</span><span>${r}</span></div>`;
// trilhos da capa: card -> taça
const rail=`<svg class="abs" style="left:0;top:0" width="1080" height="1350" fill="none"><g stroke="#ffffff" stroke-opacity=".38" stroke-width="4"><path id="ra" d="M230 1078V1128H540V1010"/><path id="rb" d="M850 1078V1128H540V1010"/></g><g stroke="#fff" stroke-width="7" stroke-linecap="square"><path class="pu" pathLength="100" stroke-dasharray="14 200" stroke-dashoffset="14" d="M230 1078V1128H540V1010"/><path class="pu" pathLength="100" stroke-dasharray="14 200" stroke-dashoffset="14" d="M850 1078V1128H540V1010"/></g></svg>`;
const s1=`${bg(0)}${hd}
<div class="abs" style="left:0;right:0;top:172px;text-align:center"><div class="k" style="font-size:36px;font-weight:600">Mata-mata da Division Semi-Pro</div>
<div class="ti" style="font-size:176px;line-height:.86;margin-top:16px">Oito entram.<br><span class="pr">Uma levanta.</span></div></div>
${rail}
<img id="tr" class="abs" src="${A.trofeu}" style="width:306px;left:387px;top:590px;filter:drop-shadow(0 24px 30px #000a)">
<div id="sh" class="abs" style="width:306px;height:433px;left:387px;top:590px;-webkit-mask:url(${A.trofeu}) 0 0/306px 433px no-repeat;background:linear-gradient(105deg,transparent 42%,#ffffffb0 50%,transparent 58%) 0 0/300% 100% no-repeat;background-position:150% 0"></div>
<img class="abs card" id="ca" src="${A.c153}" style="width:332px;left:60px;top:590px"><img class="abs card" id="cb" src="${A.c2278}" style="width:332px;right:60px;top:590px">
<div class="abs" style="left:60px;right:60px;top:1152px;display:flex;justify-content:space-between;text-align:center"><div style="width:332px"><b style="font:900 70px/1 BS">17 gols</b><div class="k" style="margin-top:4px">nesta Semi-Pro</div></div><div style="width:332px"><b style="font:900 70px/1 BS">Quinta</b><div class="k" style="margin-top:4px">17/12, às 22h10</div></div><div style="width:332px"><b style="font:900 70px/1 BS">15 gols</b><div class="k" style="margin-top:4px">nesta Semi-Pro</div></div></div>`;
// chave vertical
const tw=222,gp=24,x0=60;const X=i=>x0+i*(tw+gp);
const tile=(k,i,y)=>`<div class="abs" style="left:${X(i)}px;top:${y}px;width:${tw}px;height:200px;background:#0a0726b8;border:2px solid #ffffff40;text-align:center;padding-top:12px">${im(k,122)}<div style="font:800 32px/1 SC;margin-top:10px;white-space:nowrap">${T[k][0]}</div><div class="abs" style="left:10px;top:8px;font:900 34px/1 BS;opacity:.9">${T[k][1]}</div></div>`;
const semi=(cx,y,t)=>`<div class="abs" style="left:${cx-150}px;top:${y}px;width:300px;height:64px;background:#fff;color:#1a0d52;font:800 32px/62px SC;text-align:center">${t}</div>`;
const c=[X(0)+tw/2,X(1)+tw/2,X(2)+tw/2,X(3)+tw/2],m1=(c[0]+c[1])/2,m2=(c[2]+c[3])/2;
function chave(y0){const a=y0+200,b=a+34,s=b+30,e=s+64,cy=e+30; // topo
 const ce=cy+300, s2=ce+30, e2=s2+64, b2=e2+30, t2=b2+34;
 const L=`<svg class="abs" style="left:0;top:0" width="1080" height="1920" fill="none" stroke="#fff" stroke-width="4"><path d="M${c[0]} ${a}V${b}H${c[1]}V${a}M${m1} ${b}V${s}M${c[2]} ${a}V${b}H${c[3]}V${a}M${m2} ${b}V${s}M${m1} ${e}V${cy+150}H330M${m2} ${e}V${cy+150}H750
 M${m1} ${s2}V${cy+150}M${m2} ${s2}V${cy+150}M${m1} ${e2}V${b2}M${c[0]} ${t2}V${b2}H${c[1]}V${t2}M${m2} ${e2}V${b2}M${c[2]} ${t2}V${b2}H${c[3]}V${t2}"/></svg>`;return {L,s,cy,s2,t2}}
// chave horizontal-espelhada: lado azul à esquerda, lado magenta à direita
function chaveLR(y0,H){const w=270,h=114,g=16,G=52;const col=(ks,left)=>ks.map((k,i)=>{const y=y0+i*(h+g)+(i>1?G:0);return `<div class="abs" style="${left?'left':'right'}:60px;top:${y}px;width:${w}px;height:${h}px;background:#0a0726b8;border-${left?'left':'right'}:8px solid ${left?'#5f7bff':'#ff4fae'};display:flex;${left?'':'flex-direction:row-reverse;'}align-items:center;gap:12px;padding:0 12px">${im(k,88)}<div style="text-align:${left?'left':'right'}"><div style="font:800 33px/1 SC">${T[k][0].replace(' ','<br>')}</div></div></div>`}).join('');
 const yc=i=>y0+i*(h+g)+(i>1?G:0)+h/2;const p1=(yc(0)+yc(1))/2,p2=(yc(2)+yc(3))/2,mid=(p1+p2)/2;
 const half=(s)=>{const X=v=>s>0?v:1080-v;return `M${X(330)} ${yc(0)}H${X(352)}V${yc(1)}H${X(330)}M${X(330)} ${yc(2)}H${X(352)}V${yc(3)}H${X(330)}M${X(352)} ${p1}H${X(374)}M${X(352)} ${p2}H${X(374)}M${X(435)} ${p1+46}V${p2-46}`};
 const sm=(l,y)=>`<div class="abs" style="${l?'left':'right'}:374px;top:${y-46}px;width:122px;height:92px;background:#fff;color:#1a0d52;text-align:center;font:800 27px/30px SC;padding-top:16px">A<br>definir</div>`;
 return {mid,p1,p2,end:yc(3)+h/2,h:`<svg class="abs" style="left:0;top:0" width="1080" height="1920" fill="none" stroke="#fff" stroke-width="4"><path d="${half(1)}${half(-1)}"/></svg>${col(['vibe','valhalla','evolution','cabuloso'],1)}${col(['connect','armenio','joga10','criciuma'],0)}${sm(1,p1)}${sm(1,p2)}${sm(0,p1)}${sm(0,p2)}`}}
const K=chave(362);
const chaveV=(y0)=>{const K=chave(y0);return `${K.L}${['vibe','valhalla','evolution','cabuloso'].map((k,i)=>tile(k,i,y0)).join('')}${semi(m1,K.s,'Semifinal')}${semi(m2,K.s,'Semifinal')}
<img class="abs" src="${A.trofeu}" style="height:300px;left:434px;top:${K.cy}px;filter:drop-shadow(0 16px 24px #000a)">`};
// slide 2: duas metades horizontais + final embaixo com taça
const B=chaveLR(388);
const s2=`${bg(1)}${hd}
<div class="abs" style="left:60px;top:168px"><div class="ti" style="font-size:126px;white-space:nowrap">A chave até a <span class="pr">taça</span></div><div class="k" style="margin-top:10px;font-size:35px;font-weight:600">Quartas na quinta, 17/12: ida às 22h10, volta às 22h40</div></div>
${B.h}
<svg class="abs" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="#fff" stroke-width="4"><path d="M435 ${B.mid}H645"/><path d="M540 ${B.mid}V930"/></svg>
${[[435,'Semi 1'],[645,'Semi 2']].map(v=>`<div class="abs" style="left:${v[0]-56}px;top:${B.mid-25}px;width:112px;height:50px;background:#1a0d52;border:3px solid #fff;font:800 29px/43px SC;text-align:center">${v[1]}</div>`).join('')}<div class="abs" style="left:60px;right:60px;top:1010px;height:262px;background:#0a0726b8;border-top:8px solid #fff"></div>
<img class="abs" src="${A.trofeu}" style="height:340px;left:420px;top:910px;filter:drop-shadow(0 16px 24px #000a)">
<div class="abs" style="left:60px;width:360px;top:1070px;text-align:center"><div style="font:900 84px/.95 BS">FINAL</div><div class="k" style="margin-top:8px">duas vagas em aberto</div></div>
<div class="abs" style="right:60px;width:360px;top:1070px;text-align:center"><div style="font:900 84px/.95 BS">CAMPEÃ</div><div class="k" style="margin-top:8px">a taça espera por ela</div></div>`;
const stat=(s)=>`<div style="display:flex;justify-content:center;gap:26px;margin-top:14px">${[[s[1],s[1]==1?'gol':'gols'],[s[2],s[2]==1?'assistência':'assistências'],[s[0],'jogos']].filter(v=>v[0]!==null).map(v=>`<div style="text-align:center"><div style="font:900 70px/.9 BS">${v[0]}</div><div style="font:600 27px/1.1 SC">${v[1]}</div></div>`).join('')}</div>`;
const side=(k,l,top)=>`<div class="abs" style="${l?'left':'right'}:60px;width:456px;top:${top}px;display:flex;align-items:center;gap:14px;${l?'':'flex-direction:row-reverse;text-align:right'}">${im(k,96)}<div><div style="font:900 54px/.95 BS;white-space:nowrap">${T[k][0]}</div><div class="k" style="font-size:28px;font-weight:600;margin-top:2px">${T[k][1]} na liga</div></div></div>`;
const duel=(q)=>`${side(q.a,1,422)}${side(q.b,0,422)}
<img class="abs card" src="${A['c'+q.ca]}" style="width:420px;left:78px;top:536px"><img class="abs card" src="${A['c'+q.cb]}" style="width:420px;right:78px;top:536px">
<div class="abs" style="left:78px;width:420px;top:1126px">${stat(q.sa)}</div><div class="abs" style="right:78px;width:420px;top:1126px">${stat(q.sb)}</div>
<div class="abs" style="left:539px;top:1150px;width:2px;height:92px;background:#ffffff66"></div>`;
const sq=(q,i)=>`${bg(i+2)}${hd}<div class="abs" style="left:60px;right:60px;top:146px"><div class="ti" style="font-size:100px;line-height:1.0;white-space:nowrap">${q.t[0]}<br><span class="pr">${q.t[1]}</span></div><div class="k" style="font-size:34px;font-weight:600;margin-top:8px">${q.s}</div></div>
${duel(q)}${foot('Gols e jogos só desta Semi-Pro','Quinta, 17/12, 22h10 e 22h40')}`;
const s7=`${bg(6)}${hd}<div class="abs" style="left:0;right:0;top:166px;text-align:center"><div class="ti" style="font-size:168px;line-height:.86">Crava aí:<br><span class="pr">quem levanta?</span></div></div>
<img class="abs" src="${A.trofeu}" style="height:640px;left:314px;top:486px;filter:drop-shadow(0 26px 36px #000b)">
${[['vibe','valhalla','evolution','cabuloso'],['connect','armenio','joga10','criciuma']].map((c,j)=>c.map((k,i)=>`<div class="abs" style="${j?'right':'left'}:60px;top:${500+i*158}px;width:240px;text-align:center">${im(k,112)}<div style="font:800 32px/1 SC;margin-top:4px">${T[k][0]}</div></div>`).join('')).join('')}
<div class="abs" style="left:60px;right:60px;top:1164px;text-align:center"><div style="font:900 66px/1 BS">Comenta a equipe e o placar</div><div class="k" style="margin-top:10px;font-weight:600">Quinta, 17/12: ida às 22h10, volta às 22h40. globalproesports.com</div></div>`;
module.exports={S:[s1,s2,...Q.map(sq),s7],duel,im,stat,side,chaveLR,rail};
if(require.main===module)(async()=>{const {chromium}=require('playwright');const b=await chromium.launch();const D=+process.argv[2]||1;const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:D});
const only=process.argv[3]?process.argv[3].split(',').map(Number):[1,2,3,4,5,6,7];
for(const i of only){await p.setContent(`<style>${css}</style><div class="f" style="width:1080px;height:1350px">${module.exports.S[i-1]}</div>`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`out/${i}@${D}.png`})}await b.close()})();
