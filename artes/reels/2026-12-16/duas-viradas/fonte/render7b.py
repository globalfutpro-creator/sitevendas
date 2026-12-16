# VERSAO COM BANNER DO CONFRONTO antes de cada jogo (Cal7, 16/12) · · Vini · 2160x3840 30 fps
# uso: render.py audio out.wav | render.py part i n out.mp4 | render.py q pasta t1,t2
import sys,os,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.interpolate import PchipInterpolator
cv2.setNumThreads(1)
A=os.path.dirname(os.path.abspath(__file__))+'/'
CL=os.path.abspath(A+'../../../../../cortes/2026-12-14')+'/'
W,H,FPS,SR=2160,3840,30,48000; K=2
F={1:'gol1-ca-x-vibe-1x0-ca.mp4',4:'gol4-dth-x-vas-0x1-vas.mp4',7:'gol7-dth-x-vas-2x2-vas.mp4',2:'gol2-ca-x-vibe-1x1-vibe.mp4',3:'gol3-ca-x-vibe-1x2-vibe.mp4',5:'gol5-dth-x-vas-1x1-dth.mp4',6:'gol6-dth-x-vas-2x1-dth.mp4'}
ICE=(150,228,255);VIO=(150,70,255);GOLD=(255,206,96);MAG=(255,40,130);WHITE=(255,255,255)
M1=dict(pill='DIVISION SEMI-PRO  ·  14/12',tro='tro_semi.webp',l=('vibe','VIBE'),r=('ca','ARMENIO'),c=ICE,c2=VIO,bg=((30,14,84),(10,8,40)),time=('VIBE ESPORTS','CLUBE ARMENIO'),camp='DIVISION SEMI-PRO',sub='SEGUNDA, 14/12  ·  22H40',jogo='JOGO 1')
M2=dict(pill='GLOBAL SERIES  ·  GRUPO A  ·  14/12',tro='tro_gs.webp',l=('death','DEATH ES'),r=('vasco','VASCO'),c=GOLD,c2=MAG,bg=((84,10,62),(28,6,34)),time=('DEATH ES','VASCO ESPORTS'),camp='GLOBAL SERIES',sub='GRUPO A  ·  14/12  ·  23H10',jogo='JOGO 2')
# s0 inicio | g bola na rede | sh grito | a,b pula miolo do grito | e fim do grito | p0,p1 frase do narrador | rep replay | cel comemoracao (ini, velocidade, x0)
G=[dict(n=1,m=M1,sd=1,s0=19.95,g=22.05,sh=23.95,a=24.7,b=27.0,e=31.78,p0=32.18,p1=35.72,rx=(1020,880),cel=(27.12,.5,556),cam=[(19.9,540),(20.4,640),(21,950),(21.4,880),(21.8,830),(22.1,780),(22.6,760),(23.4,790),(24.2,800)],pre=(0,0),pos=(0,1),t1='NOS ACRÉSCIMOS',t2='ARMENIO ABRIU',min='45+1 MIN',psn=None),
 dict(n=2,m=M1,sd=0,s0=20.5,g=22.95,sh=26.0,a=26.75,b=29.9,e=32.72,p0=33.08,p1=36.46,rx=(820,820),cel=(26.72,.72,556),cam=[(20,680),(22,680),(23,640),(26,640)],pre=(0,1),pos=(1,1),t1='O VIBE PERDIA',t2='EMPATOU',min='66 MIN',psn='AndreXD090'),
 dict(n=3,m=M1,sd=0,s0=19.55,g=23.6,sh=26.68,a=27.45,b=30.0,e=33.07,p0=33.38,p1=36.9,rx=(860,890),cel=(28.45,.72,556),cam=[(18.5,480),(19.6,640),(20.4,690),(21.6,700),(22.4,790),(22.9,790),(24,740),(27,740)],pre=(1,1),pos=(2,1),t1='FALTAVA POUCO',t2='VIROU',min='82 MIN',psn='wBet0'),
 dict(n=4,m=M2,sd=1,s0=20.72,g=22.9,sh=24.45,a=25.2,b=26.9,e=32.15,p0=32.88,p1=35.4,rx=(350,360),cel=(26.25,.5,556),cam=[(20.7,400),(22,230),(22.8,270),(24.5,280)],pre=(0,0),pos=(0,1),t1='LOGO AOS 2 MIN',t2='VASCO ABRIU',min='2 MIN',psn='Mukessie'),
 dict(n=5,m=M2,sd=0,s0=19.95,g=22.65,sh=24.97,a=25.75,b=29.0,e=32.42,p0=32.95,p1=35.62,rx=(870,900),cel=(26.76,.69,550),cam=[(19,620),(21.2,690),(21.8,795),(23.2,795),(24.4,745),(26,745)],pre=(0,1),pos=(1,1),t1='O DEATH PERDIA',t2='EMPATOU',min='8 MIN',psn='BrunoRTJ'),
 dict(n=6,m=M2,sd=0,s0=18.85,g=22.15,sh=24.1,a=24.85,b=27.3,e=31.45,p0=31.86,p1=34.8,rx=(960,950),cel=(28.92,.58,556),cam=[(18.8,960),(19.2,1060),(19.9,1060),(20.4,930),(20.8,860),(21.4,870),(22,800),(23.6,760),(25,760)],pre=(1,1),pos=(2,1),t1='FIM DO 1º TEMPO',t2='VIROU',min='45+1 MIN',psn='xXAmcs91Xx'),
 dict(n=7,m=M2,sd=1,s0=20.3,g=22.65,sh=24.65,a=25.4,b=26.3,e=28.92,p0=29.12,p1=32.2,rx=(840,900),cel=None,vv=23.25,cam=[(20.3,700),(21.4,860),(22,860),(23.3,850)],pre=(2,1),pos=(2,2),t1='E O VASCO?',t2='EMPATOU',min='58 MIN',psn='Mukessie')]
