# Reels 8 GOLS NUM JOGO SO · Fuleiroos ES 6x2 KV Varzelona (live 15/12) · Vini · 2160x3840 30 qps
# conceito: PLACAR DE ESTADIO (o numero do gol vira como placa) · grafite, osso e vermelho
# uso: render8.py info | audio out.wav | part i n out.mp4 | q pasta t1,t2 | capa
import sys,os,subprocess,math,numpy as np,cv2
from functools import lru_cache
A=os.path.dirname(os.path.abspath(__file__))+'/'; D7=os.path.abspath(A+'../../duas-viradas/fonte')+'/'
sys.path.insert(0,D7); import render7 as R
from render7 import put,txt,panel,cl,eo,ei,io,PchipInterpolator,Image,ImageDraw,ImageFilter,W,H,K,SR,FPS
R.AN=os.path.abspath(A+'../../mata-mata-semipro/fonte')+'/big-shoulders-display-900.ttf'
R.CL=os.path.abspath(A+'../../../../../cortes/2026-12-15')+'/'
R.F={1:'gol1-ful-x-kva-1x0-ful.mp4',2:'gol2-ful-x-kva-2x0-ful.mp4',3:'gol3-ful-x-kva-3x0-ful.mp4',4:'gol4-ful-x-kva-4x0-ful.mp4',5:'gol5-ful-x-kva-4x1-kva.mp4',6:'gol6-ful-x-kva-4x2-kva.mp4',7:'gol7-ful-x-kva-5x2-ful.mp4',8:'gol8-ful-x-kva-6x2-ful.mp4'}
R.A=''                                                             # img() passa a receber caminho inteiro
FUL,KV=A+'ful.png',A+'kv.png'; GLO,ULI,FC,TRO=[D7+n for n in ('global.png','uli.png','fc27.png','tro_semi.webp')]
img=R.img; RED=(226,28,44); DRED=(120,10,22); BONE=(240,236,228); INK=(18,16,20); GRA=(40,38,46); AMB=(255,196,64); GREY=(176,172,180); WHITE=(255,255,255)
Y0,CW,CH=124,814,760; VY,VH=420*K,1008*K; R.VY,R.VH=VY,VH
# segs: trechos do audio/narracao · g bola na rede · cam: enquadramento · cel: comemoracao (ini, fim, x0 ini, x0 fim, largura) · rp: replay (ini, fim, x0)
G=[dict(n=1,sd=0,seg=[(20.3,25.8),(28.25,31.4)],g=22.05,cam=[(20.3,760),(20.9,790),(21.5,930),(22.1,840),(23.3,860)],cel=(27.1,30.75,490,560,790,62),rp=None,pos=(1,0),mi='13 MIN',t='ABRIU A CONTA',psn='IgorNexezz'),
 dict(n=2,sd=0,seg=[(20.2,24.72),(25.1,27.6)],g=22.2,cam=[(20.2,660),(21.2,770),(21.9,760),(22.4,730),(23.6,730)],cel=None,rp=(21.0,22.75,930,900),pos=(2,0),mi='22 MIN',t='AMPLIOU',psn='wJuao'),
 dict(n=3,sd=0,seg=[(20.1,25.0),(25.45,27.9)],g=22.0,cam=[(20.1,640),(20.8,680),(21.5,710),(22,690),(23.4,690)],cel=None,rp=(20.9,22.6,870,850),pos=(3,0),mi='42 MIN',t='JÁ SÃO TRÊS',psn='y_AllanG'),
 dict(n=4,sd=0,seg=[(20.85,26.3),(29.3,32.05)],g=22.3,cam=[(20.8,720),(21.7,780),(22.4,750),(23.8,740)],cel=(28.1,29.18,640,700,640,124),rp=(21.5,22.75,960,920),pos=(4,0),mi='44 MIN',t='4 NO 1º TEMPO',psn='wGurd_'),
 dict(n=5,sd=1,seg=[(20.2,25.0),(27.2,30.3)],g=22.05,cam=[(20.2,800),(21.2,770),(22.1,740),(23.6,740)],cel=(25.52,26.35,665,470,700,50),rp=(21.2,22.5,900,880),pos=(4,1),mi='64 MIN',t='KV DESCONTOU',psn='Casseb__'),
 dict(n=6,sd=1,seg=[(19.3,24.9),(25.3,27.7)],g=22.25,cam=[(19.3,960),(20.2,900),(21.2,970),(21.8,930),(22.4,890),(23.6,880)],cel=None,rp=(21.1,22.75,1140,1060),pos=(4,2),mi='73 MIN',t='E O JOGO ABRIU',psn='Sosa I 5'),
 dict(n=7,sd=0,seg=[(20.3,25.1),(25.5,27.8)],g=22.5,cam=[(20.2,430),(20.9,430),(21.5,290),(22.4,170),(23.6,150)],cel=None,rp=(21.3,22.9,330,150),pos=(5,2),mi='76 MIN',t='VEIO O QUINTO',psn=None),
 dict(n=8,sd=0,seg=[(19.75,23.35),(23.8,27.9)],g=21.4,cam=[(19.7,553),(22.2,553)],cel=(25.65,27.95,540,560,740,20),rp=None,pos=(6,2),mi='90+1 MIN',t='DE PÊNALTI',psn='yGuibran7')]
