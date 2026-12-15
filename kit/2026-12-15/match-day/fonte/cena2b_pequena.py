# CENA 2B, câmera pequena à direita (Lia, 15/12): Match Day grande à esquerda.
# uso: python3 cena2b_pequena.py <pasta kit/AAAA-MM-DD> <logo-ulisses-tv.png> <pasta das fontes npm> <pasta de trabalho> <pasta de saída>
import sys,re,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
K,LOGO,FT,D,OUT=sys.argv[1:6]; V=K+'/para-o-vini/'
src=open(K+'/match-day/fonte/pecas.py').read(); ns={}; exec(src[:src.index('def jose(')],ns)
bg,J=ns['bg'],ns['J']; W,H=1920,1080
CSS=re.sub(r'@font-face\{[^}]*\}','',ns['CSS'])+f'''@font-face{{font-family:An;src:url(file://{FT}/fontsource-anton-5.3.1/package/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Mo;src:url(file://{FT}/fontsource-variable-montserrat-5.3.1/package/files/montserrat-latin-wght-normal.woff2);font-weight:100 900}}body{{background:transparent}}'''
# escudos: camada 4K do kit, sem o nome e sem o brilho
def solto(im):
    a=np.array(im.convert('RGBA')).astype(float); a[...,3]=np.clip((a[...,3]-130)/120,0,1)*255
    im=Image.fromarray(a.astype('uint8'),'RGBA'); return im.crop(im.split()[3].point(lambda v:255*(v>40)).getbbox())
for n,(l,r) in {'SEMIPRO-1-22h10':('cabuloso','valhalla'),'SEMIPRO-2-22h40':('fuleiroos','varzelona'),'SERIES-1-23h10':('onze21','spartacus'),'SERIES-2-23h40':('nexus','morro')}.items():
    for s,k in (('2-escudo-esq',l),('3-escudo-dir',r)):
        solto(Image.open(f'{V}vinhetas-match-day/{n}-{s}.png').crop((0,600,3840,1480))).save(f'{D}/{k}.png')