HOOK=3.1; REW=.55; FIN=2.9; FEC=2.5; VIN=1.25; BAN=2.05
t=HOOK+REW
for g in G:
    if g['pre']==(0,0): g['m']['tb']=t; t+=BAN                      # banner do jogo
    g['t0']=t; g['ts']=t+g['sh']-g['s0']; g['tv']=t+g.get('vv',g['sh'])-g['s0']; g['rep']=(g['g']-.75,g['g']+.45) if g['cel'] else (21.55,23.3)                      # vinheta entra no grito
    g['tp']=g['ts']+(g['a']-g['sh'])+(g['e']-g['b'])/2+.15        # frase do narrador
    g['t1_']=g['tp']+(g['p1']-g['p0'])+.1; g['tg']=t+g['g']-g['s0']+.12; t=g['t1_']
TF=t; TE=TF+FIN; T=TE+FEC
# ---------- audio
def au(n,a,b,tp=1):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',CL+F[n],'-af',f'atempo={tp}','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def fade(x,i=.02,o=.02):
    n=int(i*SR);m=int(o*SR)
    if n:x[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None]
    if m:x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None]
    return x
def audio(out):
    N=int(T*SR); X=np.zeros((N,2),np.float32)
    def add(x,at,g=1.):
        i=int(at*SR); x=x[:max(0,N-i)]; X[i:i+len(x)]+=x*g
    base=au(2,19.95,21.3); rs=np.random.default_rng(7); gl=int(.6*SR); amb=np.zeros((N+gl,2),np.float32); w=np.hanning(gl)[:,None]  # torcida (trecho sem voz) em graos
    for at in range(0,N,gl//4): i=rs.integers(0,len(base)-gl); amb[at:at+gl]+=base[i:i+gl]*w*.7
    add(fade(amb[:N].copy(),.3,1.2),0,1.6)
    add(fade(au(3,21.45,21.45+HOOK),.02,.08),0)
    rng=np.random.default_rng(3); n=int(REW*SR); w=rng.normal(size=n); tt=np.arange(n)/SR
    ph=np.cumsum(500+3500*tt/REW)/SR; tape=np.convolve(w,np.ones(5)/5,'same')*(.55+.45*np.sign(np.sin(2*np.pi*ph*.02)))*.09
    add(fade(np.stack([tape,tape],1).astype(np.float32),.04,.1),HOOK)
    for m in (M1,M2):
        n=int(.5*SR); w=rng.normal(size=n); p=np.linspace(0,1,n); e=np.where(p<.6,(p/.6)**3,((1-p)/.4)**1.5); s=np.convolve(w,np.ones(16)/16,'same')*e*.5; add(np.stack([s*(1-p*.5),s*(.5+p*.5)],1).astype(np.float32),max(0,m['tb']-.3))
        for q,gg in ((.14,.5),(.42,.34)):
            n=int(.6*SR); tt=np.arange(n)/SR; hit=np.sin(2*np.pi*(60*tt-20*tt**2))*np.exp(-tt*8)*gg; add(fade(np.stack([hit,hit],1).astype(np.float32),.004,.1),m['tb']+q)
    for g in G:
        x=.12
        add(fade(au(g['n'],g['s0'],g['a']+x),.05,x),g['t0'])
        t2=g['ts']+g['a']-g['sh']; add(fade(au(g['n'],g['b'],g['e']+.1,2),x,.05),t2)
        add(fade(au(g['n'],g['p0']-.06,g['p1']+.06),.04,.12),g['tp']-.06)
        n=int(.5*SR); tt=np.arange(n)/SR; hit=np.sin(2*np.pi*(62*tt-22*tt**2))*np.exp(-tt*9)*.28; add(fade(np.stack([hit,hit],1).astype(np.float32),.004,.1),g['tv']+.16)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=200,loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),out],input=X.tobytes())
