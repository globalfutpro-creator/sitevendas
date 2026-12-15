# Match Day 15/12/2026 · thumb, feed e stories (Lia) · modelo validado 26/11 (thumb 07/12 e 10/12), fundo novo "linha de corte"
import asyncio, os, sys
from playwright.async_api import async_playwright
D='/home/claude/w/md/'
J=[dict(h='22h10',a='CABULOSO',b='VALHALLA',A='CABULOSO ES',B='VALHALLA CLUB',la='cabuloso',lb='valhalla',c='s',tag='VITÓRIA CLASSIFICA O VALHALLA',sub='DIVISION SEMI-PRO · RODADA 19'),
   dict(h='22h40',a='FULEIROOS',b='VARZELONA',A='FULEIROOS ES',B='KV VARZELONA',la='fuleiroos',lb='varzelona',c='s',tag='FULEIROOS: VENCER E TORCER',sub='DIVISION SEMI-PRO · RODADA 19'),
   dict(h='23h10',a='ONZE21',b='SPARTACUS',A='ONZE21',B='SPARTACUS ES',la='onze21',lb='spartacus',c='g',tag='GRUPO C EM JOGO',sub='GLOBAL SERIES · GRUPO C'),
   dict(h='23h40',a='NEXUS SAF',b='MORRO ALTO',A='NEXUS SAF',B='MORRO ALTO FC',la='nexus',lb='morro',c='g',tag='DEPOIS DO 1 × 1, QUEM LEVA?',sub='GLOBAL SERIES · GRUPO B')]
