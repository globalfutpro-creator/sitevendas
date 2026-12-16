import cv2,numpy as np,subprocess
S=2;W,H=1080*S,1350*S;FPS=30;N=180
base=cv2.imread('b.jpg').astype(np.float32);assert base.shape[:2]==(H,W)
BL=(255,120,70);PK=(165,60,255)
def seg(pts):return [np.array(p,float) for p in pts]
# (inicio,fim,cor,pontos)
P=[]
for c,xs,m in((BL,(330,352,374,435,491,540),0),(PK,(750,728,706,645,589,540),0)):
  a,b,d,e,f,g=xs
  for y1,y2,ym in((445,575,510),(757,887,822)):
    P.append((.5,1.7,c,seg([(a,y1),(b,y1),(b,ym),(d,ym)])));P.append((.5,1.7,c,seg([(a,y2),(b,y2),(b,ym),(d,ym)])))
  P.append((1.8,2.8,c,seg([(e,556),(e,642)])));P.append((1.8,2.8,c,seg([(e,776),(e,690)])))
  P.append((2.9,4.1,c,seg([(f,666),(g,666),(g,915)])))
B=[]
for c,x0,x1,s0,s1 in((BL,374,496,379,491),(PK,584,706,589,701)):
  B+= [(1.6,c,x0,464,x1,556),(1.6,c,x0,776,x1,868),(2.7,c,s0,642,s1,690)]
def sub(p,a,b):
  L=[np.linalg.norm(p[i+1]-p[i]) for i in range(len(p)-1)];T=sum(L);a*=T;b*=T;o=[];s=0
  for i,l in enumerate(L):
    lo,hi=max(a,s),min(b,s+l)
    if hi>lo:
      d=(p[i+1]-p[i])/l;o.append((p[i]+d*(lo-s),p[i]+d*(hi-s)))
    s+=l
  return o
I=lambda p:tuple(int(round(v*S)) for v in p)
# mascara do trofeu
x0,x1,y0,y1=415*S,665*S,905*S,1252*S
r=base[y0:y1,x0:x1];m=((r[...,0]-r[...,2])<45).astype(np.uint8)*255
m[r[...,2]<75]=0
# limita a barra branca fora do trofeu
yy,xx=np.mgrid[y0:y1,x0:x1]/S
m[(yy>1006)&(yy<1022)&((xx<443)|(xx>637))]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)))
q,lab,st,_=cv2.connectedComponentsWithStats(m);m=np.where(lab==1+st[1:,4].argmax(),255,0).astype(np.uint8)
m=cv2.erode(m,np.ones((3,3)));m=cv2.GaussianBlur(m,(0,0),2).astype(np.float32)/255
cv2.imwrite('mask.png',m*255)
ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -movflags +faststart 4k.mp4',shell=True,stdin=subprocess.PIPE)
for n in range(N):
  t=n/FPS;f=base.copy();glow=np.zeros((H//4,W//4,3),np.float32);core=[]
  for a,b,c,p in P:
    u=(t-a)/(b-a)
    if 0<u<1:
      u=u*u*(3-2*u);h=u*1.45
      for q,w in sub(p,max(0,h-.45),min(1,h)):
        cv2.line(f,I(q),I(w),c,5*S);cv2.line(glow,tuple(int(v*S/4) for v in q),tuple(int(v*S/4) for v in w),c,5)
  for a,c,bx0,by0,bx1,by1 in B:
    k=np.sin(np.pi*np.clip((t-a)/1.1,0,1))
    if k>.01:
      o=f[by0*S-12:by1*S+12,bx0*S-12:bx1*S+12].copy()
      cv2.rectangle(f,(bx0*S,by0*S),(bx1*S,by1*S),c,3*S)
      R=f[by0*S-12:by1*S+12,bx0*S-12:bx1*S+12];R[:]=o*(1-k)+R*k
      cv2.rectangle(glow,(bx0*S//4,by0*S//4),(bx1*S//4,by1*S//4),tuple(v*k for v in c),3)
  if glow.any():
    g=cv2.GaussianBlur(glow,(0,0),7)*1.1;f+=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
  u=(t-4.0)/1.5
  if 0<u<1:
    pos=380+u*440;d=(xx-pos)+(yy-1080)*.45
    f[y0:y1,x0:x1]+=(m*np.exp(-(d/26)**2)*95*np.sin(np.pi*u)**.5)[...,None]
  ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
ff.stdin.close();ff.wait()
