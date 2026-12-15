# Vini · abertura da live + stingers GOL/REPLAY 15/12 (camadas da Lia)
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
cv2.setNumThreads(1)
P='/home/claude/v/kit/2026-12-15/para-o-vini/abertura-gol-replay/vini-%s-3840x2160.png'
MAG=np.array([233,30,140],np.float32); GLD=np.array([255,196,78],np.float32)
FPS=60
def rd(n): 
    im=cv2.imread(P%n,-1); return cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA if im.shape[2]==4 else cv2.COLOR_BGR2RGB)
def e3(t): t=min(1,max(0,t)); return 1-(1-t)**3
def io(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def back(t):
    t=min(1,max(0,t)); c=1.4; return 1+(c+1)*(t-1)**3+c*(t-1)**2
class S:
    def __init__(s,W,H):
        s.W,s.H=W,H; k=W/3840; s.k=k
        y,x=np.mgrid[0:H,0:W].astype(np.float32)
        s.d=(x+(H-y)*0.36)/(W+H*0.36)      # eixo diagonal 0..1
        s.span=W+H*0.36
        s.yy=(y/H); s.xx=x/W
        s.lc=MAG+(GLD-MAG)*np.clip(1-s.yy,0,1)[...,None]   # magenta embaixo -> dourado em cima
        s.L={}
        for n in ['FUNDO','TOPO','TROFEUS','ABERTURA-lettering','GOL-lettering','REPLAY-lettering']:
            im=rd(n)
            if im.shape[2]==4:
                f=im.astype(np.float32); f[...,:3]*=f[...,3:]/255   # premultiplicado
                im=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA) if k<1 else f
                ys,xs=np.where(im[...,3]>0); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
                s.L[n]=(im[b[1]:b[3],b[0]:b[2]].copy(),b)
            else: s.L[n]=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
    def fundo(s,z):
        if abs(z-1)<1e-4: return s.L['FUNDO'].copy()
        M=np.float32([[z,0,s.W/2*(1-z)],[0,z,s.H*.69*(1-z)]])
        return cv2.warpAffine(s.L['FUNDO'],M,(s.W,s.H),flags=cv2.INTER_LINEAR)
    def put(s,f,n,dx=0,dy=0,sc=1,a=1,c=None,mask=None,glint=None):
        """cola a camada; sc em torno do centro dela; mask(d)=recorte diagonal; glint=posição do brilho"""
        if a<=0.003: return
        im,(x0,y0,x1,y1)=s.L[n]; cx,cy=c or((x0+x1)/2,(y0+y1)/2)
        w,h=(x1-x0)*sc,(y1-y0)*sc
        X=cx+dx+(x0-cx)*sc; Y=cy+dy+(y0-cy)*sc
        ax,ay=max(0,int(X)-1),max(0,int(Y)-1); bx,by=min(s.W,int(X+w)+2),min(s.H,int(Y+h)+2)
        if bx<=ax or by<=ay: return
        M=np.float32([[sc,0,X-ax],[0,sc,Y-ay]])
        l=cv2.warpAffine(im,M,(bx-ax,by-ay),flags=cv2.INTER_LINEAR)
        if mask is not None: l=l*mask[ay:by,ax:bx,None]
        al=l[...,3:]/255*a; r=f[ay:by,ax:bx]
        r*=1-al; r+=l[...,:3]*a
        if glint is not None:
            g=np.exp(-((s.d[ay:by,ax:bx]-glint)/0.018)**2)[...,None]*al*0.6
            r+=(255-r)*g
    def linha(s,f,p,forte=1,wid=0.0022):
        """linha magenta->dourado varrendo + brilho suave"""
        q=s.d-p; g=np.exp(-(q/wid)**4)+0.42*np.exp(-(q/(wid*9))**2)
        g=np.clip(g*forte,0,1)[...,None]; f*=1-g; f+=s.lc*g
def out(W,H,name,alpha,frames,extra=None):
    mtx='scale=out_color_matrix=bt709:out_range=tv,'
    tag=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
    c=['-vf',mtx+('format=yuva420p' if alpha else 'format=yuv420p')]
    c+=(['-c:v','libvpx-vp9','-crf','16','-b:v','0','-auto-alt-ref','0','-deadline','good','-cpu-used','3','-row-mt','1','-threads','4','-g','30'] if alpha
        else ['-c:v','libx264','-preset','medium','-crf','16','-profile:v','high','-movflags','+faststart'])
    return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba' if alpha else 'rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']+c+tag+[name],stdin=subprocess.PIPE)
