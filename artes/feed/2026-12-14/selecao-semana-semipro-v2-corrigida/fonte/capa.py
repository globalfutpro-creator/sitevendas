from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, subprocess, os
base=Image.open('f_0.png').convert('RGB')
W,H=117,163
pos=[('JayKauZz',341,440),('wHenrico',621,440),('Meireles2323',91,636),('AndreXD090',286,636),('HaphazardMoney8',481,636),('yHLD_18',676,636),('ySenna011',871,636),('TheGordoX77',231,832),('BaloDeus45',481,832),('BNZ_LeoReis',731,832),('casticini_gk',481,1028)]
# patch old star near first mid card top-right using same relative patch from 2nd mid card
d=195
import numpy as np
A=np.asarray(base).astype(float)
x0,y0,x1,y1=91,636,208,799; m=26
ring=np.zeros(A.shape[:2],bool); ring[y0-8:y1+m,x0-m:x1+m]=1; ring[y0:y1,x0:x1]=0; ring[y1:y1+m+2]=0  # keep label area
dx=195
src=np.roll(A,-dx,axis=1)
diff=src.mean(2)
A2=A.copy(); sel=ring & (A.mean(2)>src.mean(2)+4)
A2[sel]=src[sel]*0.85+A[sel]*0.15
base=Image.fromarray(A2.clip(0,255).astype('uint8'))
cards=[]
for n,x,y in pos:
    c=Image.open(f'cards/{n}.png').convert('RGBA').resize((W+2,H+2),Image.LANCZOS)
    # dark shadow under card
    base.paste(c,(x-1,y-1),c)
    cards.append((c,x-1,y-1))
base.save('capa-static.png')
os.makedirs('fr',exist_ok=True)
FPS=30;T=5.0;N=int(FPS*T)
step=0.42;dur=0.55
for i in range(N):
    t=i/FPS; im=base.copy()
    for k,(c,x,y) in enumerate(cards):
        t0=0.25+k*step; p=(t-t0)/dur
        if 0<=p<=1:
            w,h=c.size; band=Image.new('L',(w,h),0); dr=ImageDraw.Draw(band)
            cx=-60+p*(w+120)
            dr.polygon([(cx-18,-10),(cx+18,-10),(cx+18-0.45*h,h+10),(cx-18-0.45*h,h+10)],fill=150)
            band=band.filter(ImageFilter.GaussianBlur(6))
            band=ImageChops.multiply(band,c.split()[3])
            white=Image.new('RGB',(w,h),(255,255,255))
            reg=im.crop((x,y,x+w,y+h))
            reg=Image.composite(white,reg,band)
            im.paste(reg,(x,y))
    im.save(f'fr/{i:04d}.png')
subprocess.run('ffmpeg -v error -y -framerate 30 -i fr/%04d.png -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -movflags +faststart out/01-capa-animada.mp4',shell=True,check=True)