t=Image.open(V+'abertura-gol-replay/vini-TROFEUS-3840x2160.png').convert('RGBA')
for k,b in (('semi',(1380,1550,1900,2110)),('series',(1900,1550,2424,2110))): c=t.crop(b); c.crop(c.getbbox()).save(f'{D}/{k}.png')
img=lambda n,st:f'<img class="abs" src="file://{D}/{n}.png" style="{st}">'
NM={'s':'DIVISION SEMI-PRO','g':'GLOBAL SERIES'}
CAM=(1300,190,560,315); x,y,w,h=CAM; q=18
hole=f'M0,0H{W}V{H}H0Z M{x+q},{y} h{w-2*q} a{q},{q} 0 0 1 {q},{q} v{h-2*q} a{q},{q} 0 0 1 -{q},{q} h-{w-2*q} a{q},{q} 0 0 1 -{q},-{q} v-{h-2*q} a{q},{q} 0 0 1 {q},-{q}Z'
r=''
for i,j in enumerate(J):
    t=328+i*175
    r+=f'''<div class="{j['c']}"><div class="pn" style="left:60px;top:{t}px;width:1200px;height:159px;border-radius:24px"></div>
{img(j['la'],f'left:88px;top:{t+12}px;width:150px;height:135px')}{img(j['lb'],f'left:1082px;top:{t+12}px;width:150px;height:135px')}
<div class="an abs ct" style="left:250px;width:300px;top:{t}px;height:159px;font-size:47px;white-space:nowrap">{j['A']}</div>
<div class="an abs ct" style="left:770px;width:300px;top:{t}px;height:159px;font-size:47px;white-space:nowrap">{j['B']}</div>
<div class="hr abs" style="left:560px;top:{t+22}px;width:200px;height:80px;font-size:58px">{j['h']}</div>
<div class="abs ct" style="left:540px;width:240px;top:{t+112}px;height:24px;font-weight:800;font-size:17px;letter-spacing:.05em;color:var(--c);white-space:nowrap">{NM[j['c']]}</div></div>'''
html=f'''<div class="abs" style="inset:0;clip-path:path(evenodd,'{hole}')">{bg(W,H,740)}</div>
<div class="abs" style="left:{x-4}px;top:{y-4}px;width:{w+8}px;height:{h+8}px;border:4px solid #dfa53a;border-radius:{q+4}px"></div>
<div class="an gold abs ct" style="left:60px;width:1200px;top:174px;height:140px;font-size:136px;white-space:nowrap">MATCH DAY</div>
{img('semi','left:222px;top:180px;width:130px;height:130px')}{img('series','left:968px;top:180px;width:130px;height:130px')}{r}
<div class="abs" style="left:1296px;top:533px;width:568px;height:120px;border:2px solid #d9a544;border-radius:20px;background:rgba(30,8,54,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px"><div style="font-weight:800;font-size:20px;letter-spacing:.14em;color:#ff8fd0">NARRADOR DA NOITE</div><div class="an" style="font-size:52px">JOSÉ AUGUSTO</div></div>
<div class="abs" style="left:1296px;top:677px;width:568px;height:335px;border:2px solid #e0218f;border-radius:20px;background:rgba(30,8,54,.92)">
<img class="abs" src="file://{LOGO}" style="left:28px;top:40px;width:210px;height:170px">
<div class="abs" style="left:262px;top:40px;height:170px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-weight:800;font-size:20px;letter-spacing:.14em;color:#ff8fd0">TRANSMISSÃO</div><div class="an" style="font-size:58px;white-space:nowrap">ULISSES TV</div><div class="live" style="width:170px;height:44px;font-size:20px;letter-spacing:.08em;gap:10px"><i class="dot" style="width:12px;height:12px"></i>AO VIVO</div></div>
<div class="abs" style="left:28px;right:28px;top:232px;height:2px;background:rgba(224,33,143,.55)"></div>
<div class="abs ct" style="left:0;right:0;top:246px;height:32px;font-weight:800;font-size:22px;white-space:nowrap">Jogos da noite · Clubs 11v11</div>
<div class="abs ct" style="left:0;right:0;top:282px;height:28px;font-weight:600;font-size:19px;color:#d9c9ff;white-space:nowrap">A casa dos esportes eletrônicos</div></div>'''
open(D+'/t.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}</style><body style="width:{W}px;height:{H}px">{html}')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); pg.goto(f'file://{D}/t.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    print('estouro:',pg.evaluate("[...document.querySelectorAll('.an')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)"),'img quebrada:',pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"))
    pg.screenshot(path=D+'/r.png',omit_background=True)
im=Image.open(D+'/r.png').convert('RGBA'); cab=Image.open(K+'/match-day/cenas/CENA-1-JOGOS-DE-HOJE-sem-camera-3840x2160.png').convert('RGBA')
d=np.abs(np.array(im)[300:330,:,:3].astype(int)-np.array(cab)[300:330,:,:3]); print('emenda do cabeçalho, dif max',d.max())
im.paste(cab.crop((0,0,3840,310)),(0,0))   # cabeçalho idêntico ao das outras cenas
B=OUT+'/CENA-2B-NARRADOR-camera-direita-pequena-'
im.save(B+'3840x2160.png',optimize=True); im.resize((W,H),Image.LANCZOS).save(B+'1920x1080.png',optimize=True)
c=Image.new('RGBA',im.size,(70,74,84,255)); c.alpha_composite(im); c.convert('RGB').resize((W,H),Image.LANCZOS).save(OUT+'/PREVIA-cena-2b-pequena-com-camera-cinza.jpg',quality=92)
a=np.array(Image.open(B+'1920x1080.png'))[...,3]; ys,xs=np.where(a<128); print('vazado',xs.min(),ys.min(),xs.max()-xs.min()+1,ys.max()-ys.min()+1)