TR={'s':'trophy_semi','g':'trophy'}; NM={'s':'SEMI-PRO','g':'GLOBAL SERIES'}; FULL={'s':'DIVISION SEMI-PRO','g':'GLOBAL SERIES'}
img=lambda n,st='',cl='':f'<img class="{cl}" src="file://{D}a/x_{n}.png" style="{st}">'
CSS=f'''@font-face{{font-family:Bk;src:url(file://{D}f/BarlowCondensed-BlackItalic.ttf)}}@font-face{{font-family:An;src:url(file://{D}f/Anton.ttf)}}@font-face{{font-family:Mo;src:url(file://{D}f/Montserrat.ttf);font-weight:100 900}}@font-face{{font-family:Se;src:url(file://{D}f/Serif.ttf);font-style:italic;font-weight:200 900}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:Mo;color:#fff;overflow:hidden;position:relative;background:#1a0730}}
.abs{{position:absolute}}.bg{{position:absolute;inset:0;width:100%;height:100%}}
.s{{--c:#c9b8ff;--c1:#efe9ff;--c2:#a48ff0;--bd:#9f8be0}}.g{{--c:#f5cb62;--c1:#fff0bd;--c2:#dfa53a;--bd:#d9a544}}
.an{{font-family:An;font-weight:400;line-height:1}}.gold{{background:linear-gradient(180deg,#fff4d2 5%,#f4c557 55%,#bf8428);-webkit-background-clip:text;color:transparent}}
.hr{{font-family:An;color:#1d0a35;background:linear-gradient(180deg,var(--c1),var(--c2));border-radius:99px;display:flex;align-items:center;justify-content:center;line-height:1}}
.pn{{position:absolute;border:2px solid var(--bd);background:linear-gradient(180deg,rgba(52,18,92,.88),rgba(24,7,48,.92));}}
.p1{{position:absolute;background:linear-gradient(180deg,var(--c1),var(--c2));color:#1d0a35;font-weight:800;border-radius:99px;display:flex;align-items:center;justify-content:center;white-space:nowrap}}
.p2{{position:absolute;background:#220b3f;border:2px solid var(--bd);color:var(--c);font-weight:800;border-radius:99px;display:flex;align-items:center;justify-content:center;white-space:nowrap}}
.live{{background:linear-gradient(180deg,#ff3d5a,#cf1232);border-radius:99px;font-weight:800;display:flex;align-items:center;justify-content:center;white-space:nowrap}}
.dot{{border-radius:50%;background:#fff;display:inline-block}}.ct{{display:flex;align-items:center;justify-content:center}}
img{{display:block;object-fit:contain}}'''
def bg(W,H,yc,seed=0):
    "fundo 'linha de corte': ameixa profundo em dois tons, separado pela linha magenta > ouro; malha de campo em perspectiva na base"
    yl,ym1,ym2,yr=yc+.05*H,yc-.03*H,yc-.03*H,yc+.03*H
    pts=f'M0,{yl} L{W*.28},{ym1} L{W*.72},{ym2} L{W},{yr}'
    vx=W*(.5+.12*seed); lines=''.join(f'<line x1="{vx+(i*W*.022)}" y1="{yc}" x2="{vx+i*W*.2}" y2="{H*1.02}"/>' for i in range(-14,15))
    hz=''.join(f'<line x1="0" x2="{W}" y1="{yc+(H-yc)*k**2.0}" y2="{yc+(H-yc)*k**2.0}"/>' for k in [.3,.42,.54,.66,.78,.9])
    cur=''.join(f'<path d="M0,{H*(.02+.075*i)} C{W*.3},{H*(-.05+.075*i)} {W*.6},{H*(.11+.075*i)} {W},{H*(.01+.075*i)}"/>' for i in range(int(yc/H/.075)+1))
    return f'''<svg class="bg" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><defs>
<linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a1580"/><stop offset=".5" stop-color="#341066"/><stop offset="1" stop-color="#701a72"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#240943"/><stop offset="1" stop-color="#12041f"/></linearGradient>
<linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="#e0218f"/><stop offset=".6" stop-color="#e0218f"/><stop offset="1" stop-color="#f4b63e"/></linearGradient>
<radialGradient id="r" cx="{.82-.3*seed}" cy=".12" r=".7"><stop offset="0" stop-color="#d02c9a" stop-opacity=".45"/><stop offset="1" stop-color="#d02c9a" stop-opacity="0"/></radialGradient>
<clipPath id="c"><path d="{pts} L{W},{H} L0,{H}Z"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="url(#a)"/><rect width="{W}" height="{H}" fill="url(#r)"/>
<g fill="none" stroke="#fff" stroke-opacity=".07" stroke-width="1.5">{cur}</g>
<path d="{pts} L{W},{H} L0,{H}Z" fill="url(#b)"/><g clip-path="url(#c)" stroke="#c9a6ff" stroke-opacity=".10" stroke-width="1.5">{lines}{hz}</g>
<path d="{pts}" fill="none" stroke="url(#l)" stroke-width="5" stroke-linejoin="round"/></svg>'''
def topo(h,x=None,y=0,center=None):
    s=f'left:{x}px;' if center is None else f'left:0;width:{center}px;justify-content:center;'
    return f'<div class="abs" style="{s}top:{y}px;height:{h}px;display:flex;align-items:center;gap:{h*.36}px">{img("mglobal",f"height:{h*.74}px")}<div style="width:2px;height:{h*.8}px;background:rgba(255,255,255,.45)"></div>{img("logo-ulisses-tv",f"height:{h}px")}</div>'