HOOK=2.7; BAN=2.05; FIN=2.7; FEC=2.4; VA,VD=.5,.9
t=HOOK+BAN; pr=(0,0)
for g in G:
    g['pre']=pr; pr=g['pos']; g['t0']=t; g['s0']=g['seg'][0][0]; g['tg']=t+g['g']-g['s0']; g['tv']=g['tg']+VA; g['tr']=g['tv']+VD-.2
    t+=sum(b-a for a,b in g['seg'])-.12*(len(g['seg'])-1); g['t1']=t; g['ip']=PchipInterpolator(*zip(*g['cam']))
TF=t; TE=TF+FIN; T=TE+FEC
SEQ=[(4,21.95,740),(1,21.6,900),(7,22.0,200)]                      # gancho: tres bolas na rede
# ---------- audio: narracao real inteira, torcida de fundo e batidas de edicao (sem musica)
def audio(out):
    N=int(T*SR); X=np.zeros((N,2),np.float32); rs=np.random.default_rng(8)
    def add(x,at,g=1.): i=max(0,int(at*SR)); x=x[:max(0,N-i)]; X[i:i+len(x)]+=x*g
    base=R.au(2,28.95,30.2); gl=int(.6*SR); amb=np.zeros((N+gl,2),np.float32); w=np.hanning(gl)[:,None]
    for at in range(0,N,gl//4): i=rs.integers(0,len(base)-gl); amb[at:at+gl]+=base[i:i+gl]*w*.7
    add(R.fade(amb[:N].copy(),.2,1.2),0,1.7); add(R.fade(R.au(4,22.0,22.0+HOOK),.03,.15),0)
    def hit(at,g=.4,f=62):
        n=int(.6*SR); q=np.arange(n)/SR; s=np.sin(2*np.pi*(f*q-20*q**2))*np.exp(-q*8); add(R.fade(np.stack([s,s],1).astype(np.float32),.003,.1),at,g)
    def flap(at,g=.22):                                            # estalo da placa
        for k in range(5):
            n=int(.045*SR); s=rs.normal(size=n)*np.exp(-np.arange(n)/SR*110); add(np.stack([s,s],1).astype(np.float32),at+k*.045,g*(1-.12*k))
    hit(.05,.5); [flap(.1+.28*k,.12) for k in range(6)]; hit(1.8,.5); hit(HOOK+.14,.5); hit(HOOK+.42,.34); flap(HOOK,.2)
    for g in G:
        at=g['t0']
        for k,(a,b) in enumerate(g['seg']): add(R.fade(R.au(g['n'],a,b),.05 if k==0 else .12,.12),at); at+=b-a-.12
        flap(g['tv']-.02); hit(g['tv']+.2,.34)
    hit(TF+.1,.45); hit(TF+.5,.35); hit(TE+.05,.5)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=200,loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),out],input=X.tobytes())
