# Reels MATA-MATA DA SEMI-PRO · Vini · arte: Lia · 2160x3840 30 qps
# uso: render.py audio out.wav | part i n out.mp4 | q pasta t1,t2
import sys,os,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
A=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.abspath(A+'../../../../..')+'/'
KT=R+'kit/2026-12-16/para-o-vini/mata-mata-semipro/'; GOL=R+'cortes/2026-12-14/gol3-ca-x-vibe-1x2-vibe.mp4'
W,H,FPS,SR,K=2160,3840,30,48000,2
WHITE=(255,255,255); AZ=(92,126,255); MG=(255,70,168); PR=(206,212,240)
tB,tD1,tW,tD2,tJ,tD3,tD4,tC,tF,T=3.0,5.7,9.0,11.6,14.9,18.3,21.4,24.5,27.6,34.2
cl=lambda x:max(0.,min(1.,x)); eo=lambda x:1-(1-cl(x))**3; ei=lambda x:cl(x)**3
def io(x): x=cl(x); return x*x*x*(x*(x*6-15)+10)
def back(x): x=cl(x); c=1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
ES=lambda n:'criciuma-claro' if n=='criciuma' else n                # versao clara (Lia, 16/12)
def arr(im): return np.asarray(im.convert('RGBA'))
def O(n): return Image.open(KT+n).convert('RGBA')
def trim(im): return im.crop(im.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox())
def fit(im,w,h):
    r=min(w*K/im.width,h*K/im.height); return im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
def glow(im,c,rad=22,f=.8):
    p=3*rad; b=Image.new('RGBA',(im.width+2*p,im.height+2*p),c+(0,)); m=Image.new('L',b.size,0); m.paste(im.getchannel('A'),(p,p))
    b.putalpha(m.filter(ImageFilter.GaussianBlur(rad)).point(lambda v:int(v*f))); b.alpha_composite(im,(p,p)); return b
@lru_cache(None)
def letra(n,y0,y1):
    im=O(n)
    if n.startswith('07-letra-20'):                                # separa as linhas por componente (o acento do Ó invade a linha de cima)
        a=np.array(im); _,lb,st,_=cv2.connectedComponentsWithStats((a[...,3]>0).astype(np.uint8),connectivity=8); um=np.r_[False,(st[1:,1]<1800)|(st[1:,1]+st[1:,3]<1885)]; a[...,3][~(um[lb] if y1<2000 else ((lb>0)&~um[lb]))]=0; im=Image.fromarray(a)
    im=im.crop((0,y0,W,y1)); bb=im.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox(); return arr(glow(im.crop(bb),(6,4,30),18,.75))
@lru_cache(None)
def esc(n,s,g=(235,240,255),f=.38): return arr(glow(fit(trim(O(f'04-escudo-{ES(n)}.png')),s,s),g,26,f))
@lru_cache(None)
def card(n,w): return arr(glow(fit(O(n),w,9999),(4,2,24),30,.8))
@lru_cache(None)
def font(k,s): return ImageFont.truetype(A+{'b':'big-shoulders-display-900','s':'saira-condensed-800','r':'saira-condensed-600'}[k]+'.ttf',int(s*K))
@lru_cache(None)
def txt(s,k,size,fill=WHITE,prata=False,maxw=0):
    while maxw and font(k,size).getlength(s)/K>maxw: size-=2
    f=font(k,size); p=20*K; im=Image.new('RGBA',(int(f.getlength(s))+2*p,int(size*K*1.3)+2*p),(0,0,0,0)); L=Image.new('L',im.size,0)
    ImageDraw.Draw(L).text((im.width/2,im.height/2),s,font=f,fill=255,anchor='mm')
    if prata:
        g=np.linspace(0,1,im.height)[:,None,None]; a=np.clip((g-.3)/.4,0,1); c=np.repeat(255*(1-a)+np.array([172,180,222])*a,im.width,1).astype(np.uint8); c=Image.fromarray(c)
    else: c=Image.new('RGB',im.size,fill)
    sh=Image.new('RGBA',im.size,(6,4,30,0)); sh.putalpha(L.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.7))); c=c.convert('RGBA'); c.putalpha(L); sh.alpha_composite(c); return arr(sh)