def jose(x,y,S,fs):
    return f'''<div class="abs" style="left:{x}px;top:{y}px;display:flex;gap:{S*.17}px;align-items:center"><img src="file://{D}a/jose.png" style="width:{S}px;height:{S}px;object-fit:cover;border:3px solid #dfa53a"><div style="display:flex;flex-direction:column;justify-content:space-between;height:{S}px">
<div style="font-weight:800;font-size:{S*.14}px;letter-spacing:.14em;color:#ff8fd0">NARRADOR DA NOITE</div><div class="an" style="font-size:{fs}px">JOSÉ AUGUSTO</div>%s</div></div>'''
def thumb():
    W,H=1600,900; r=''
    for i,j in enumerate(J):
        y=66+i*203.3
        r+=f'''<div class="{j['c']}"><div class="pn" style="left:618px;top:{y}px;width:924px;height:158px;border-radius:22px"></div>
<div class="p1" style="left:650px;top:{y-17}px;height:35px;padding:0 18px;font-size:17px;letter-spacing:.1em">{NM[j['c']]}</div>
<div class="p2" style="right:90px;top:{y-18}px;height:37px;padding:0 22px;font-size:16px;letter-spacing:.08em">{j['tag']}</div>
{img(j['la'],f'left:648px;top:{y+31}px;width:100px;height:100px','abs')}{img(j['lb'],f'left:1412px;top:{y+31}px;width:100px;height:100px','abs')}
<div class="an abs ct" style="left:764px;top:{y+31}px;height:100px;font-size:42px">{j['a']}</div><div class="an abs ct" style="right:204px;top:{y+31}px;height:100px;font-size:42px">{j['b']}</div>
<div class="hr abs" style="left:1001px;top:{y+36}px;width:158px;height:64px;font-size:46px">{j['h']}</div>
<div class="abs ct" style="left:880px;width:400px;top:{y+110}px;font-weight:800;font-size:15px;letter-spacing:.1em;color:var(--c)">{j['sub']}</div></div>'''
    return W,H,f'''{bg(W,H,600)}<div class="abs" style="inset:22px;border:1.5px solid rgba(255,255,255,.16);border-radius:20px"></div>{topo(66,58,56)}{r}
<div class="live abs" style="left:58px;top:150px;width:482px;height:52px;font-size:23px;letter-spacing:.08em;gap:12px"><i class="dot" style="width:14px;height:14px"></i>AO VIVO · TER 15/12 · 22H</div>
<div class="abs ct" style="left:62px;top:214px;width:188px;height:56px;transform:skewX(-12deg);background:linear-gradient(180deg,#fff,#b9b6da)"><span style="font-family:Bk;font-size:47px;line-height:1;color:#1d0a35;transform:skewX(12deg);white-space:nowrap">SEMI-PRO</span></div><div class="abs ct" style="left:258px;top:214px;width:278px;height:56px;transform:skewX(-12deg);background:linear-gradient(180deg,#ffe9a6,#e0a02c)"><span style="font-family:Bk;font-size:47px;line-height:1;color:#1d0a35;transform:skewX(12deg);white-space:nowrap">GLOBAL SERIES</span></div>
<div class="an gold abs" style="left:56px;top:278px;font-size:212px;line-height:.86;height:190px">MATCH</div><div class="an gold abs" style="left:56px;top:462px;font-size:212px;line-height:.86;height:190px">DAY</div>
{img('trophy_semi','left:356px;top:490px;height:154px','abs')}{img('trophy','left:446px;top:478px;height:168px','abs')}
<div class="abs" style="left:58px;top:676px;font-weight:800;font-size:18px;letter-spacing:.17em;color:#d9c9ff">4 JOGOS · 2 CAMPEONATOS</div>
{jose(58,716,118,42)%img('selo-fc27','height:34px;align-self:flex-start')}'''
def feed():
    W,H=1080,1350; r=''
    for i,j in enumerate(J):
        y=418+i*172
        r+=f'''<div class="{j['c']}"><div class="pn" style="left:60px;top:{y}px;width:960px;height:138px;border-radius:22px"></div>
<div class="p1" style="left:90px;top:{y-16}px;height:32px;padding:0 18px;font-size:16px;letter-spacing:.09em">{NM[j['c']]}</div><div class="p2" style="right:90px;top:{y-17}px;height:34px;padding:0 20px;font-size:15px;letter-spacing:.07em">{j['tag']}</div>
{img(j['la'],f'left:90px;top:{y+29}px;width:92px;height:92px','abs')}{img(j['lb'],f'left:898px;top:{y+29}px;width:92px;height:92px','abs')}
<div class="an abs ct" style="left:202px;top:{y+29}px;height:92px;font-size:44px">{j['a']}</div><div class="an abs ct" style="right:202px;top:{y+29}px;height:92px;font-size:44px">{j['b']}</div>
<div class="hr abs" style="left:461px;top:{y+30}px;width:158px;height:62px;font-size:44px">{j['h']}</div><div class="abs ct" style="left:390px;width:300px;top:{y+103}px;font-weight:700;font-size:13.5px;letter-spacing:.07em;color:var(--c)">{j['sub'].replace('DIVISION ','')}</div></div>'''
    return W,H,f'''{bg(W,H,1090,.3)}{topo(84,60,48)}{img('selo-fc27','right:60px;top:65px;height:50px','abs')}
<div class="abs" style="left:60px;top:152px;font-family:Se;font-style:italic;font-size:46px;color:#f5cb62">Última rodada da Semi-Pro</div><div class="an gold abs" style="left:58px;top:216px;font-size:150px;line-height:1;height:170px;white-space:nowrap">MATCH DAY</div>
{img('trophy_semi','left:704px;top:150px;height:226px','abs')}{img('trophy','left:886px;top:150px;height:226px','abs')}{r}
{jose(60,1142,140,50)%'<div style="font-weight:600;font-size:17px;color:#d9c9ff">@narradorjose_augusto</div>'}
<div class="abs" style="right:60px;top:1142px;height:140px;width:430px;border:2px solid #e0218f;border-radius:18px;background:rgba(30,8,54,.85);display:flex;align-items:center;justify-content:center;gap:20px">{img('logo-ulisses-tv','height:98px')}<div><div class="live" style="font-size:16px;height:30px;width:206px;letter-spacing:.06em">AO VIVO · 22H</div><div style="font-weight:800;font-size:18px;margin-top:10px">Canal Ulisses TV</div><div style="font-weight:600;font-size:15px;color:#d9c9ff;margin-top:3px">Pro Clubs 11v11</div></div></div>'''
def stop(sd,yc): return 1080,1920,bg(1080,1920,yc,sd)+topo(96,center=1080,y=78)+img('selo-fc27','right:60px;top:196px;height:44px','abs')
def grade(vivo=False):
    W,H,b=stop(0,1370); r=''
    ys=[468,670,1040,1242]
    for y,j in zip(ys,J):
        r+=f'''<div class="{j['c']}"><div class="pn" style="left:60px;top:{y}px;width:960px;height:172px;border-radius:24px"></div>
<div class="p2" style="left:290px;width:500px;top:{y-19}px;height:38px;font-size:17px;letter-spacing:.06em">{j['tag']}</div>
{img(j['la'],f'left:92px;top:{y+31}px;width:110px;height:110px','abs')}{img(j['lb'],f'left:878px;top:{y+31}px;width:110px;height:110px','abs')}
<div class="an abs ct" style="left:222px;top:{y+31}px;height:110px;font-size:46px">{j['a']}</div><div class="an abs ct" style="right:222px;top:{y+31}px;height:110px;font-size:46px">{j['b']}</div>
<div class="hr abs" style="left:458px;top:{y+36}px;width:164px;height:68px;font-size:48px">{j['h']}</div><div class="abs ct" style="left:390px;width:300px;top:{y+118}px;font-weight:800;font-size:17px;letter-spacing:.05em;color:var(--c)">{NM[j['c']]}</div></div>'''
    tit='AO VIVO AGORA' if vivo else 'HOJE TEM MATCH DAY'; sub='Entra na live pelo link' if vivo else 'Última rodada da Semi-Pro'
    pill='NO CANAL ULISSES TV' if vivo else 'TER 15/12 · LIVE ÀS 22H'
    foot=f'''<div class="abs ct" style="left:0;width:1080px;top:902px;font-weight:700;font-size:1px"></div>{jose(60,1476,150,54)%'<div style="font-weight:600;font-size:21px;color:#d9c9ff">@narradorjose_augusto</div>'}
<div class="abs" style="right:60px;top:1476px;height:150px;width:360px;border:2px solid #e0218f;border-radius:18px;background:rgba(30,8,54,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px"><div class="live" style="font-size:20px;height:38px;width:200px;letter-spacing:.06em">AO VIVO</div><div style="font-weight:800;font-size:24px">Canal Ulisses TV</div><div style="font-weight:600;font-size:20px;color:#d9c9ff">@ulissescostatv</div></div>'''
    return W,H,f'''{b}<div class="live abs" style="left:290px;width:500px;top:196px;height:56px;font-size:24px;letter-spacing:.05em;gap:12px"><i class="dot" style="width:14px;height:14px"></i>{pill}</div>
<div class="an gold abs ct" style="left:0;width:1080px;top:270px;height:120px;font-size:104px;white-space:nowrap">{tit}</div><div class="abs ct" style="left:0;width:1080px;top:392px;font-family:Se;font-style:italic;font-size:34px;color:#fff">{sub}</div>{r}{foot}'''
def conf(k):
    j=J[k]; W,H,b=stop([-.6,.7,-.9,1][k],[1010,1050,1030,1020][k]); z=min(96,int(1150/max(len(j['A']),len(j['B']))))
    return W,H,f'''{b}<div class="{j['c']}"><div class="p1" style="left:240px;width:600px;top:262px;height:60px;font-size:25px;letter-spacing:.07em">{j['sub']}</div>
<div class="an abs ct" style="left:0;width:1080px;top:350px;height:84px;font-size:62px;white-space:nowrap">{j['tag']}</div>
{img(j['la'],'left:90px;top:466px;width:350px;height:310px','abs')}{img(j['lb'],'left:640px;top:466px;width:350px;height:310px','abs')}<div class="an gold abs ct" style="left:440px;width:200px;top:560px;height:130px;font-size:100px">VS</div>
<div class="an abs ct" style="left:40px;width:450px;top:792px;height:84px;font-size:{min(z,72)}px;white-space:nowrap">{j['A']}</div><div class="an abs ct" style="left:590px;width:450px;top:792px;height:84px;font-size:{min(z,72)}px;white-space:nowrap">{j['B']}</div>
{img(TR[j['c']],'left:390px;top:1040px;width:300px;height:270px','abs')}<div class="hr abs" style="left:340px;width:400px;top:1334px;height:124px;font-size:88px">{j['h']}</div></div>
{jose(60,1500,150,54)%'<div style="font-weight:600;font-size:21px;color:#d9c9ff">@narradorjose_augusto</div>'}
<div class="abs" style="right:60px;top:1500px;height:150px;width:360px;border:2px solid #e0218f;border-radius:18px;background:rgba(30,8,54,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px"><div class="live" style="font-size:20px;height:38px;width:240px;letter-spacing:.05em">HOJE · AO VIVO</div><div style="font-weight:800;font-size:24px">Canal Ulisses TV</div><div style="font-weight:600;font-size:20px;color:#d9c9ff">@ulissescostatv</div></div>'''
slug=lambda j:(j['A']+'-x-'+j['B']).replace(' ','-').lower()
P={'thumb-youtube-1512':(thumb,2.4,(1280,720)),'feed-match-day-1512':(feed,2,(1080,1350)),'story-0-grade-match-day':(grade,2,(1080,1920)),'story-5-ao-vivo-agora':(lambda:grade(True),2,(1080,1920))}
for k,j in enumerate(J): P[f'story-{k+1}-{j["h"]}-{slug(j)}']=((lambda k=k:conf(k)),2,(1080,1920))
async def main():
    from PIL import Image
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,(f,s,sm) in P.items():
            W,H,h=f(); open(D+'t.html','w').write(f'<meta charset=utf8><style>{CSS}</style><body style="width:{W}px;height:{H}px">{h}')
            pg=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=s); await pg.goto('file://'+D+'t.html'); await pg.evaluate('document.fonts.ready')
            big=f'{round(W*s)}x{round(H*s)}'; o=f'{D}out/{n}-{big}.png'; await pg.screenshot(path=o); await pg.close()
            im=Image.open(o).convert('RGB'); im.save(o[:-3]+'jpg',quality=94); im.resize(sm,Image.LANCZOS).save(f'{D}out/{n}-{sm[0]}x{sm[1]}.jpg',quality=93)
            if 'thumb' not in n: os.remove(o)
            print(n,im.size)
asyncio.run(main())
