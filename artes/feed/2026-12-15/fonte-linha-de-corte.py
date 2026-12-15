import asyncio,sys
from playwright.async_api import async_playwright
L=[(0,1035),(1080,945),(2160,945),(3240,945),(4320,1010)]
pts=' '.join(f'{x},{y}' for x,y in L)
def yat(x):
    for (a,b),(c,d) in zip(L,L[1:]):
        if a<=x<=c: return b+(d-b)*(x-a)/(c-a)
def head(n): return f'''<div class="tab"><img src="global-horizontal.png" style="height:56px"><i></i><img src="ulisses-tv.png" style="height:78px"></div>
<div class="tab" style="left:auto;right:56px;padding:14px 26px 8px"><img src="fcdark.png" style="height:46px"></div>'''
def foot(t): return f'<div class="foot"><span>@globalproesports</span><span class="m">{t}</span><span>@ulissescostatv</span></div>'
def row(pos,k,n,pts_,sg,dark=False,y=0): return f'''<div class="row {'dk' if dark else ''}" style="top:{y}px"><b class="pos">{pos}º</b><img src="{k}.png"><span class="nm">{n}</span><span class="sg">saldo<br><b>{sg}</b></span><span class="pt">{pts_}<small>pts</small></span></div>'''
def need(k,n,k2,n2,p,t,s,y,dark=False): return f'''<div class="nd {'dk' if dark else ''}" style="top:{y}px"><div class="duo"><img src="{k}.png"><em>x</em><img class="op" src="{k2}.png"></div><div class="tx"><span class="g">{n} · {p} pts <u>enfrenta {n2}</u></span><b>{t}</b><span class="s">{s}</span></div></div>'''
def ok(p,k,n,pt,x,y): return f'''<div class="ok" style="left:{x}px;top:{y}px"><img src="{k}.png"><span class="n">{n}</span><span class="p">{p}º · {pt} pts</span></div>'''
s1=head(1)+f'''
<div class="kick" style="top:176px">Division Semi-Pro · FC 27</div>
<div class="h" style="top:214px;font-size:146px;line-height:1.12">4 EQUIPES<br><span class="mg">3 VAGAS</span><br>1 RODADA</div>
<div class="sub" style="top:722px;font-size:31px">A última da liga. Uma equipe<br>fica fora do mata-mata.</div>
<img src="trofeu.webp" class="tro" style="right:40px;top:200px;height:620px">
<div class="cr" style="left:64px;top:846px"><img src="criciuma.png"></div>
<div class="cr" style="left:262px;top:830px"><img src="valhalla.png"></div>
<div class="cr" style="left:460px;top:813px"><img src="armenio.png"></div>
<div class="cr big" style="left:790px;top:1010px"><img src="fuleiroos.png"></div>
<div class="inn" style="left:70px;top:1078px"><b>HOJE, 22H10</b><span>Os 4 jogos no mesmo horário.<br>Arrasta e veja quem precisa do quê.</span></div>'''+foot('1/4')
s2=head(2)+'''
<div class="kick" style="top:160px">Division Semi-Pro · classificação</div>
<div class="h" style="top:222px;font-size:116px">A LINHA DE CORTE</div>'''+row(6,'criciuma','CRICIUMA ES',34,'+24',y=390)+row(7,'valhalla','VALHALLA CLUB',33,'+11',y=570)+row(8,'armenio','CLUBE ARMENIO',32,'+22',y=750)+row(9,'fuleiroos','FULEIROOS ES',31,'+6',True,y=1010)+'''
<div class="tag" style="top:919px">passam os 8 primeiros</div>
<div class="note" style="top:1190px">Só 3 pontos separam o 6º do 9º.</div>'''+foot('2/4')
s3=head(3)+'''
<div class="kick" style="top:160px">Hoje · 22h10 · rodada 19</div>
<div class="h" style="top:222px;font-size:116px">QUEM PRECISA DO QUÊ</div>'''+need('criciuma','Criciuma ES','snk','SNK ESPORTS',34,'EMPATE CLASSIFICA','Com 35 pontos, o Fuleiroos não alcança mais.',386)+need('valhalla','Valhalla Club','cabuloso','Cabuloso ES',33,'VITÓRIA CLASSIFICA','Enfrenta o 5º colocado, já classificado.',566)+need('armenio','Clube Armenio','spnv','SPNV GG',32,'VITÓRIA CLASSIFICA','Enfrenta o último colocado da tabela.',746)+need('fuleiroos','Fuleiroos ES','varzelona','KV VARZELONA',31,'VENCER E TORCER','Chega a 34 e depende de tropeço de um dos três.',1012,True)+foot('3/4')
s4=head(4)+'''
<div class="kick" style="top:160px">Division Semi-Pro · mata-mata</div>
<div class="h" style="top:222px;font-size:116px">5 JÁ ESTÃO DENTRO</div>'''+ok(1,'vibe','VIBE ESPORTS',44,64,386)+ok(2,'connect','CONNECT',41,388,386)+ok(3,'evolution','EVOLUTION TEAM',40,712,386)+ok(4,'joga10','JOGA10 ES',39,226,668)+ok(5,'cabuloso','CABULOSO ES',38,550,668)+'''
<div class="cta" style="top:1035px">E QUEM FICA DE FORA?</div>
<div class="ctas" style="top:1166px">Comenta o nome da equipe <b>antes das 22h10</b></div>'''+foot('globalproesports.com')
css='''
@font-face{font-family:An;src:url(file:///usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf)}
*{box-sizing:border-box;margin:0}body{width:4320px;height:1350px;position:relative;font-family:Montserrat;overflow:hidden;background:#efe8f7}
#bg{position:absolute;inset:0}
.sl{position:absolute;top:0;width:1080px;height:1350px;overflow:hidden;color:#24093f}.sl>*{position:absolute}
.tab{left:56px;top:0;height:128px;background:#24093f;border-radius:0 0 26px 26px;display:flex;align-items:center;gap:24px;padding:14px 30px 8px}
.tab i{width:3px;height:56px;background:#ffffff55}
.fc{right:60px;top:44px;height:54px}
.kick{left:64px;font-weight:800;font-size:29px;color:#8d1a9c}
.h{left:60px;font-family:An;line-height:1.07;white-space:nowrap;color:#24093f}
.mg{color:#c4128f}
.sub{left:64px;font-size:33px;line-height:1.3;font-weight:700}
.tro{filter:drop-shadow(0 22px 26px #24093f66)}
.cr{width:164px;height:164px}.cr img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 8px 10px #24093f55)}
.cr.big{width:220px;height:220px}
.inn{color:#fff}.inn b{font-family:An;font-weight:400;font-size:76px;display:block;color:#ffce5c;line-height:1.15}.inn span{font-size:29px;font-weight:600;line-height:1.35}
.foot{left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;color:#fff;font-size:24px;font-weight:700}.foot .m{color:#ffce5c}
.row{left:56px;width:968px;height:164px;background:#ffffffd9;border-radius:22px;display:flex;align-items:center;padding:0 30px 0 26px;box-shadow:0 8px 22px #24093f1f}
.row.dk{background:#ffffff14;color:#fff;border:2px solid #e83bb1;box-shadow:none}
.row .pos{font-family:An;font-weight:400;font-size:56px;width:92px}.row img{width:128px;height:128px;object-fit:contain;margin-right:26px}
.row .nm{font-family:An;font-size:56px;flex:1;white-space:nowrap}
.row .sg{font-size:21px;font-weight:600;text-align:center;margin-right:34px;line-height:1.3}.row .sg b{font-size:30px}
.row .pt{font-family:An;font-size:96px;line-height:1;width:150px;text-align:right;white-space:nowrap}.row .pt small{font:700 22px Montserrat;margin-left:6px}
.row.dk .pt{color:#ffce5c}
.tag{left:50%;transform:translateX(-50%);background:#c4128f;color:#fff;font-weight:800;font-size:28px;height:52px;line-height:52px;padding:0 30px;border-radius:26px;white-space:nowrap}
.note{left:64px;color:#fff;font-size:36px;font-weight:700}
.nd{left:56px;width:968px;height:166px;background:#ffffffd9;border-radius:22px;display:flex;align-items:center;padding:0 28px;box-shadow:0 8px 22px #24093f1f}
.nd.dk{background:#ffffff14;color:#fff;border:2px solid #e83bb1;box-shadow:none;height:196px}
.duo{display:flex;align-items:center;width:318px}.duo img{width:132px;height:132px;object-fit:contain}.duo .op{background:#24093f;border-radius:20px;padding:9px}.duo em{font:800 32px Montserrat;width:38px;text-align:center}
.tx{flex:1;padding-left:22px}.tx .g{font-size:22px;font-weight:700;display:block;white-space:nowrap}.tx u{text-decoration:none;font-weight:500}
.tx b{font-family:An;font-weight:400;font-size:54px;line-height:1.2;margin-top:7px;color:#c4128f;display:block;white-space:nowrap}.dk .tx b{color:#ffce5c}.tx .s{font-size:22px;font-weight:600}
.ok{width:304px;height:262px;background:#2f0c52;color:#fff;border-radius:22px;text-align:center;box-shadow:0 8px 22px #24093f1f;padding-top:18px}
.ok img{width:138px;height:138px;object-fit:contain;display:block;margin:0 auto 4px}.ok .n{font-family:An;font-size:34px;display:block;line-height:1.3}.ok .p{font-weight:700;font-size:23px;color:#ffce5c}
.cta{left:60px;font-family:An;color:#fff;font-size:112px;line-height:1.1;white-space:nowrap}
.ctas{left:64px;color:#fff;font-size:34px;font-weight:600}.ctas b{color:#ffce5c}
'''
bg=f'''<svg id="bg" width="4320" height="1350" viewBox="0 0 4320 1350"><defs>
<linearGradient id="p"><stop offset="0" stop-color="#f3eefa"/><stop offset=".3" stop-color="#e2d3f4"/><stop offset=".55" stop-color="#f1dcef"/><stop offset=".8" stop-color="#e6dbf6"/><stop offset="1" stop-color="#f5ecdc"/></linearGradient>
<linearGradient id="d"><stop offset="0" stop-color="#2a0a4d"/><stop offset=".35" stop-color="#3d0b55"/><stop offset=".7" stop-color="#2a0a4d"/><stop offset="1" stop-color="#4a0b4c"/></linearGradient>
<linearGradient id="l"><stop offset="0" stop-color="#c4128f"/><stop offset=".5" stop-color="#e83bb1"/><stop offset="1" stop-color="#f0b63c"/></linearGradient>
<linearGradient id="f"><stop offset="0" stop-color="#000"/><stop offset=".16" stop-color="#fff"/><stop offset=".84" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#f)"/></mask><clipPath id="c"><polygon points="{pts} 4320,1350 0,1350"/></clipPath>
<filter id="duo"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope=".9"/><feFuncG type="linear" slope=".35"/><feFuncB type="linear" slope="1"/></feComponentTransfer></filter></defs>
<rect width="4320" height="1350" fill="url(#p)"/>
<g fill="none" stroke="#8d1a9c" stroke-opacity=".10" stroke-width="3">{''.join(f'<polyline points="'+' '.join(f'{x},{y-k*64}' for x,y in L)+'"/>' for k in range(1,15))}</g>
<g clip-path="url(#c)"><rect width="4320" height="1350" fill="url(#d)"/>
<g opacity=".30" filter="url(#duo)"><image href="arena15.jpg" x="-60" y="760" width="1640" height="922" mask="url(#m)"/><image href="arena10.jpg" x="1330" y="720" width="1640" height="922" mask="url(#m)"/><image href="arena12.jpg" x="2720" y="700" width="1700" height="956" mask="url(#m)"/></g></g>
<polyline points="{pts}" fill="none" stroke="url(#l)" stroke-width="12"/></svg>'''
html=f'<meta charset=utf8><style>{css}</style>{bg}'+''.join(f'<section class="sl" style="left:{i*1080}px">{s}</section>' for i,s in enumerate([s1,s2,s3,s4]))
open('p.html','w').write(html)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':4320,'height':1350},device_scale_factor=2)
        await pg.goto('file://'+sys.path[0]+'/p.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for i in range(4): await pg.screenshot(path=f'post-{i+1}.jpg',type='jpeg',quality=95,clip={'x':i*1080,'y':0,'width':1080,'height':1350})
        print(await pg.evaluate('''()=>[...document.querySelectorAll('.sl *')].filter(e=>{const s=e.closest('.sl').getBoundingClientRect(),r=e.getBoundingClientRect();return r.right>s.right-20||r.left<s.left+20||e.scrollWidth>e.clientWidth+2&&e.clientWidth}).map(e=>e.className+':'+e.textContent.slice(0,30))'''))
        await b.close()
asyncio.run(main())
