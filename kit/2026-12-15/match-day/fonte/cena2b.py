# CENA 2B (Lia): cena do narrador invertida. Painel Match Day à esquerda, câmera vazada à direita.
# Reaproveita cenas.py; escudos e cabeçalho vêm da CENA-2 4K já aprovada (sem perder resolução).
import sys,re,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
D=sys.argv[1]; ORIG=sys.argv[2]
src=open(D+'cenas.py').read().split("os.makedirs(D+'out'")[0].replace("open(sys.argv[1])",f"open({D+'pecas.py'!r})").replace("os.path.dirname(os.path.abspath(__file__))+'/'",repr(D))
g={}; exec(src,g); W,H=1920,1080
g['img']=lambda n,st='',cl='':f'<div class="{cl}" style="{st}"></div>' if cl else f'<div style="{st};width:{ {"height:90px":111.1}.get(st,100)}px"></div>'
old=g['narrador']()
DX=-1230; DC=616
def shift(h):
    h=re.sub(r'left:(1[2-9]\d\d)px',lambda m:f'left:{int(m[1])+DX}px',h)
    return h.replace('left:60px;top:888px',f'left:{60+DC}px;top:888px').replace('left:662px;top:888px',f'left:{662+DC}px;top:888px')
g['CAM']=(60+DC,190,1184,666)
raw=g['narrador'](); i=raw.index('<div class="an gold abs ct"')
new=raw[:i]+shift(raw[i:])
A={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,h in dict(old=old,new=new).items():
        open(D+'t.html','w').write(f'<!doctype html><meta charset=utf8><style>{g["CSS"]}</style><body style="width:{W}px;height:{H}px">{h}')
        pg=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); pg.goto('file://'+D+'t.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.screenshot(path=D+n+'.png',omit_background=True); A[n]=np.array(Image.open(D+n+'.png').convert('RGBA')).astype(float)
E=np.array(Image.open(ORIG).convert('RGBA')).astype(float)
O,N=A['old'],A['new']; out=N.copy()
out[:340]=E[:340]                                   # cabeçalho idêntico
def put(x,y,w,h,dx):                                # camada: diferença contra o painel vazio
    x,y,w,h,dx=[2*v for v in (x,y,w,h,dx)]; s=np.s_[y:y+h,x:x+w]; d=np.s_[y:y+h,x+dx:x+dx+w]
    k=np.clip(np.abs(E[s]-O[s])[...,:3].max(-1)/40,0,1)[...,None]
    out[d]=N[d]+(E[s]-N[d])*k; out[d][...,3]=255
for i in range(4):
    for x in (1355,1711): put(x,318+i*175+14,84,84,DX)
X0,X1=800,920
put(X0,894,X1-X0,98,DC)
# conferência: fora das imagens o molde tem de bater com a arte aprovada
m=np.abs(E-O).max(-1); m[:340]=0
for i in range(4):
    for x in (1355,1711): m[2*(332+i*175):2*(416+i*175),2*x:2*(x+84)]=0
m[2*894:2*992,2*X0:2*X1]=0
print('dif max fora das imagens',m.max(),(m>6).sum(), np.argwhere(m>6)[:3], np.argwhere(m>6)[-3:])
im=Image.fromarray(out.clip(0,255).round().astype('uint8'),'RGBA'); B=D+'CENA-2B-NARRADOR-camera-direita-'
im.save(B+'3840x2160.png',optimize=True); im.resize((W,H),Image.LANCZOS).save(B+'1920x1080.png',optimize=True)
c=Image.new('RGBA',im.size,(70,74,84,255)); c.alpha_composite(im); c.convert('RGB').resize((W,H),Image.LANCZOS).save(D+'PREVIA-cena-2b-com-camera-cinza.jpg',quality=92)
a=np.array(Image.open(B+'1920x1080.png'))[...,3]; ys,xs=np.where(a==0); print('vazado',xs.min(),ys.min(),xs.max()-xs.min()+1,ys.max()-ys.min()+1)