# ---------- fundo: painel de LED do estadio
yy,xx=np.mgrid[0:480,0:270].astype(np.float32); yy/=480; xx/=270
@lru_cache(None)
def dots():
    s=18; y,x=np.mgrid[0:H,0:W]; d=((x%s-s/2)**2+(y%s-s/2)**2)<(s*.33)**2; return np.where(d,1.,.62).astype(np.float32)[...,None]
def bg(t,hot=0.):
    w=np.zeros_like(yy)
    for k,(sp,f,a) in enumerate(((.5,3.1,.5),(-.37,5.3,.3),(.8,1.9,.35))): w+=a*(.5+.5*np.sin(f*(yy*1.3+xx*(.6 if k%2 else -.7))*3.14+sp*t*2))**3
    v=np.exp(-((yy-.02)/.28)**2)+np.exp(-((yy-.98)/.3)**2)*.9; m=np.clip(w*.75*(.35+v)+.10+hot,0,1.1)[...,None]
    im=np.array(INK,np.float32)*.9+m*(np.array([190,16,34],np.float32)); im=cv2.resize(np.clip(im,0,255),(W,H),interpolation=cv2.INTER_LINEAR); return (im*dots()).clip(0,255).astype(np.uint8)
def topo(fr,y=150):
    put(fr,img(GLO,w=210),64,y,anc='l'); fr[(y-34)*K:(y+34)*K,300*K:300*K+3]=(190,170,175); put(fr,img(ULI,h=104),326,y-4,anc='l'); put(fr,img(FC,w=190),1016,y,anc='r')