# ---------- ABERTURA 7 s
DA=7.0
def abertura(s,i):
    t=i/FPS; W,H,k=s.W,s.H,s.k
    f=s.fundo(1.10-0.10*io(t/5.5))
    f+=(255-f)*(s.lc/255)*(0.12*np.exp(-((s.d-(t/DA*1.6-.3))/0.16)**2))[...,None]          # luz que passeia
    sai=-0.12+1.24*io((t-6.15)/0.75)        # saída: linha varre e limpa
    m=np.clip((s.d-sai)*s.span/(6*k)+.5,0,1) if t>6.1 else None
    s.put(f,'TOPO',0,-260*k*(1-e3((t-.55)/.6)),a=e3((t-.55)/.5),mask=m)
    # troféus: sobem grandes no centro (impacto) e assentam embaixo para o lettering
    up=e3((t-.75)/.75); set_=io((t-2.25)/.75)
    sc=2.15+(1.36-2.15)*set_+0.05*min(1,max(0,(t-1.5)/.75))*(1-set_)
    cy=-650*k+set_*(540*k)
    s.put(f,'TROFEUS',0,cy+1300*k*(1-up),sc=sc,a=e3((t-.75)/.4),mask=m,
          glint=(-.1+1.2*(t-1.45)/.8) if 1.45<t<2.25 else None)
    # lettering por último, aberto pela linha
    if t>2.75:
        p=.05+.95*io((t-2.75)/.65); mm=np.clip((p-s.d)*s.span/(6*k)+.5,0,1)
        if m is not None: mm=mm*m
        s.put(f,'ABERTURA-lettering',0,-190*k,sc=1.0+.025*min(1,(t-2.75)/3.4),mask=mm,glint=(-.1+1.2*(t-4.4)/.9) if 4.4<t<5.3 else None)
        if t<3.42: s.linha(f,p,forte=min(1,(3.42-t)/.12))
    if t<.75:                                # entrada: do escuro, a linha revela o palco
        p=-.12+1.24*io(t/.7); r=np.clip((p-s.d)*s.span/(6*k)+.5,0,1)[...,None]
        f=f*r+np.array([10,4,24],np.float32)*(1-r); s.linha(f,p)
    if t>6.1: s.linha(f,sai)
    return np.clip(f,0,255).astype(np.uint8)
# ---------- STINGERS 1,5 s · corte em 750 ms
DS=1.5
def stinger(s,i,n):
    t=i/FPS; k=s.k; rev=n=='REPLAY'
    d=s.d
    f=s.fundo(1.06-.06*t/DS)
    if rev: pass
    a=.28; b=1.16
    I=-.14+1.30*io(t/.34); O=-.14+1.30*io((t-b)/.33)
    if rev: s.d=1-d                           # replay volta: da direita para a esquerda
    f+=(255-f)*(s.lc/255)*(0.20*np.exp(-((s.d-(t/DS*1.5-.25))/0.13)**2))[...,None]
    s.put(f,'TOPO',a=e3((t-.2)/.2))
    L=n+'-lettering'
    if rev: s.put(f,L,sc=1.26,dx=900*k*(1-e3((t-.2)/.32))-60*k*max(0,t-.5),a=e3((t-.2)/.18),glint=-.1+1.2*(t-.55)/.5 if .55<t<1.05 else None)
    else:   s.put(f,L,sc=1.75-.45*back((t-.2)/.3)+.06*max(0,t-.5),a=e3((t-.2)/.14),glint=-.1+1.2*(t-.55)/.5 if .55<t<1.05 else None)
    aa=s.span/(6*k)
    m=np.clip((I-s.d)*aa+.5,0,1)
    if t>b: m=m*np.clip((s.d-O)*aa+.5,0,1)
    al=m.copy()
    for p,on in ((I,t<.36),(O,t>b)):
        if on:
            q=s.d-p; g=np.clip(np.exp(-(q/.0035)**4)+.42*np.exp(-(q/.028)**2),0,1)
            na=g+al*(1-g); w=(g/np.maximum(na,1e-4))[...,None]
            f=f*(1-w)+s.lc*w; al=na
    s.d=d
    al[al<.004]=0
    return np.dstack([np.clip(f,0,255),al*255+.5]).astype(np.uint8)
G=None
def job(x):
    kind,i=x; return (abertura(G,i) if kind=='ABERTURA' else stinger(G,i,kind)).tobytes()
def run(kind,W,H,name):
    global G; G=S(W,H); N=int(FPS*(DA if kind=='ABERTURA' else DS))
    p=out(W,H,name,kind!='ABERTURA',N)
    with Pool(2) as pool:
        for b in pool.imap(job,[(kind,i) for i in range(N)],chunksize=1): p.stdin.write(b)
    p.stdin.close(); assert p.wait()==0; print(name,flush=True)
def still(kind,ts,W=1920,H=1080):
    s=S(W,H); chk=np.full((H,W,3),(40,120,60),np.uint8)
    for t in ts:
        r=abertura(s,int(t*FPS)) if kind=='ABERTURA' else stinger(s,int(t*FPS),kind)
        if r.shape[2]==4: a=r[...,3:]/255.; r=(r[...,:3]*a+chk*(1-a)).astype(np.uint8)
        cv2.imwrite(f'/home/claude/v/q-{kind}-{int(t*1000):04d}.jpg',cv2.resize(r[...,::-1],(960,540),interpolation=cv2.INTER_AREA))

if __name__=='__main__':
    o='/home/claude/v/out/'
    for n in ('GOL','REPLAY'):
        run(n,1920,1080,o+f'STINGER-{n}-1080p60-alfa.webm'); run(n,3840,2160,o+f'STINGER-{n}-4K60-alfa.webm')
    run('ABERTURA',3840,2160,o+'ABERTURA-LIVE-15-12-4K60.mp4')
