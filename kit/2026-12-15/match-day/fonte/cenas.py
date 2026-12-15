# Cenas OBS 15/12/2026 (Lia): tela fixa JOGOS DE HOJE (sem câmera) + cena do narrador (câmera vazada, painel Match Day)
# Usa o mesmo fundo/CSS de pecas.py. D = pasta de trabalho com a/ (imagens x_*.png) e f/ (fontes).
import os, re, sys
from playwright.sync_api import sync_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(sys.argv[1]).read()
ns={}; exec(src[:src.index('def jose(')].replace("D='/home/claude/w/md/'",f"D={D!r}"),ns)
bg,img,CSS,J=ns['bg'],ns['img'],ns['CSS'],ns['J']
P=D+'f/fontsource-'
CSS=re.sub(r'@font-face\{[^}]*\}','',CSS)+f'''@font-face{{font-family:An;src:url(file://{P}anton-5.3.1/package/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Mo;src:url(file://{P}variable-montserrat-5.3.1/package/files/montserrat-latin-wght-normal.woff2);font-weight:100 900}}
@font-face{{font-family:Bk;src:url(file://{P}barlow-condensed-5.3.1/package/files/barlow-condensed-latin-900-italic.woff2)}}
body{{background:transparent}}'''
NM={'s':'DIVISION SEMI-PRO','g':'GLOBAL SERIES'}
W,H=1920,1080
def cab():
    "Global | Ulisses TV à esquerda, faixa AO VIVO no centro exato, FC27 à direita"
    return f'''<div class="abs" style="left:60px;top:42px;height:96px;display:flex;align-items:center;gap:30px">{img("mglobal","height:74px")}<div style="width:2px;height:76px;background:rgba(255,255,255,.45)"></div>{img("logo-ulisses-tv","height:96px")}</div>
<div class="live abs" style="left:595px;width:730px;top:62px;height:56px;font-size:22px;letter-spacing:.07em;gap:14px"><i class="dot" style="width:14px;height:14px"></i>AO VIVO · CLUBS 11V11 · GLOBAL PRO E-SPORTS</div>
{img('selo-fc27','right:60px;top:64px;height:52px','abs')}'''
def par(t): return f'<div class="abs ct" style="{t[0]}">{t[1]}</div>'
def jogos():
    r=''
    for i,j in enumerate(J):
        y=190+i*212
        r+=f'''<div class="{j['c']}"><div class="pn" style="left:60px;top:{y}px;width:1160px;height:186px;border-radius:26px"></div>
{img(j['la'],f'left:92px;top:{y+28}px;width:130px;height:130px','abs')}{img(j['lb'],f'left:1058px;top:{y+28}px;width:130px;height:130px','abs')}
<div class="an abs ct" style="left:232px;width:292px;top:{y+28}px;height:130px;font-size:46px;white-space:nowrap">{j['A']}</div>
<div class="an abs ct" style="left:756px;width:292px;top:{y+28}px;height:130px;font-size:46px;white-space:nowrap">{j['B']}</div>
<div class="hr abs" style="left:540px;top:{y+36}px;width:200px;height:80px;font-size:58px">{j['h']}</div>
<div class="abs ct" style="left:520px;width:240px;top:{y+128}px;height:24px;font-weight:800;font-size:17px;letter-spacing:.05em;color:var(--c);white-space:nowrap">{NM[j['c']]}</div></div>'''
    return f'''{bg(W,H,740)}{cab()}{r}
<div class="abs ct" style="left:1270px;width:590px;top:182px;height:40px;font-weight:800;font-size:25px;letter-spacing:.16em;color:#d9c9ff">TERÇA · 15/12</div>
<div class="an gold abs ct" id="t1" style="left:1270px;width:590px;top:224px;height:220px;font-size:212px;white-space:nowrap">JOGOS</div>
<div class="an gold abs ct" id="t2" style="left:1270px;width:590px;top:440px;height:180px;font-size:170px;white-space:nowrap">DE HOJE</div>
{img('trophy_semi','left:1330px;width:220px;top:648px;height:270px','abs')}{img('trophy','left:1580px;width:220px;top:648px;height:270px','abs')}
<div class="s"><div class="p1" style="left:1290px;width:265px;top:940px;height:44px;font-size:18px;letter-spacing:.04em">DIVISION SEMI-PRO</div></div><div class="g"><div class="p1" style="left:1575px;width:265px;top:940px;height:44px;font-size:18px;letter-spacing:.04em">GLOBAL SERIES</div></div>'''
CAM=(60,190,1184,666)
def narrador():
    x,y,w,h=CAM; r=''
    for i,j in enumerate(J):
        t=318+i*175
        r+=f'''<div class="{j['c']}"><div class="pn" style="left:1290px;top:{t}px;width:570px;height:155px;border-radius:22px"></div>
{img(j['la'],f'left:1355px;top:{t+14}px;width:84px;height:84px','abs')}{img(j['lb'],f'left:1711px;top:{t+14}px;width:84px;height:84px','abs')}
<div class="an abs ct" style="left:1297px;width:200px;top:{t+104}px;height:40px;font-size:30px;white-space:nowrap">{j['A']}</div><div class="an abs ct" style="left:1653px;width:200px;top:{t+104}px;height:40px;font-size:30px;white-space:nowrap">{j['B']}</div>
<div class="hr abs" style="left:1500px;top:{t+24}px;width:150px;height:58px;font-size:42px">{j['h']}</div>
<div class="abs" style="left:1500px;width:150px;top:{t+94}px;text-align:center;font-weight:800;font-size:15px;line-height:1.25;letter-spacing:.05em;color:var(--c)">{NM[j['c']].replace(' ','<br>',1)}</div></div>'''
    hole=f'M0,0H{W}V{H}H0Z M{x+22},{y} h{w-44} a22,22 0 0 1 22,22 v{h-44} a22,22 0 0 1 -22,22 h-{w-44} a22,22 0 0 1 -22,-22 v-{h-44} a22,22 0 0 1 22,-22Z'
    return f'''<div class="abs" style="inset:0;clip-path:path(evenodd,'{hole}')">{bg(W,H,740)}</div>
<div class="abs" style="left:{x-4}px;top:{y-4}px;width:{w+8}px;height:{h+8}px;border:4px solid #dfa53a;border-radius:26px"></div>{cab()}
<div class="an gold abs ct" style="left:1290px;width:570px;top:184px;height:120px;font-size:112px;white-space:nowrap">MATCH DAY</div>{r}
<div class="abs" style="left:60px;top:888px;width:582px;height:110px;border:2px solid #d9a544;border-radius:20px;background:rgba(30,8,54,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px"><div style="font-weight:800;font-size:17px;letter-spacing:.14em;color:#ff8fd0">NARRADOR DA NOITE</div><div class="an" style="font-size:46px">JOSÉ AUGUSTO</div></div>
<div class="abs" style="left:662px;top:888px;width:582px;height:110px;border:2px solid #e0218f;border-radius:20px;background:rgba(30,8,54,.9);display:flex;align-items:center;justify-content:center;gap:28px">{img('logo-ulisses-tv','height:90px')}<div><div style="font-weight:800;font-size:17px;letter-spacing:.14em;color:#ff8fd0">TRANSMISSÃO</div><div class="an" style="font-size:40px;margin-top:8px">ULISSES TV</div></div></div>'''
os.makedirs(D+'out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,f in {'CENA-1-JOGOS-DE-HOJE-sem-camera':jogos,'CENA-2-NARRADOR-camera-vazada':narrador}.items():
        open(D+'t.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}</style><body style="width:{W}px;height:{H}px">{f()}')
        pg=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); pg.goto('file://'+D+'t.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        print(n,pg.evaluate("[...document.querySelectorAll('.an')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)"))
        o=f'{D}out/{n}-3840x2160.png'; pg.screenshot(path=o,omit_background=True)
        im=Image.open(o); im=im if 'CENA-2' in n else im.convert('RGB'); im.save(o); im.resize((W,H),Image.LANCZOS).save(f'{D}out/{n}-1920x1080.png')
        if 'CENA-2' in n:
            c=Image.new('RGBA',im.size,(70,74,84,255)); c.alpha_composite(im); c.convert('RGB').resize((W,H),Image.LANCZOS).save(f'{D}out/previa-cena-2.jpg',quality=92)
            a=im.split()[3]; x,y,w,h=[2*v for v in CAM]; print('alfa centro/cantos/fora',a.getpixel((x+w//2,y+h//2)),a.getpixel((x+60,y+10)),a.getpixel((x+w-60,y+h-10)),a.getpixel((20,20)))
