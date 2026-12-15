# Vinhetas Match Day 15/12 (Vini) · anima as camadas 4K da Lia · mesmo modelo de 14/12
import sys, re, math, subprocess, os
import numpy as np
from PIL import Image
S='/home/claude/sitevendas/kit/2026-12-15/para-o-vini/vinhetas-match-day/'
OUT=sys.argv[1]; W,H=3840,2160; FPS=30; DUR=5.0; N=150
src=open(S+'base.py').read(); i=src.index('def fundo('); k=src.index('def glow(')
ns={'np':np,'math':math,'Image':Image}; exec(src[i:k],ns); fundo=ns['fundo']
J={'SEMIPRO-1-22h10':'VINHETA-SEMIPRO-1-22h10-CABULOSO-ES-x-VALHALLA-CLUB',
'SEMIPRO-2-22h40':'VINHETA-SEMIPRO-2-22h40-FULEIROOS-ES-x-KV-VARZELONA',
'SERIES-1-23h10':'VINHETA-SERIES-1-23h10-ONZE21-x-SPARTACUS-ES',
'SERIES-2-23h40':'VINHETA-SERIES-2-23h40-NEXUS-SAF-x-MORRO-ALTO-FC'}
P=['1-cabecalho','2-escudo-esq','3-escudo-dir','4-centro-taca-hora','5-site']
def ease(t): t=min(1,max(0,t)); return 1-(1-t)**3
def lay(f,n):
    im=Image.open(S+f+'-'+n+'.png').convert('RGBA'); bb=im.getbbox(); return im.crop(bb),bb[0],bb[1]
def place(fr,l,dx,dy,a):
    if a<=0: return
    im,x,y=l; x+=round(dx); y+=round(dy)
    if a<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda p:int(p*a)))
    cx,cy=max(0,-x),max(0,-y)
    if cx>=im.width or x>=W: return
    fr.alpha_composite(im.crop((cx,cy,im.width,im.height)) if cx or cy else im,(x+cx,y+cy))
def bg(i): return fundo(W,H,t=i/N).convert('RGB').tobytes()
if __name__=='__main__':
    RAW=OUT+'/fundo.rgb'  # 1º passo: fundo 4K nativo; 2º: cada jogo em sequência
    if not os.path.exists(RAW):
        with open(RAW+'.tmp','wb') as h:
            for i in range(N): h.write(bg(i))
        os.rename(RAW+'.tmp',RAW)
    print('fundo ok',flush=True)
    for f,n in J.items():
        A,l,r,c,s=[lay(f,q) for q in P]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
          '-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','16','-threads','2','-rc-lookahead','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',f'{OUT}/{n}.mp4'],stdin=subprocess.PIPE)
        with open(RAW,'rb') as h:
          for i in range(N):
            t=i/FPS; o=1-ease((t-(DUR-.45))/.45); fr=Image.frombytes('RGB',(W,H),h.read(W*H*3)).convert('RGBA')
            e1=ease(t/.5); e2=ease((t-.15)/.6); e3=ease((t-.45)/.5); e4=ease((t-.8)/.5)
            place(fr,A,0,-120*(1-e1),e1*o); place(fr,l,-900*(1-e2),0,e2*o); place(fr,r,900*(1-e2),0,e2*o)
            place(fr,c,0,80*(1-e3),e3*o); place(fr,s,0,0,e4*o)
            p.stdin.write(fr.convert('RGB').tobytes())
        p.stdin.close(); assert p.wait()==0; print(n,flush=True)