@lru_cache(None)
def flapd(s,w,h,size,dark=False):                                  # uma placa do placar
    c,f=(RED,WHITE) if dark else (BONE,INK)
    im=Image.new('RGBA',(w*K,h*K),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w*K-1,h*K-1),int(min(w,h)*.09*K),fill=c+(255,))
    g=Image.new('L',im.size,0); ImageDraw.Draw(g).rectangle((0,0,w*K,h*K//2),fill=26); sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(Image.composite(g,Image.new('L',im.size,0),im.getchannel('A')))
    im.alpha_composite(sh); d=ImageDraw.Draw(im); ft=R.font('a',size); bb=ft.getbbox(s); d.text(((w*K-bb[0]-bb[2])/2,(h*K-bb[1]-bb[3])/2),s,font=ft,fill=f+(255,)); d.rectangle((0,h*K//2-2*K,w*K,h*K//2+2*K),fill=(0,0,0,150)); return np.asarray(im)
def flip(fr,a,b,u,cx,cy,al=1.):                                    # a -> b, metade de cima cai (u 0..1)
    u=cl(u)
    if u<=0: return put(fr,a,cx,cy,al)
    if u>=1: return put(fr,b,cx,cy,al)
    h=a.shape[0]//2; q=h/K/2
    put(fr,b[:h],cx,cy-q,al); put(fr,a[h:],cx,cy+q,al); s=abs(math.cos(math.pi*u))
    if u<.5: put(fr,a[:h],cx,cy-q*s,al,1,max(.02,s))
    else: put(fr,b[h:],cx,cy+q*s,al,1,max(.02,s))
def placar(fr,t,pre,pos,tg):
    put(fr,panel(1000,172,20,INK,238,RED),540,1534)
    for f,n,x,xt in ((FUL,'FULEIROOS',142,304),(KV,'VARZELONA',938,776)): put(fr,img(f,h=142,w=150),x,1534); put(fr,txt(n,'a',50,maxw=170,sh=0),xt,1534)
    put(fr,txt('×','800',36,GREY,sh=0),540,1534)
    for j,x in ((0,460),(1,620)): flip(fr,flapd(str(pre[j]),106,138,118),flapd(str(pos[j]),106,138,118),(t-tg)/.36,x,1534)
def rodape(fr):
    put(fr,panel(1000,118,20,INK,225),540,1694); put(fr,jose(),138,1685)
    put(fr,txt('NARRAÇÃO','700',22,AMB,track=5,sh=0),224,1666,anc='l'); put(fr,txt('JOSÉ AUGUSTO','a',50,sh=0),224,1710,anc='l'); put(fr,img(ULI,h=92),1010,1694,anc='r'); put(fr,txt('TRANSMISSÃO','700',22,AMB,track=5,sh=0),892,1694,anc='r')
@lru_cache(None)
def jose(): im=Image.open(D7+'jose.png').convert('RGBA').crop((0,0,400,470)); return np.asarray(im.resize((round(400*136*K/470),136*K),Image.LANCZOS))
def band(fr,v):
    fr[VY:VY+VH]=v
    for y in (VY-6,VY+VH): fr[y:y+8]=BONE
def vsrc(n,ts,x0,cw=CW,y0=Y0,flow=False): return R.src(n,ts,x0,y0,cw,round(cw*CH/CW),flow)
def vinheta(fr,g,d):                                               # placa gigante com o numero do gol
    a=eo(d/.16) if d<VD-.2 else 1-ei((d-VD+.2)/.2); h=int(H/2*a)
    if h<=0: return
    f=bg(g['tv']+d,.35); c=f.copy(); s=1+.05*d; n=g['n']
    put(c,txt('GOL','a',190,BONE),540,400); flip(c,flapd(str(n-1),620,860,900),flapd(str(n),620,860,900),(d-.1)/.26,540,930)
    put(c,img(FUL if g['sd']==0 else KV,h=300,w=330,glow=INK),250,1430,cl((d-.22)/.08),1.35-.35*eo((d-.22)/.18)); put(c,txt('FULEIROOS ES' if g['sd']==0 else 'KV VARZELONA','a',112,maxw=560),700,1430,cl((d-.28)/.1))
    fr[:h]=c[H//2-h:H//2] if 0 else c[:h]; fr[H-h:]=c[H-h:]
    if h<H//2: fr[h:h+6]=BONE; fr[H-h-6:H-h]=BONE
def gol(g,t):
    R.need(g['n'],19,31.2); e=t-g['t0']; hot=.3*math.exp(-max(0,t-g['tg'])*3)*(t>=g['tg']); fr=bg(t,hot); n=g['n']; tr=g['tr']; lab=None
    if t<tr: ts=g['s0']+e; v=vsrc(n,ts,float(g['ip'](max(g['cam'][0][0],min(g['cam'][-1][0],ts)))))
    else:
        rp,ce=g['rp'],g['cel']; L=g['t1']-tr; tc=tr if not rp else tr+L*.52 if ce else g['t1']
        if t<tc: a,b,x,y=rp; u=(t-tr)/(tc-tr); v=vsrc(n,a+(b-a)*u,x+(y-x)*u,620 if n!=7 else CW,Y0+95 if n!=7 else Y0,True); lab='REPLAY'
        else: a,b,x,y,cw,cy=ce; u=(t-tc)/(g['t1']-tc); v=vsrc(n,a+(b-a)*u,x+(y-x)*u,cw,cy,True)
    band(fr,v); topo(fr)
    k=cl((e-.05)/.16)*1.; s='GOL %d'%n
    put(fr,flapd(str(n),92,118,104),116,320,k,1.15-.15*eo((e-.05)/.2)); u=t-g['tg']
    if u<0: put(fr,txt('DIVISION SEMI-PRO  ·  15/12','700',25,AMB,track=3),182,282,k,anc='l'); put(fr,txt(g['mi'],'a',84),182,346,k,anc='l')
    else: put(fr,txt('FULEIROOS ES × KV VARZELONA','700',25,AMB,track=2),182,282,anc='l'); put(fr,txt(g['t'],'a',96,maxw=640),182,346,1,1,max(.03,math.sin(math.pi/2*eo(u/.25))),'l')
    put(fr,img(TRO,h=210),946,318); placar(fr,t,g['pre'],g['pos'],g['tg']+.1); rodape(fr)
    if lab and t>tr+.2: put(fr,panel(210,58,12,INK,235,BONE,2),150,470); put(fr,txt(lab,'800',27,BONE,track=4,sh=0),150,470)
    if t>tr+.15:
        a=eo((t-tr-.2)/.25); put(fr,panel(800,158,18,BONE,248),540,1326,a); put(fr,img(FUL if g['sd']==0 else KV,h=126,w=132),226,1326,a)
        put(fr,txt('GOL DE' if g['psn'] else 'GOL DO','800',25,RED,track=5,sh=0),300,1282,a,anc='l'); put(fr,txt(g['psn'] or 'FULEIROOS ES','800' if g['psn'] else 'a',62 if g['psn'] else 84,INK,sh=0,maxw=560),300,1340,a,anc='l')
    d=t-g['tv']
    if 0<=d<VD: vinheta(fr,g,d)
    if e<.16 and n>1: h=int(VH/2*(1-eo(e/.16))); fr[VY:VY+h]=INK; fr[VY+VH-h:VY+VH]=INK
    return fr
def topo2(fr,d):                                                  # escudos e trofeu na faixa de cima do gancho e da capa
    for f,x in ((FUL,200),(KV,540)): put(fr,img(f,h=176,w=186),x,316,cl((d-.1)/.1),1.3-.3*eo((d-.1)/.2))
    put(fr,txt('×','800',60,AMB,sh=0),370,316,cl((d-.2)/.1)); put(fr,img(TRO,h=200),860,314,cl((d-.15)/.1))
def gancho(t):
    k=min(2,int(t/.9)); n,a,x=SEQ[k]; R.need(n,19,31.2); d=t-.9*k; fr=bg(t,.25*math.exp(-d*5)); z=1.+.10*d; cw=int(660/z); v=vsrc(n,a+d*.85,x+(CW-cw)*(.75 if n!=7 else .1),cw,Y0+70)
    if d<.1 and k: v=cv2.addWeighted(v,1,v,0,60*(1-d/.1))
    band(fr,v); topo(fr); topo2(fr,t); c=min(8,1+int(t/.22)); u=(t%.22)/.14 if t<8*.22 and c>1 else 1
    put(fr,txt('NUM JOGO SÓ','a',176,WHITE,maxw=960),540,1615,cl((t-.25)/.12),1.25-.25*eo((t-.25)/.22)); put(fr,txt('FULEIROOS ES × KV VARZELONA','700',34,AMB,track=3),540,1745,cl((t-.6)/.15))
    b=1+.12*math.exp(-max(0,t-1.76)*9)*(t>1.76); flip(fr,flapd(str(max(1,c-1)),300,400,420),flapd(str(c),300,400,420),u,212,1290); put(fr,txt('GOLS','a',330,WHITE),712,1300,1,b); return fr
def banner(t):
    d=t-HOOK; fr=bg(t,.15); p=eo(d/.22); u=lambda a,b=.2: cl((d-a)/b)
    h=int(p*560*K); y=930*K; fr[y-h:y+h,:W//2]=(np.array(BONE)*.98).astype(np.uint8); fr[y-h:y+h,W//2:]=(34,30,36); topo(fr)
    put(fr,txt('DIVISION SEMI-PRO','a',128,WHITE,maxw=960),540,292,u(.1,.1),1.2-.2*eo((d-.1)/.25))
    for f,nm,x,sg,c in ((FUL,'FULEIROOS ES',270,-1,INK),(KV,'KV VARZELONA',810,1,WHITE)):
        q=.14 if sg<0 else .24; e=eo((d-q)/.3); put(fr,img(f,h=430,w=440),x+sg*560*(1-e),820,u(q,.1),1+.02*d); put(fr,txt(nm,'a',94,c,sh=0,maxw=470),x+sg*560*(1-e),1130,u(q,.1))
    put(fr,panel(150,150,75,RED,255),540,820,u(.42,.06),1.8-.8*eo((d-.42)/.2)); put(fr,txt('×','800',92,sh=0),540,816,u(.42,.06))
    put(fr,txt('TERÇA, 15/12','a',84,BONE),540,1580,u(.36)); put(fr,txt('LIGA CLASSIFICATÓRIA  ·  RODADA 19','700',32,AMB,track=3),540,1670,u(.45)); put(fr,img(TRO,h=250),540,1350,u(.5),1.15-.15*eo((d-.5)/.25)); return fr
def final(t):
    d=t-TF; fr=bg(t,.2*math.exp(-d*4)); topo(fr)
    put(fr,txt('QUAL FOI O','a',150),540,330,cl(d/.1),1.2-.2*eo(d/.22)); put(fr,txt('GOL DO JOGO?','a',190,AMB,maxw=960),540,490,cl((d-.1)/.1),1.2-.2*eo((d-.1)/.22))
    a=cl((d-.25)/.15); put(fr,panel(1000,620,24,INK,235,BONE),540,960,a)
    for f,n,x in ((FUL,'FULEIROOS ES',230),(KV,'KV VARZELONA',850)): put(fr,img(f,h=250,w=270),x,820,a); put(fr,txt(n,'a',60,maxw=330,sh=0),x,985,a)
    flip(fr,flapd('0',120,190,170),flapd('6',120,190,170),(d-.35)/.3,470,830,a); flip(fr,flapd('0',120,190,170),flapd('2',120,190,170),(d-.45)/.3,610,830,a)
    for k in range(8): q=cl((d-.5-.06*k)/.12); put(fr,flapd(str(k+1),104,130,112,G[k]['sd']==1),127+118*k,1160,q,1.3-.3*eo((d-.5-.06*k)/.18))
    put(fr,txt('COMENTA DE 1 A 8','a',130,WHITE,maxw=960),540,1420,cl((d-.9)/.15),1.2-.2*eo((d-.9)/.2)); rodape(fr); return fr
def fecho(t):
    d=t-TE; fr=bg(t,.1); put(fr,txt('VEM PRA GLOBAL','a',230,WHITE,maxw=990),540,620,cl(d/.1),1.2-.2*eo(d/.25)); put(fr,txt('GLOBALPROESPORTS.COM','700',36,AMB,track=6),540,780,cl((d-.2)/.2)); a=cl((d-.3)/.2)
    put(fr,panel(980,430,24,INK,235,BONE,2),540,1140,a); put(fr,txt('REALIZAÇÃO','700',26,AMB,track=6,sh=0),290,985,a); put(fr,txt('APOIO','700',26,AMB,track=6,sh=0),790,985,a); put(fr,img(GLO,w=400),290,1165,a); put(fr,img(ULI,h=270),790,1165,a)
    if a>.9: fr[1000*K:1280*K,540*K-1:540*K+2]=(130,120,125)
    put(fr,img(FC,w=230),540,1480,a); o=cl((T-t-.03)/.3); return fr if o>=1 else (fr*o).astype(np.uint8)
def frame(t):
    if t<HOOK: return gancho(t)
    if t<HOOK+BAN: return banner(t)
    if t<TF: return gol(next(g for g in G if t<g['t1']),t)
    return final(t) if t<TE else fecho(t)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='info': print('T',T,[(g['n'],round(g['t0'],2),round(g['tg'],2),round(g['tr'],2),round(g['t1'],2)) for g in G],TF,TE)
    if c=='audio': audio(sys.argv[2])
    if c=='q':
        for s in sys.argv[3].split(','): cv2.imwrite(f'{sys.argv[2]}/q{float(s):05.2f}.jpg',cv2.resize(frame(float(s)),(540,960),interpolation=3)[...,::-1])
    if c=='capa':
        R.need(8,19,31.2); fr=bg(2.5,.1); band(fr,vsrc(8,27.75,560,740,20)); topo(fr); topo2(fr,9); flip(fr,flapd('8',300,400,420),flapd('8',300,400,420),1,212,1290); put(fr,txt('GOLS','a',330,WHITE),712,1300)
        put(fr,txt('NUM JOGO SÓ','a',176,WHITE,maxw=960),540,1615); put(fr,txt('FULEIROOS ES × KV VARZELONA','700',34,AMB,track=3),540,1745); Image.fromarray(fr).save(A+'../capa-8-gols-2160x3840.jpg',quality=92); Image.fromarray(fr).resize((1080,1920),3).save(A+'../capa-8-gols-1080x1920.jpg',quality=93)
    if c=='part':
        i,n=int(sys.argv[2]),int(sys.argv[3]); N=round(T*FPS); a,b=N*i//n,N*(i+1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','1',sys.argv[4]],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
        p.stdin.close(); p.wait()