# ---------- desenho
def cl(x):return max(0.,min(1.,x))
def eo(x):return 1-(1-cl(x))**3
def ei(x):return cl(x)**3
def io(x):x=cl(x);return x*x*(3-2*x)
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf';MO='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
@lru_cache(None)
def font(k,s):
    f=ImageFont.truetype(AN if k=='a' else MO,int(s*K))
    if k!='a': f.set_variation_by_axes([int(k)])
    return f
@lru_cache(None)
def txt(s,k,size,fill=WHITE,ital=0.,track=0,sh=1,maxw=0):
    while maxw and font(k,size).getlength(s)/K+track*len(s)>maxw: size-=2
    f=font(k,size); w=int(f.getlength(s)+track*K*len(s)); p=int(24*K); h=int(size*K*1.5)
    im=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0)); lay=Image.new('L',im.size,0); d=ImageDraw.Draw(lay)
    if track:
        x=p
        for c in s: d.text((x,im.height/2),c,font=f,fill=255,anchor='lm'); x+=f.getlength(c)+track*K
    else: d.text((im.width/2,im.height/2),s,font=f,fill=255,anchor='mm')
    if ital:
        lay=lay.transform(im.size,Image.AFFINE,(1,ital,-ital*im.height/2,0,1,0),Image.BICUBIC)
    if sh:
        im.paste((0,0,0,170),(0,0),lay.filter(ImageFilter.GaussianBlur(7*K)))
    c=Image.new('RGBA',im.size,fill+(255,)); c.putalpha(lay); im.alpha_composite(c); return arr(im)
def arr(im): return np.asarray(im.convert('RGBA'))
@lru_cache(None)
def img(n,h=0,w=0,glow=None):
    im=Image.open(A+n).convert('RGBA'); im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
    r=(h*K/im.height) if h and not w else (w*K/im.width) if w and not h else min(h*K/im.height,w*K/im.width)
    im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    if glow:
        p=40*K; b=Image.new('RGBA',(im.width+2*p,im.height+2*p),glow+(0,)); m=Image.new('L',b.size,0); m.paste(im.getchannel('A'),(p,p)); m=m.filter(ImageFilter.GaussianBlur(16*K)).point(lambda v:int(v*.75)); b.putalpha(m); b.alpha_composite(im,(p,p)); im=b
    return arr(im)