def put(fr,a,cx,cy,al=1.,sc=1.,sx=1.,add=0):
    if al<=.004 or sc*sx<.01: return
    if sc!=1 or sx!=1: a=cv2.resize(a,(max(1,round(a.shape[1]*sc*sx)),max(1,round(a.shape[0]*sc))),interpolation=cv2.INTER_AREA if sc<1 or sx<1 else cv2.INTER_LINEAR)
    h,w=a.shape[:2]; x=round(cx*K-w/2); y=round(cy*K-h/2); x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    s=a[y0-y:y1-y,x0-x:x1-x]; m=s[...,3:].astype(np.float32)*(al/255); q=fr[y0:y1,x0:x1]; c=s[...,:3].astype(np.float32)+add
    q[:]=np.clip(q*(1-m)+np.minimum(c,255)*m+.5,0,255).astype(np.uint8)
# ---------- mundo: a chave (coordenadas 1080x3840)
PX=[(290,2730),(290,3330),(790,2730),(790,3330)]
PN=['05-painel-vazio-1-vibe-x-valhalla.png','05-painel-vazio-2-evolution-x-cabuloso.png','05-painel-vazio-3-connect-x-clube-armenio.png','05-painel-vazio-4-joga10-x-criciuma.png']
PE=[('vibe','valhalla'),('evolution','cabuloso'),('connect','armenio'),('joga10','criciuma')]
@lru_cache(None)
def painel(i):
    p=O(PN[i]).copy()
    for k,x in ((0,270),(1,690)):
        e=trim(O(f'04-escudo-{ES(PE[i][k])}.png')); e.thumbnail((310,330),Image.LANCZOS); p.alpha_composite(e,(x-e.width//2,300-e.height//2))
    d=ImageDraw.Draw(p); d.text((480,300),'×',font=font('s',50),fill=WHITE,anchor='mm'); return arr(p)
def over(b,a,al=None):
    m=a[...,3:].astype(np.float32)/255
    if al is not None: m=m*al
    return (b*(1-m)+a[...,:3]*m+.5).astype(np.uint8)
@lru_cache(None)
def mundo():
    f=np.asarray(Image.open(KT+'02-fundo-alto-2160x7680.jpg').convert('RGB')); w0=over(f,arr(O('03a-linhas-apagadas-2160x7680.png'))); w1=over(f,arr(O('03b-linhas-acesas-2160x7680.png')))
    wp=w1.copy()
    for i,(x,y) in enumerate(PX):
        a=painel(i); h,w=a.shape[:2]; q=wp[y*2-h//2:y*2+h//2,x*2-w//2:x*2+w//2]; q[:]=over(q,a)
    s=cv2.resize(f,(540,1920),interpolation=cv2.INTER_AREA); l=cv2.resize(w1,(540,1920),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(l,(0,0),7); return f,w0,w1,wp,bl
def cam(im,cx,cy,z,esc=1.):                                         # im em escala esc*2 do mundo
    s=K*z/(2*esc); M=np.float32([[s,0,W/2-cx*2*esc*s],[0,s,H/2-cy*2*esc*s]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
VIG=(1-.38*np.clip((np.abs(yy-.5)-.2)/.3,0,1)**1.5)[...,None]
def fosco(cx,cy,z,dk=.78):
    f=cam(mundo()[4],cx,cy,z,.25); return (f*(VIG*dk)).astype(np.uint8)
def pos(i): return PX[i][0],PX[i][1]
def campos(t):                                                     # camera nas cenas de confronto
    P=[(tD1,*pos(0)),(tW,350,2620),(tD2,*pos(1)),(tJ,350,3180),(tD3,*pos(2)),(tD4,*pos(3)),(tC,540,2500)]
    c=P[0][1:]
    for (ta,x,y) in P[1:]:
        u=io((t-ta+.28)/.75); c=(c[0]+(x-c[0])*u,c[1]+(y-c[1])*u)
    return c[0]+10*math.sin(t*.9),c[1]-14*math.sin(t*.7)
LOGO=lambda:arr(O('extras-prontos/02-logos-topo-2160x3840.png').crop((0,420,W,700)))
@lru_cache(None)
def logo(): return LOGO()
def topo(fr,al=1): put(fr,logo(),540,280,al)
# ---------- gancho
@lru_cache(None)
def clip():
    cap=cv2.VideoCapture(GOL); cap.set(cv2.CAP_PROP_POS_FRAMES,int(21.4*30)); r=[]
    for _ in range(int(3.6*30)):
        ok,f=cap.read(); r.append(f[...,::-1].copy())
    return r
NET=1.15; V0=22.75-NET
def gancho(t):
    ts=V0+(t if t<NET else NET+(t-NET)*.55)                         # camera lenta depois da rede
    f=(ts-21.4)*30; i=int(f); u=f-i; c=clip(); a=cv2.addWeighted(c[i],1-u,c[min(i+1,len(c)-1)],u,0) if t>=NET else c[round(f)]
    z=1+.28*io((t-.2)/1.2)+.10*cl((t-1.4)/1.6); ch=790/z; cw=ch*1080/1420
    gx=np.interp(ts,[21.4,22.0,22.6,23.2,24.2],[1190,1210,1330,1400,1430]); y0=137+(790-ch)*.36; x0=max(0,min(1920-cw,gx-cw/2))
    shake=0 if t<NET else 9*math.exp(-(t-NET)*7)*math.sin(t*70)
    s=W/cw; M=np.float32([[s,0,-x0*s+shake*K],[0,s,-y0*s]]); v=cv2.warpAffine(a,M,(W,2840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    b=cv2.GaussianBlur(v,(0,0),3); v=cv2.addWeighted(v,1.5,b,-.5,0)
    fr=(cam(mundo()[4],540,1500,1.1,.25)*.62).astype(np.float32); Y=360; m=np.ones((2840,1,1),np.float32); g=380; m[:g,0,0]=np.linspace(0,1,g)**1.5; m[-g:,0,0]=np.linspace(1,0,g)
    fr[Y:Y+2840]=fr[Y:Y+2840]*(1-m)+v*m; fr=fr.astype(np.uint8)
    if t>NET: fr=cv2.convertScaleAbs(fr,alpha=1,beta=70*math.exp(-(t-NET)*11))
    topo(fr)
    n='07-letra-20-comecaram.png'
    d=t-.12; put(fr,letra(n,1600,1990),540-260*(1-eo(d/.3)),1446,cl(d/.15),.92)
    d=t-NET; put(fr,letra(n,1800,2230),540,1586,cl(d/.08),(1.45-.45*eo(d/.22))*.92)
    return fr
def rede(fr,t):                                                    # a rede vira linha de luz e abre a tela
    d=t-(tB-.42)
    if d<0: return fr
    L=1500; p=eo(d/.3)
    lin(fr,540,760-760*p,760+1200*p,cl(d/.1)); return fr
def lin(fr,x,y0,y1,al,wd=5):
    r=90; X=np.arange(-r,r+1,dtype=np.float32); g=(np.exp(-(X/26)**2)*.55+(np.abs(X)<=wd))[None,:,None]*al; y0=int(max(0,y0*K));y1=int(min(H,y1*K)); xa=int(x*K)-r; xb=xa+2*r+1
    a0,b0=max(0,xa),min(W,xb)
    if b0<=a0 or y1<=y0: return
    q=fr[y0:y1,a0:b0]; gg=np.minimum(g[:,a0-xa:b0-xa],1); q[:]=(q*(1-gg)+np.float32([236,238,255])*gg).astype(np.uint8)
def chave(t):                                                      # cena 2: acende de baixo para cima
    d=t-tB; f,w0,w1,wp,bl=mundo(); dive=io((t-(tD1-.55))/.6); z=1.06-.06*eo(d/1.2)+1.5*dive; cx=540+(PX[0][0]-540)*dive; cy=2880+(PX[0][1]-2880)*dive
    a=cam(w0,cx,cy,z); b=cam(w1,cx,cy,z); y=(np.arange(H)-H/2)/(K*z)+cy; front=3860-1950*eo((d-.05)/1.5)
    m=np.clip((y-front)/160,0,1).astype(np.float32)[:,None,None]; tm=np.clip((2618-y)/16,0,1).astype(np.float32)[:,None,None]*cl(1-dive*2)
    fr=a*(1-m)+b*m; fr=(fr*(1-tm)+cam(f,cx,cy,z)*tm).astype(np.uint8)
    for k,i in enumerate((1,3,0,2)):
        q=d-.22-.16*k
        if q>0: put(fr,painel(i),540+(PX[i][0]-cx)*z,960+(PX[i][1]-cy)*z,cl(q/.1),z*(.6+.4*back(q/.32)),add=90*math.exp(-q*9))
    q=d-.35; put(fr,letra('07-letra-mata-mata.png',1600,2240),540,505,cl(q/.12)*cl(1-dive*2.5),(1.3-.3*eo(q/.3))*.88+.01*d)
    topo(fr); return fr
# ---------- confrontos
DU=[dict(x='05-duelo-vibe-x-valhalla',c=('andrexd090','ttk-leo-erick'),n=('VIBE ESPORTS','VALHALLA CLUB'),p=('1º na liga','8º na liga'),cor=AZ),
 dict(x='06-duelo-evolution-x-cabuloso',c=('j','wferreira-crf'),n=('EVOLUTION TEAM','CABULOSO ES'),p=('4º na liga','5º na liga'),cor=AZ),
 dict(x='07-duelo-connect-x-armenio',c=('zkratosthesatxn','lbugado'),n=('CONNECT','CLUBE ARMENIO'),p=('3º na liga','6º na liga'),cor=MG),
 dict(x='08-duelo-joga10-x-criciuma',c=('dieguinho01','luccaisgod'),n=('JOGA10 ES','CRICIUMA ES'),p=('2º na liga','7º na liga'),cor=MG)]
def saida(t,t1): return cl((t-(t1-.17))/.17)
def duelo(i,t,t0,t1):
    g=DU[i]; d=t-t0+.12; e=saida(t,t1); al=1-e; dy=-50*e; fr=fosco(*campos(t),2.1)
    topo(fr)
    a=letra('extras-prontos/'+g['x']+'-2160x3840.png',600,840 if i else 811)
    b=letra('extras-prontos/'+g['x']+'-2160x3840.png',841 if i else 812,1040)
    s=min(1.18,1000*K/max(a.shape[1]-108,b.shape[1]-108))
    for q,im,y in ((d-.05,a,396),(d-.15,b,504)): put(fr,im,540+300*(1-eo(q/.35)),y+dy*.6,cl(q/.15)*al,s)
    for k,sg in ((0,-1),(1,1)):
        q=d-.12-.1*k; x=540+sg*258; n=g['c'][k]; im=card('06a-card-jaykauzz.png' if n=='j' else f'extras-cards/card-{n}.png',524 if n=='j' else 490)
        u=eo(q/.42); put(fr,im,x+sg*620*(1-u),942+dy+6*math.sin(t*1.6),cl(q/.1)*al,1+.012*d,add=70*math.exp(-max(0,q-.28)*9) if q>.28 else 0)
        q=d-.42-.1*k; put(fr,esc(PE[i][k],215),x,1435+dy,cl(q/.1)*al,.5+.5*back(q/.34))
        q=d-.55-.1*k; put(fr,txt(g['n'][k],'b',70,maxw=440),x,1592+dy,cl(q/.18)*al); put(fr,txt(g['p'][k],'s',40,PR),x,1655+dy,cl((q-.08)/.18)*al)
    q=d-.6; put(fr,txt('×','b',130),540,1430+dy,cl(q/.08)*al,1.8-.8*eo(q/.25))
    return fr
def conta(n,d): return str(int(round(n*eo(d/.45))))
def donnati(t):
    d=t-tW+.12; e=saida(t,tD2); al=1-e; dy=-50*e; fr=fosco(*campos(t),1.9); topo(fr)
    lin(fr,540,0,430*eo(d/.4),.55*al)
    q=d-.1; put(fr,esc('vibe',520,(150,90,255),.7),540,680+dy,cl(q/.12)*al,(.6+.4*back(q/.4))*(1+.015*d),abs(math.cos(math.pi*(1-eo(q/.5)))) if q<.5 else 1)
    q=d-.3; put(fr,txt('wDONNATI','b',170,maxw=980),540,1075+dy,cl(q/.15)*al,1.25-.25*eo(q/.25))
    q=d-.42; put(fr,txt(conta(11,q),'b',330,prata=True),201,1330+dy,cl(q/.12)*al); put(fr,txt('ASSISTÊNCIAS','b',150,maxw=650),643,1409+dy,cl((q-.08)/.15)*al)
    q=d-.65; put(fr,txt('Líder de assistências da Semi-Pro · Vibe eSports','s',46,PR,maxw=960),540,1530+dy,cl(q/.2)*al)
    return fr
def jay(t):
    d=t-tJ+.12; e=saida(t,tD3); al=1-e; dy=-50*e; fr=fosco(*campos(t),1.9); topo(fr); V=1.77
    u=cl((d-V+.16)/.36); sx=abs(math.cos(math.pi*u))
    if u<.5:
        q=d-.08; put(fr,card('06a-card-jaykauzz.png',900),540,975+dy,cl(q/.1),(.8+.2*back(q/.38))*(1+.02*d),max(.02,sx),add=80*math.exp(-max(0,q-.2)*8) if q>.2 else 0)
    else:
        k=d-V-.02; lin(fr,540,0,405,.5*al)
        put(fr,esc('evolution',470,(150,90,255),.7),540,650+dy,al,1+.02*k,max(.02,sx))
        put(fr,txt('JayKauZz','b',170),540,1000+dy,al,1,max(.02,sx))
        put(fr,txt(conta(17,k+.15)+' GOLS','b',330,prata=True,maxw=960),540,1260+dy,cl(k/.1)*al,1.2-.2*eo(k/.25))
        put(fr,txt('Artilheiro da Semi-Pro · Evolution Team','s',50,PR,maxw=960),540,1480+dy,cl((k-.25)/.2)*al)
    return fr
@lru_cache(None)
def chv():
    im=O('extras-prontos/04b-chave-completa-centrada-2160x3840.png'); t=im.crop((0,680,W,1010)); tr=O('08a-trofeu-semipro.png')
    b=im.crop((0,1080,W,2232)); tf=im.crop((700,2160,1460,3180))     # so o bloco da chave
    return arr(t),im
def completa(t):
    d=t-tC; al=1-cl((t-tF+.18)/.18); fr=fosco(*campos(t),1.5-.3*eo(d/1.5),.72); topo(fr); ti,im=chv()
    a=arr(im); put(fr,ti,540,425,cl(d/.15)*al,1.15-.15*eo(d/.3))
    u=eo((d-.1)/1.0); m=np.zeros((W,),np.float32); x=np.abs(np.arange(W)-W/2)/(W/2); m=np.clip((x-(1-u*1.15))/.1,0,1).astype(np.float32)   # das pontas para o centro
    v=np.clip((d-.75)/.3,0,1); rowt=np.zeros((H,1),np.float32); rowt[2170:]=1
    c=np.zeros((H,W),np.float32); bx=slice(680,1480); c[1080:]=m[None]; c[2170:,bx]=v
    al2=(a[...,3]/255.*c*al)[1080:3200,:,None].astype(np.float32); q=fr[1080:3200]; hot=60*math.exp(-max(0,d-.75)*5)*(d>.75)
    src=a[1080:3200,:,:3].astype(np.float32); q[:]=np.clip(q*(1-al2)+np.minimum(src+hot,255)*al2,0,255).astype(np.uint8)
    q=d-1.1; put(fr,txt('Semifinal e final: a definir','s',46,PR),540,1645,cl(q/.2)*al); return fr
@lru_cache(None)
def trofeu(): return arr(glow(fit(O('08a-trofeu-semipro.png'),590,740),(120,90,255),40,.6))
@lru_cache(None)
def lg(n,w,h): return arr(fit(trim(O(n)),w,h))
def final(t):
    d=t-tF; f,w0,w1,wp,bl=mundo(); u=io(d/1.1); cx=540; cy=2500+(960-2500)*u; z=1.12-.12*u; fr=cam(wp,cx,cy,z); topo(fr)
    put(fr,trofeu(),540,960+(740-cy)*z,1,1+.03*cl((d-1.1)/4),add=60*math.exp(-max(0,d-1.0)*5)*(d>1.0))
    if d>.8:                                                        # escurece a linha atras das letras
        k=cl((d-.8)/.3); y=np.clip((np.arange(H)/K-1120)/80,0,1).astype(np.float32)[:,None,None]*k; fr=(fr*(1-y)+cam(f,cx,cy,z)*y*.92).astype(np.uint8)
    a,b,c=1.0,3.05,4.5; o=lambda x:1-cl((d-x+.14)/.14)
    if d<b:
        q=d-a; im=letra('07-letra-quinta-22h10.png',1400,2400); put(fr,im,540,1370,cl(q/.1)*o(b),(1.3-.3*eo(q/.25))*.95); put(fr,txt('ida às 22h10 · volta às 22h40','s',54,PR),540,1645,cl((q-.25)/.2)*o(b))
    elif d<c:
        q=d-b; im=letra('07-letra-quem-leva.png',1330,2500); put(fr,im,540,1395,cl(q/.1)*o(c),(1.3-.3*eo(q/.25))*.95)
    else:
        q=d-c; put(fr,txt('VEM PRA GLOBAL','b',190,prata=True,maxw=980),540,1250,cl(q/.1),1.3-.3*eo(q/.25)); r=cl((q-.25)/.25)
        put(fr,txt('Realização','r',36,PR),330,1395,r); put(fr,txt('Apoio','r',36,PR),800,1395,r); put(fr,lg('08b-logo-global.png',400,150),330,1505,r); put(fr,lg('08c-logo-ulisses-tv.png',230,170),800,1505,r); q_=fr[1430*K:1580*K,590*K:590*K+4]; q_[:]=(q_*(1-.6*r)+255*.6*r).astype(np.uint8)
    return fr
def frame(t):
    if t<tB: fr=rede(gancho(t),t)
    elif t<tD1: fr=chave(t)
    elif t<tW: fr=duelo(0,t,tD1,tW)
    elif t<tD2: fr=donnati(t)
    elif t<tJ: fr=duelo(1,t,tD2,tJ)
    elif t<tD3: fr=jay(t)
    elif t<tD4: fr=duelo(2,t,tD3,tD4)
    elif t<tC: fr=duelo(3,t,tD4,tC)
    elif t<tF: fr=completa(t)
    else: fr=final(t)
    if tB<=t<tB+.4:                                                # a tela do gol abre ao meio pela linha
        u=ei((t-tB)/.38); o=OLD(); s=int(W/2*u*1.05); fr=fr.copy()
        if s<W//2: fr[:,:W//2-s]=o[:,s:W//2]; fr[:,W//2+s:]=o[:,W//2:W-s]; lin(fr,540-s/K,0,1920,1-u); lin(fr,540+s/K,0,1920,1-u)
    if tD1<=t<tD1+.14: k=(t-tD1)/.14; fr=cv2.addWeighted(fr,k,chave(tD1-.01),1-k,0)
    return fr
@lru_cache(None)
def OLD(): return rede(gancho(tB-.02),tB-.02)
# ---------- audio: narracao e torcida reais da live + impactos de edicao (sem musica)
def audio(out):
    N=int(T*SR); X=np.zeros((N,2),np.float32); rs=np.random.default_rng(5)
    def au(a,b):
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',GOL,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
    def fd(x,i,o):
        n,m=int(i*SR),int(o*SR); x[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None]; x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None]; return x
    def add(x,at,g=1.): i=int(at*SR); x=x[:max(0,N-i)]; X[i:i+len(x)]+=x*g
    g2=GOL.replace('gol3-ca-x-vibe-1x2-vibe','gol2-ca-x-vibe-1x1-vibe')
    r=subprocess.run(['ffmpeg','-v','error','-ss','19.95','-t','1.35','-i',g2,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; base=np.frombuffer(r,np.float32).reshape(-1,2)
    gl=int(.6*SR); amb=np.zeros((N+gl,2),np.float32); w=np.hanning(gl)[:,None]
    for at in range(0,N,gl//4): i=rs.integers(0,len(base)-gl); amb[at:at+gl]+=base[i:i+gl]*w*.7
    tt=np.arange(N)/SR; env=np.interp(tt,[0,2,6,tC,tF,tF+1.1,tF+3,T],[1.2,1.8,1.3,1.5,2.0,3.4,2.6,2.2]); add(fd(amb[:N]*env[:,None].astype(np.float32),.1,.9),0)
    add(fd(au(V0,V0+NET+.5),.05,.35),0,.8)
    add(fd(au(26.60,27.57),.04,.12),NET-.05); add(fd(au(30.0,33.17),.12,.5),NET-.05+.85)
    def hit(at,g=.5,f=64):
        n=int(.7*SR); q=np.arange(n)/SR; s=np.sin(2*np.pi*(f*q-20*q**2))*np.exp(-q*7)+np.convolve(rs.normal(size=n),np.ones(24)/24,'same')*np.exp(-q*28)*.8; add(fd(np.repeat(s[:,None],2,1).astype(np.float32),.002,.2),at,g)
    def who(at,g=.16,n=.42):                                        # sopro de transicao, pico em 'at'
        m=int(n*SR); s=rs.normal(size=m); lo=np.convolve(s,np.ones(40)/40,'same')*4; hi=np.convolve(s,np.ones(7)/7,'same')*1.3; p=np.linspace(0,1,m); e=np.where(p<.65,(p/.65)**3,((1-p)/.35)**1.5); s=(lo*(1-p)+hi*p)*e; pan=np.stack([1-p*.5,.5+p*.5],1); add((s[:,None]*pan).astype(np.float32),at-n*.65,g)
    hit(NET,.55)
    who(tB+.1,.2); [hit(tB+.24+.16*k,.28,80+8*k) for k in range(4)]; hit(tB+.4,.45,52)
    for a in (tD1,tW,tD2,tJ,tD3,tD4,tC,tF+.5): who(a,.17)
    for a in (tD1,tD2,tD3,tD4): hit(a+.4,.42); hit(a+.62,.3,90)
    hit(tW+.3,.4); who(tJ+1.6,.2,.3); hit(tJ+1.67,.5); hit(tC+.78,.5,55)
    for a in (1.0,3.05,4.5): hit(tF+a,.5,56)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=200,loudnorm=I=-14:TP=-1.5:LRA=9,volume=5dB,alimiter=limit=0.82:attack=3:release=80:level=0','-ar',str(SR),out],input=X.tobytes())
if __name__=='__main__':
    if sys.argv[1]=='audio': audio(sys.argv[2])
    elif sys.argv[1]=='q':
        for s in sys.argv[3].split(','): Image.fromarray(frame(float(s))).resize((540,960),Image.LANCZOS).save(f'{sys.argv[2]}/q{float(s):05.2f}.jpg',quality=90)
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]); F=round(T*FPS); a,b=F*i//n,F*(i+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',sys.argv[4]],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(np.ascontiguousarray(frame(k/FPS)).tobytes())
        p.stdin.close(); p.wait()
