# Eternity Cup #2 · 15/12/2026 · 2 chamadas sem contagem de vagas (Lia)
import asyncio, os, sys
from playwright.async_api import async_playwright
D='/home/claude/w/md/'
img=lambda n,st='',cl='':f'<img class="{cl}" src="file://{D}a/x_{n}.png" style="{st}">'
CSS=f'''@font-face{{font-family:An;src:url(file://{D}f/Anton.ttf)}}@font-face{{font-family:Mo;src:url(file://{D}f/Montserrat.ttf);font-weight:100 900}}@font-face{{font-family:Se;src:url(file://{D}f/Serif.ttf);font-style:italic;font-weight:200 900}}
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
def topo(h,x=None,y=0,center=None):
    s=f'left:{x}px;' if center is None else f'left:0;width:{center}px;justify-content:center;'
    return f'<div class="abs" style="{s}top:{y}px;height:{h}px;display:flex;align-items:center;gap:{h*.36}px">{img("mglobal",f"height:{h*.74}px")}<div style="width:2px;height:{h*.8}px;background:rgba(255,255,255,.45)"></div>{img("logo-ulisses-tv",f"height:{h}px")}</div>'

import math
EQ=[('gvr','GVR TEAM'),('kves','KV ES'),('rvt','RVT FV'),('armenio','CLUBE ARMENIO'),('death','DEATH ES'),('vasco','VASCO ESPORTS')]
def inf(cx,cy,a,b): return 'M'+' L'.join(f'{cx+a*math.cos(t)/(1+math.sin(t)**2):.1f},{cy+b*math.sin(t)*math.cos(t)/(1+math.sin(t)**2):.1f}' for t in [i*2*math.pi/240 for i in range(241)])+'Z'
def bgA(W,H,cx,cy,a):
    "violeta > azul-cobalto, com o infinito do troféu em fitas finas"
    r=''.join(f'<path d="{inf(cx,cy,a+k*26,a*.95+k*34)}" stroke-opacity="{.95-.13*k}" stroke-width="{5 if k==0 else 2}"/>' for k in range(7))
    return f"""<svg class="bg" viewBox="0 0 {W} {H}"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a1a8c"/><stop offset=".5" stop-color="#1a1260"/><stop offset="1" stop-color="#0a2a7a"/></linearGradient>
<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="{cx-a}" x2="{cx+a}" y1="0" y2="0"><stop offset="0" stop-color="#3fd0ff"/><stop offset=".5" stop-color="#f4c557"/><stop offset="1" stop-color="#a070ff"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#a)"/><g fill="none" stroke="url(#l)">{r}</g></svg>"""
def crest(k,n,cx,y,S,fs): return img(k,f'left:{cx-S/2}px;top:{y}px;width:{S}px;height:{S}px','abs')+f'<div class="an abs ct" style="left:{cx-170}px;width:340px;top:{y+S+8}px;height:{fs+8}px;font-size:{fs}px;letter-spacing:.02em;white-space:nowrap">{n}</div>'
CTA='background:linear-gradient(180deg,#fff0bd,#e0a83c);color:#1a1048;border-radius:18px'
def pillA(x,y,w): return f'<div class="abs ct" style="left:{x}px;width:{w}px;top:{y}px;height:54px;border:2px solid #f4c557;border-radius:99px;background:#150d4a;font-weight:800;font-size:23px;letter-spacing:.12em;color:#f4c557">ETERNITY CUP #2</div>'
def A_story():
    W,H=1080,1920
    c=''.join(crest(k,n,[230,540,850][i%3],[1046,1262][i//3],150,32) for i,(k,n) in enumerate(EQ))
    return W,H,f"""{bgA(W,H,540,490,470)}{topo(96,center=1080,y=78)}{img('selo-fc27','right:60px;top:204px;height:44px','abs')}{pillA(380,200,320)}
{img('eternity','left:340px;top:276px;width:400px;height:420px','abs')}
<div class="an abs ct" style="left:0;width:1080px;top:700px;height:170px;font-size:152px;white-space:nowrap;gap:34px"><span>ÚLTIMAS</span><span class="gold">VAGAS?</span></div>
{c}<div class="an abs ct" style="left:60px;width:960px;top:1488px;height:112px;font-size:47px;letter-spacing:.02em;white-space:nowrap;{CTA}">VAGAS LIMITADAS · GARANTA A SUA PELO LINK</div>
<div class="abs ct" style="left:0;width:1080px;top:1622px;font-weight:700;font-size:27px;color:#cfd6ff">Inscrição pelo site · globalproesports.com</div>"""
def A_feed():
    W,H=1080,1350
    c=''.join(crest(k,n,[220,540,860][i%3],[670,884][i//3],148,32) for i,(k,n) in enumerate(EQ))
    return W,H,f"""{bgA(W,H,790,380,330)}{topo(84,60,48)}{img('selo-fc27','right:60px;top:65px;height:50px','abs')}{pillA(60,154,320)}
<div class="an abs" style="left:58px;top:262px;font-size:166px;height:170px;line-height:1">ÚLTIMAS</div><div class="an gold abs" style="left:58px;top:438px;font-size:186px;height:190px;line-height:1">VAGAS?</div>
{img('eternity','left:630px;top:168px;width:380px;height:440px','abs')}{c}
<div class="an abs ct" style="left:60px;width:960px;top:1122px;height:108px;font-size:45px;letter-spacing:.02em;white-space:nowrap;{CTA}">VAGAS LIMITADAS · INSCRIÇÃO NO LINK DA BIO</div>
<div class="abs ct" style="left:0;width:1080px;top:1254px;font-weight:700;font-size:25px;color:#cfd6ff">globalproesports.com</div>"""
SH='M50,3 C62,10 80,13 95,12 L95,58 C95,86 72,104 50,115 C28,104 5,86 5,58 L5,12 C20,13 38,10 50,3 Z'
def bgB(W,H,cx,cy):
    "vinho > coral profundo; o contorno do escudo vazio ecoa no fundo inteiro"
    r=''.join(f'<g transform="translate({cx},{cy}) scale({k}) translate(-50,-59)"><path d="{SH}" stroke-width="{2.2/k}" stroke-opacity="{max(.05,.34-.03*i)}"/></g>' for i,k in enumerate([4.9+1.25*n for n in range(14)]))
    return f"""<svg class="bg" viewBox="0 0 {W} {H}"><defs><linearGradient id="a" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#8a1550"/><stop offset=".45" stop-color="#b3283f"/><stop offset="1" stop-color="#3a0b3a"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#a)"/><g fill="none" stroke="#ffc9a8">{r}</g></svg>"""
def shield(cx,y,h):
    w=h*100/118
    return f"""<svg class="abs" style="left:{cx-w/2}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 100 118"><path d="{SH}" fill="#2a0930"/><path d="{SH}" fill="none" stroke="#ffe3b0" stroke-width="2" stroke-dasharray="5 3.2"/></svg>
<div class="an gold abs ct" style="left:{cx-w/2}px;width:{w}px;top:{y+h*.13}px;height:{h*.46}px;font-size:{h*.46}px">?</div><div class="an abs ct" style="left:{cx-w/2}px;width:{w}px;top:{y+h*.62}px;height:{h*.1}px;font-size:{h*.085}px;letter-spacing:.03em">SUA EQUIPE</div>"""
def info(y,link):
    return f"""<div class="abs" style="left:60px;top:{y}px;width:960px;height:330px;border-radius:26px;background:rgba(36,8,42,.9);border:2px solid #ffc27a"></div>{img('eternity',f'left:96px;top:{y+26}px;width:250px;height:278px','abs')}
<div class="an gold abs" style="left:384px;top:{y+38}px;font-size:76px;height:86px;white-space:nowrap">ETERNITY CUP #2</div><div class="abs" style="left:386px;top:{y+136}px;font-weight:700;font-size:29px;line-height:1.42;color:#ffe9dc">Inscrição: R$ 59,90 por equipe<br>Jogos às 21h40 · Clubs 11v11</div>
<div class="an abs ct" style="left:384px;width:600px;top:{y+238}px;height:66px;font-size:33px;white-space:nowrap;background:linear-gradient(180deg,#fff0bd,#e0a83c);color:#3a0b3a;border-radius:14px">{link}</div>"""
def B_story():
    W,H=1080,1920
    return W,H,f"""{bgB(W,H,540,650)}{topo(96,center=1080,y=78)}{img('selo-fc27','right:60px;top:204px;height:44px','abs')}
<div class="an abs ct" style="left:0;width:1080px;top:262px;height:150px;font-size:124px;white-space:nowrap;gap:28px"><span>FALTA O SEU</span><span class="gold">ESCUDO</span></div>{shield(540,440,425)}
{info(1060,'VAGAS LIMITADAS · GARANTA A SUA PELO LINK')}
<div class="an abs ct" style="left:0;width:1080px;top:1440px;height:80px;font-size:62px;white-space:nowrap">SUA EQUIPE JOGA ESSA COPA?</div><div class="abs ct" style="left:0;width:1080px;top:1536px;font-weight:700;font-size:31px;color:#ffe9dc">Manda para o manager e cobra a inscrição.</div>"""
def B_feed():
    W,H=1080,1350
    return W,H,f"""{bgB(W,H,540,585)}{topo(84,60,48)}{img('selo-fc27','right:60px;top:65px;height:50px','abs')}
<div class="an abs ct" style="left:0;width:1080px;top:176px;height:150px;font-size:124px;white-space:nowrap;gap:28px"><span>FALTA O SEU</span><span class="gold">ESCUDO</span></div>{shield(540,360,450)}
<div class="an abs ct" style="left:0;width:1080px;top:838px;height:70px;font-size:50px;white-space:nowrap">MARCA O MANAGER NOS COMENTÁRIOS</div>{info(944,'VAGAS LIMITADAS · LINK DA BIO')}"""
P={'story-eternity-ultimas-vagas-v2':(A_story,1080,1920),'feed-eternity-ultimas-vagas-v2':(A_feed,1080,1350),'story-eternity-falta-o-seu-escudo':(B_story,1080,1920),'feed-eternity-falta-o-seu-escudo':(B_feed,1080,1350)}
async def main():
    from PIL import Image
    os.makedirs(D+'et',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,(f,w,h) in P.items():
            W,H,x=f(); open(D+'t.html','w').write(f'<meta charset=utf8><style>{CSS}</style><body style="width:{W}px;height:{H}px">{x}')
            pg=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); await pg.goto('file://'+D+'t.html'); await pg.evaluate('document.fonts.ready')
            await pg.screenshot(path=D+'t.png'); await pg.close(); im=Image.open(D+'t.png').convert('RGB'); im.save(f'{D}et/{n}-{W*2}x{H*2}.jpg',quality=94); im.resize((w,h),Image.LANCZOS).save(f'{D}et/{n}-{w}x{h}.jpg',quality=93)
asyncio.run(main())
