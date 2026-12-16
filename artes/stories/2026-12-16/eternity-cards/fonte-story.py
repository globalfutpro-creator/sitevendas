# Eternity Cup #2 · story 16/12/2026 · cards reais + equipes confirmadas (Lia)
import asyncio,os
from PIL import Image
from playwright.async_api import async_playwright
D='/home/claude/w/'
G='/usr/share/fonts/truetype/google-fonts/ofl/'
B=[('gvr','GVR TEAM'),('kves','KV ES'),('rvt','RVT FV'),('ca','CLUBE ARMENIO'),('death','DEATH ES'),('vasco','VASCO ESPORTS')]
V={'story-eternity-cards-confirmados':B,'RESERVA-7a-equipe-MDB':B+[('mdb','MDB TEAM ES')],'RESERVA-7a-equipe-The-Bronx':B+[('bronx','THE BRONX FC')]}
def im(n,x,y,w,h,st=''): return f'<img src="file://{D}a/{n}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">'
def card(n,x,y,w): return im(f'c_{n}.png',x,y,w,w*1.4,'border-radius:6.6%/4.8%;box-shadow:0 22px 44px rgba(0,8,14,.75),0 0 0 1px rgba(255,255,255,.12)')
def html(E):
    n=len(E); rows=[E[:3],E[3:]] if n==6 else [E[:4],E[4:]]
    S=140; c=''
    for r,y in zip(rows,(1122,1336)):
        step=310 if len(r)==3 and n==6 else 250
        for i,(k,nm) in enumerate(r):
            cx=540+(i-(len(r)-1)/2)*step
            c+=im(f't_{k}.png',cx-S/2,y,S,S)+f'<div class="an ct" style="left:{cx-130}px;width:260px;top:{y+S+8}px;height:36px;font-size:29px;letter-spacing:.02em">{nm}</div>'
    return f'''<meta charset=utf8><style>@font-face{{font-family:An;src:url(file://{G}anton/Anton-Regular.ttf)}}@font-face{{font-family:Mo;src:url("file://{G}montserrat/Montserrat[wght].ttf");font-weight:100 900}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#032430;color:#fff;font-family:Mo}}
img,div{{position:absolute}}img{{object-fit:contain}}.an{{font-family:An;line-height:1;white-space:nowrap}}.ct{{display:flex;align-items:center;justify-content:center}}
.gd{{background:linear-gradient(180deg,#fff3cf 8%,#f1c45c 55%,#c08a30);-webkit-background-clip:text;color:transparent}}</style><body>
<div style="inset:0;overflow:hidden"><img src="file://{D}a/arena1.jpg" style="object-fit:cover;left:-90px;top:-60px;width:1260px;height:1160px;filter:blur(7px) grayscale(1) brightness(1.5) contrast(1.15)"></div>
<div style="inset:0;background:linear-gradient(180deg,#0b7f86 0%,#0a6a78 40%,#06404f 60%,#032430 100%);mix-blend-mode:color"></div>
<div style="inset:0;background:linear-gradient(180deg,rgba(2,30,40,.72) 0%,rgba(3,52,64,.30) 22%,rgba(3,60,70,.35) 45%,#05404d 58%,#03222e 100%)"></div>
<div style="left:60px;top:80px;height:88px;display:flex;align-items:center;gap:26px"><img src="file://{D}a/global.png" style="position:static;height:72px"><div style="position:static;width:2px;height:66px;background:rgba(255,255,255,.5)"></div><img src="file://{D}a/uli.png" style="position:static;height:88px"></div>
{im('fc27.png',800,97,220,54,'object-position:right')}
{im('tro.png',176,188,140,150,'filter:drop-shadow(0 8px 14px rgba(0,0,0,.6))')}
<div class="an gd" style="left:340px;top:196px;font-size:88px;height:94px">ETERNITY CUP #2</div>
<div class="an" style="left:342px;top:294px;font-size:37px;letter-spacing:.012em">ELES JÁ ENTRARAM. E A SUA EQUIPE?</div>
{card('yl1ma007',30,424,312)}{card('oscar',738,424,312)}{card('lBugado',354,356,372)}
<div class="ct" style="left:60px;width:960px;top:1048px;height:56px;gap:26px"><i style="flex:1;height:2px;background:#f1c45c"></i><span class="an gd" style="font-size:44px;letter-spacing:.04em">EQUIPES CONFIRMADAS</span><i style="flex:1;height:2px;background:#f1c45c"></i></div>{c}
<div style="left:60px;top:1552px;width:960px;height:138px;border-radius:20px;overflow:hidden;border:2px solid #f1c45c;background:#04212c"></div>
<div class="an ct" style="left:60px;width:400px;top:1552px;height:138px;border-radius:20px 0 0 20px;background:linear-gradient(180deg,#fff0c4,#e3ad45);color:#04212c;flex-direction:column;gap:8px"><span style="font-size:34px;letter-spacing:.03em">COMEÇA QUINTA 17/12</span><span style="font-size:60px">21H40</span></div>
<div class="an ct" style="left:460px;width:560px;top:1552px;height:138px;flex-direction:column;gap:12px"><span style="font-size:52px">VAGAS LIMITADAS</span><span style="font-size:40px;letter-spacing:.03em" class="gd">GARANTA A SUA PELO LINK</span></div>'''
async def main():
    os.makedirs(D+'out',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,E in V.items():
            open(D+'t.html','w').write(html(E)); g=await b.new_page(viewport=dict(width=1080,height=1920),device_scale_factor=2)
            await g.goto('file://'+D+'t.html'); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(400); await g.screenshot(path=D+'t.png')
            i=Image.open(D+'t.png').convert('RGB'); i.save(f'{D}out/{n}-2160x3840.jpg',quality=94); i.resize((1080,1920),Image.LANCZOS).save(f'{D}out/{n}-1080x1920.jpg',quality=94)
asyncio.run(main())