def put(fr,a,cx,cy,al=1.,sc=1.,sy=1.,anc='m'):
    if al<=.004: return
    if sc!=1 or sy!=1:
        a=cv2.resize(a,(max(1,round(a.shape[1]*sc)),max(1,round(a.shape[0]*sc*sy))),interpolation=cv2.INTER_AREA if sc<1 or sy<1 else cv2.INTER_LINEAR)
    h,w=a.shape[:2]; x=round(cx*K-(w/2 if anc=='m' else 0 if anc=='l' else w)); y=round(cy*K-h/2)
    x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    s=a[y0-y:y1-y,x0-x:x1-x]; m=s[...,3:].astype(np.float32)*(al/255); R=fr[y0:y1,x0:x1]
    R[:]=(R*(1-m)+s[...,:3]*m+.5).astype(np.uint8)
@lru_cache(None)
def panel(w,h,r,fill,al,line=None,lw=3):
    im=Image.new('RGBA',(w*K,h*K),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((lw,lw,w*K-lw-1,h*K-lw-1),r*K,fill=fill+(al,),outline=(line+(255,)) if line else None,width=lw*K if line else 0); return arr(im)
yy,xx=np.mgrid[0:240,0:135].astype(np.float32); yy/=240; xx/=135
def bg(t,m,v=0.):                                                  # faixas diagonais que "viram" de lado
    a,b=np.array(m['bg'][0],np.float32),np.array(m['bg'][1],np.float32)
    u=xx*.9+yy*1.5-.06*t; s=.5+.5*np.sin(u*5.2); s=s**1.6
    q=np.exp(-(((xx-.15-.2*math.sin(t*.5))/.55)**2+((yy-.1)/.22)**2)); r=np.exp(-(((xx-.85+.2*math.sin(t*.4))/.55)**2+((yy-.9)/.22)**2))
    c1,c2=np.array(m['c2'],np.float32),np.array(m['c'],np.float32)
    im=b+(a-b)*s[...,None]+c1*(q*.42)[...,None]+c2*(r*.16)[...,None]+c1*(r*.22)[...,None]
    return cv2.resize(np.clip(im,0,255),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
# ---------- video
Y0,CH,CW,VY,VH=137,800,857,448*K,1008*K
cache={}
def need(n,a,b):
    if n in cache and cache[n][0]<=a and cache[n][1]>=b: return
    cap=cv2.VideoCapture(CL+F[n]); fs=[]; i0=int(a*30); cap.set(cv2.CAP_PROP_POS_FRAMES,i0)
    for i in range(i0,min(1110,int(b*30)+3)):
        ok,f=cap.read()
        if not ok: break
        fs.append(cv2.imencode('.jpg',f[:940],[cv2.IMWRITE_JPEG_QUALITY,99])[1])
    cache.clear(); cache[n]=(a,b,i0,fs)
@lru_cache(4)
def raw(n,i):
    a,b,i0,fs=cache[n]; return cv2.imdecode(fs[max(0,min(len(fs)-1,i-i0))],1)[...,::-1]
dis=cv2.DISOpticalFlow_create(2)
def src(n,ts,x0,y0=Y0,cw=CW,ch=CH,flow=False):
    f=ts*30; i=int(math.floor(f+1e-3)); u=f-i; x0=max(0,min(1920-cw,x0)); M=np.float32([[W/cw,0,-x0*W/cw],[0,VH/ch,-y0*VH/ch]])
    a=raw(n,i)
    if flow and u>.12:
        b=raw(n,i+1); g0,g1=cv2.cvtColor(a,6+1),cv2.cvtColor(b,6+1); fl=dis.calc(g0,g1,None); h,w=g0.shape; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        A0=cv2.remap(a,gx-fl[...,0]*u,gy-fl[...,1]*u,1,borderMode=1); B0=cv2.remap(b,gx+fl[...,0]*(1-u),gy+fl[...,1]*(1-u),1,borderMode=1); a=cv2.addWeighted(A0,1-u,B0,u,0)
    o=cv2.warpAffine(a,M,(W,VH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    bl=cv2.GaussianBlur(o,(0,0),2.6); return cv2.addWeighted(o,1.55,bl,-.55,0)
def band(fr,v,m):
    fr[VY:VY+VH]=v
    for y in (VY-5,VY+VH): fr[y:y+6]=m['c']
def topo(fr):
    put(fr,img('global.png',w=210),64,118,anc='l'); fr[(84)*K:(152)*K,300*K:300*K+3]=(170,160,200); put(fr,img('uli.png',h=104),326,114,anc='l'); put(fr,img('fc27.png',w=190),1016,118,anc='r')
def titulo(fr,m,t,ta,s,cor,k=1.):                                  # o texto vira como placa
    d=t-ta
    if d<0: return
    sy=max(.02,math.sin(math.pi/2*eo(d/.28))); put(fr,txt(s,'a',122,cor,ital=.12,maxw=760),70-24,345,1,k,sy,'l')
def placar(fr,m,t,pre,pos,tg):
    put(fr,panel(1000,168,26,(12,8,34),225,m['c']),540,1566)
    for (k,n),x,xt in ((m['l'],140,305),(m['r'],940,775)):
        put(fr,img(k+'.png',h=142,w=150),x,1566); put(fr,txt(n,'a',42,maxw=158),xt,1566)
    put(fr,txt('×','800',40,m['c'],sh=0),540,1568)
    for j,x in ((0,458),(1,622)):
        u=(t-tg)/.34; a,b=pre[j],pos[j]; v=b if u>=.5 else a; sy=1. if a==b or u<=0 or u>=1 else max(.03,abs(math.cos(math.pi*u)))
        hot=a!=b and 0<=t-tg
        put(fr,panel(104,134,14,(m['c'] if hot else (34,24,78)),255),x,1566,1,1,sy); fr_c=(16,8,40) if hot else WHITE
        put(fr,txt(str(v),'a',104,fr_c,sh=0),x,1560,1,1,sy)
@lru_cache(None)
def jose():
    im=Image.open(A+'jose.png').convert('RGBA'); im=im.crop((0,0,400,470)); r=150*K/470; im=im.resize((round(400*r),150*K),Image.LANCZOS); return arr(im)
def rodape(fr,m):
    put(fr,panel(1000,128,22,(12,8,34),200),540,1762); put(fr,jose(),140,1751)
    put(fr,txt('NARRAÇÃO','700',24,m['c'],track=5,sh=0),250-24,1732,anc='l'); put(fr,txt('JOSÉ AUGUSTO','a',46,sh=0),250-24,1778,anc='l')
    put(fr,img('uli.png',h=100),1010,1762,anc='r'); put(fr,txt('TRANSMISSÃO','700',24,m['c'],track=5,sh=0),866+24,1762,anc='r')
def diag(fr,p,c1,c2):                                              # duas placas diagonais fecham (p 0..1)
    if p<=0: return
    k=H*.16; a=-k+(W/2+k+6)*p
    pts=lambda l:np.int32(l)
    cv2.fillPoly(fr,[pts([(0,0),(a+k,0),(a-0*k,H),(0,H)]) if 0 else pts([(0,0),(a+k/1,0),(a-k+k*0,H),(0,H)])],c1)
    b=W-a
    cv2.fillPoly(fr,[pts([(W,0),(b+k,0),(b-k,H),(W,H)])],c2)
def vinheta(fr,g,d,t):
    m=g['m']; p=eo(d/.2) if d<.9 else 1-ei((d-.95)/.3)
    diag(fr,p*1.0,tuple(int(v*.42) for v in m['c2']),tuple(int(v*.30) for v in m['c2']))
    if .1<d<1.12:
        a=cl((d-.1)/.1)*(1-cl((d-1.0)/.12)); s=1.5-.5*eo((d-.1)/.28)+.04*d
        put(fr,img(m['lr'[g['sd']]][0]+'.png',h=560,w=620,glow=m['c']),540,820,a,s)
        put(fr,txt('GOL','a',330,m['c'],ital=.12),540,1290,a,1.25-.25*eo((d-.2)/.25)); put(fr,txt('DO '+m['time'][g['sd']],'a',96,ital=.12,maxw=900),540,1560,a*cl((d-.28)/.12))
def banner(t,m):                                                  # tela do confronto: as duas placas batem no meio e os escudos entram
    d=t-m['tb']; fr=bg(t,m); p=eo(d/.22); k1=tuple(int(v*.50) for v in m['c2']); k2=tuple(int(v*.26) for v in m['c2'])
    diag(fr,p,k1,k2)
    topo(fr); u=lambda a,b=.2: cl((d-a)/b)
    put(fr,panel(230,66,14,(12,8,34),235,m['c'],2),540,262,u(.2)); put(fr,txt(m['jogo'],'800',34,sh=0,track=3),540,262,u(.2))
    put(fr,txt(m['camp'],'a',128,m['c'],ital=.12,maxw=940),540,392,u(.16,.1),1.3-.3*eo((d-.16)/.25)); put(fr,txt(m['sub'],'700',36,track=3),540,502,u(.35))
    for (kk,n),x,y,sg,nm in ((m['l'],278,810,-1,m['time'][0]),(m['r'],802,810,1,m['time'][1])):
        q=.14 if sg<0 else .22; e=eo((d-q)/.32); al=u(q,.1)
        put(fr,img(kk+'.png',h=430,w=425,glow=(8,4,24)),x+sg*600*(1-e),y,al,1+.02*d); put(fr,txt(nm,'a',88,ital=.12,maxw=450),x+sg*600*(1-e),y+310,al)
    put(fr,txt('×','800',130,m['c']),540,810,u(.42,.06),2-eo((d-.42)/.22))
    put(fr,img(m['tro'],h=420,glow=m['c2']),540,1430,u(.4),1.15-.15*eo((d-.4)/.3)); rodape(fr,m)
    return fr
def frame(t):
    for m in (M1,M2):
        if m['tb']<=t<m['tb']+BAN:
            fr=banner(t,m); e=m['tb']+BAN-t
            if e<.12: fr=cv2.addWeighted(fr,cl(e/.12),_jogo(m['tb']+BAN),1-cl(e/.12),0)
            return fr
    return _jogo(t)
def _jogo(t):
    if t<HOOK+REW:
        m=M1; need(3,18.9,32); fr=bg(t,m)
        if t<HOOK:
            ts=21.45+t; z=eo((t-.2)/1.6); cw=int(CW-190*z); ch=round(cw*CH/CW); x0=camx(G[1],ts)+(CW-cw)*.72; v=src(3,ts,x0,Y0+(CH-ch)*.42,cw,ch)
        else:
            u=(t-HOOK)/REW; ts=24.5-5.2*u; v=src(3,ts,camx(G[1],ts)); rs=np.random.default_rng(int(t*30)); v=v.copy()
            for _ in range(7):
                y=rs.integers(0,VH-90); h=rs.integers(20,90); v[y:y+h]=np.roll(v[y:y+h],int(rs.integers(-160,160)),1); v[y:y+4]=235
        band(fr,v,m); topo(fr)
        d=t
        put(fr,txt('7 GOLS','a',165,ital=.12,maxw=960),540,268,cl(d/.1),1.2-.25*eo(d/.25))
        put(fr,txt('E DUAS VIRADAS NA MESMA NOITE','a',62,GOLD,ital=.12),540,396,cl((d-.3)/.15))
        for mm,x,ti in ((M1,290,.7),(M2,790,1.0)):
            a=cl((d-ti)/.15); yb=1640
            put(fr,panel(460,290,30,(12,8,34),225,mm['c']),x,yb,a); put(fr,img(mm['l'][0]+'.png',h=205,w=220),x-112,yb,a,1.3-.3*eo((d-ti)/.25)); put(fr,img(mm['r'][0]+'.png',h=150,w=170),x+128,yb,a); put(fr,txt('×','800',48,mm['c'],sh=0),x+20,yb,a)
        if t>=HOOK: put(fr,txt('◀◀','700',90),540,950) if 0 else tri(fr)
        return fr
    if t<TF:
        g=next(g for g in G if t<g['t1_']); m=g['m']; need(g['n'],g['s0']-.2,32); fr=bg(t,m); d=t-g['tv']
        tr=g['tv']+VIN-.3; rd=(g['tp']-tr); a,b=g['rep']
        if t<tr: ts=g['s0']+t-g['t0']; v=src(g['n'],ts,camx(g,ts))
        elif t<g['tp']:
            u=(t-tr)/rd; ts=a+(b-a)*u; cw=690; ch=round(cw*CH/CW); v=src(g['n'],ts,g['rx'][0]+(g['rx'][1]-g['rx'][0])*u,Y0+92,cw,ch,flow=True)
        else:
            c,sp,x=g['cel'] or (0,0,0); v=src(7,22.15+(t-g['tp'])/(g['t1_']-g['tp'])*1.15,1010+60*eo((t-g['tp'])/3),Y0+150,600,round(600*CH/CW),flow=True) if not g['cel'] else src(g['n'],c+(t-g['tp'])*sp,x,0,814,760)
        band(fr,v,m); topo(fr)
        put(fr,txt(m['pill'],'700',27,m['c'],track=4),70-24,232,anc='l'); put(fr,img(m['tro'],h=250),930,312)
        if t<g['tg']: titulo(fr,m,t,g['t0']+.05,g['t1'],WHITE)
        else: titulo(fr,m,t,g['tg'],g['t2'],m['c'],1.0)
        placar(fr,m,t,g['pre'],g['pos'],g['tg']); rodape(fr,m)
        if t<g['tv']: a=cl((t-g['t0']-.1)/.2); put(fr,panel(340,62,14,(12,8,34),230,m['c'],2),225,500,a); put(fr,txt(f"GOL {g['n']}  ·  {g['min']}",'800',29,sh=0),225,500,a)
        elif tr+.3<t<g['tp']: put(fr,panel(230,62,14,(12,8,34),230,m['c'],2),170,500); put(fr,txt('REPLAY','800',29,m['c'],track=4,sh=0),170,500)
        if t>=g['tp']:
            a=eo((t-g['tp']-.1)/.3); put(fr,panel(760,150,22,(12,8,34),235,m['c']),540,1356,a); put(fr,img(m['lr'[g['sd']]][0]+'.png',h=116,w=124),540-300,1356,a)
            put(fr,txt('GOL DE' if g['psn'] else 'GOL DO','700',25,m['c'],track=5,sh=0),330-24,1318,a,anc='l'); put(fr,txt(g['psn'] or 'CLUBE ARMENIO','a',66,sh=0,maxw=540),330-24,1372,a,anc='l')
        if d>=0: vinheta(fr,g,d,t)
        e=t-g['t0']
        if g['pre']!=(0,0) and e<.22: diag(fr,1-eo(e/.22),tuple(int(v*.42) for v in m['c2']),tuple(int(v*.30) for v in m['c2']))
        e=g['t1_']-t
        if e<.14: diag(fr,1-cl(e/.14),tuple(int(v*.42) for v in m['c2']),tuple(int(v*.30) for v in m['c2']))
        return fr
    if t<TE:
        d=t-TF; fr=bg(t,dict(M1,bg=((62,18,110),(16,8,44)),c2=VIO,c=GOLD)); topo(fr)
        put(fr,txt('QUAL FOI','a',150,ital=.12,maxw=960),540,330,cl(d/.12),1.15-.15*eo(d/.25)); put(fr,txt('O GOL DA NOITE?','a',150,GOLD,ital=.12,maxw=960),540,500,cl((d-.12)/.12),1.15-.15*eo((d-.12)/.25))
        for m,s,y,ti in ((M1,'2 × 1',860,.25),(M2,'2 × 2',1290,.4)):
            a=eo((d-ti)/.3); put(fr,panel(980,380,34,(12,8,34),225,m['c']),540,y,a); put(fr,txt(m['pill'].split('  ·  14')[0]+'  ·  FINAL','700',26,m['c'],track=4,sh=0),540,y-142,a)
            for (k,n),x in ((m['l'],200),(m['r'],880)): put(fr,img(k+'.png',h=200,w=230),x,y-8,a); put(fr,txt(n,'a',44,sh=0),x,y+136,a)
            put(fr,txt(s,'a',160,sh=0),540,y+10,a,1.2-.2*eo((d-ti)/.3))
        put(fr,txt('COMENTA DE 1 A 7','a',84,GOLD,ital=.12),540,1600,cl((d-.8)/.2)); return fr
    d=t-TE; fr=bg(t,dict(M1,bg=((62,18,110),(16,8,44)),c2=VIO,c=GOLD))
    put(fr,txt('VEM PRA GLOBAL','a',210,ital=.12,maxw=980),540,640,cl(d/.12),1.2-.2*eo(d/.28)); put(fr,txt('GLOBALPROESPORTS.COM','700',36,GOLD,track=6),540,800,cl((d-.25)/.2))
    a=cl((d-.35)/.25); put(fr,panel(980,420,34,(12,8,34),215,(120,90,200),2),540,1180,a)
    put(fr,txt('REALIZAÇÃO','700',26,GOLD,track=6,sh=0),290,1030,a); put(fr,txt('APOIO','700',26,GOLD,track=6,sh=0),790,1030,a)
    put(fr,img('global.png',w=400),290,1205,a); put(fr,img('uli.png',h=270),790,1205,a); fr[1040*K:1320*K,540*K-1:540*K+2]=(130,110,190) if a>.9 else fr[1040*K:1320*K,540*K-1:540*K+2]
    put(fr,img('fc27.png',w=230),540,1520,a)
    o=cl((T-t-.03)/.35); return fr if o>=1 else (fr*o).astype(np.uint8)
def tri(fr):
    for x in (440,560): 
        cv2.fillPoly(fr,[np.int32([(x*K,950*K),((x+110)*K,880*K),((x+110)*K,1020*K)])],(255,255,255))
def camx(g,ts):
    if 'ip' not in g: g['ip']=PchipInterpolator(*zip(*g['cam']))
    return float(g['ip'](max(g['cam'][0][0],min(g['cam'][-1][0],ts))))
if __name__=='__main__':
    c=sys.argv[1]
    if c=='info':
        print('T',T); [print(g['psn'],round(g['t0'],2),'gol',round(g['tg'],2),'vin',round(g['tv'],2),'frase',round(g['tp'],2),'fim',round(g['t1_'],2)) for g in G]; print(TF,TE)
    if c=='audio': audio(sys.argv[2])
    if c=='q':
        for s in sys.argv[3].split(','): cv2.imwrite(f'{sys.argv[2]}/q{float(s):05.2f}.jpg',cv2.resize(frame(float(s)),(540,960),interpolation=3)[...,::-1])
    if c=='part':
        i,n=int(sys.argv[2]),int(sys.argv[3]); N=round(T*FPS); a,b=N*i//n,N*(i+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',sys.argv[4]],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
        p.stdin.close(); p.wait()
