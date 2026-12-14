import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.argv=[sys.argv[0], sys.argv[1]]+sys.argv[2:]
import render_v2 as V
W,H,FPS=1080,1920,30; OPEN=7.5; N=int(OPEN*FPS)
src=sys.argv[2]; out=sys.argv[3]
rd=subprocess.Popen(['ffmpeg','-loglevel','error','-i',src,'-t',str(OPEN),'-vf','fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
last=None
for i in range(N):
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: b=last
    last=b; t=i/FPS
    img=Image.frombytes('RGB',(W,H),b).convert('RGBA')
    if t<.4: img.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*(1-t/.4)))))
    lt=t-5.7
    if lt>0:
        a=V.ease(lt/.35); sc=1.35-.35*V.ease(lt/.45)
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([0,1300,W,H],fill=(0,0,0,int(170*a)))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(80)))
        Lt=Image.new('RGBA',(W,520),(0,0,0,0))
        V.glow_text(Lt,(W//2,80),'GLOBAL SERIES',V.F(V.XB,62),(255,255,255),glow=(150,90,255,255),gr=20)
        V.glow_text(Lt,(W//2,230),'OS GRUPOS',V.F(V.BLK,150),(255,214,90),glow=(255,160,40,255),gr=28)
        V.glow_text(Lt,(W//2,390),'ESTÃO DEFINIDOS',V.F(V.BLK,104),(255,255,255),glow=(150,90,255,255),gr=22)
        V.paste_c(img,Lt,W//2,1600,sc,a)
    img.alpha_composite(V.TOPO)
    dt=t-(OPEN-.05)
    if dt>=0: img.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,235)))
    wr.stdin.write(img.convert('RGB').tobytes())
wr.stdin.close(); wr.wait()
