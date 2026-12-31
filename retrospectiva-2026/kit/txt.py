# Gera PNGs de texto (1080x1920, fundo transparente) com tipografia Inter Display
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, json, os
S=2 if '4k' in sys.argv else 1
W,H=1080*S,1920*S
OUT='txt4k/' if S==2 else 'txt/'
F='/usr/share/fonts/opentype/inter/'
def font(name,size): return ImageFont.truetype(F+name,size*S)
GOLD=[(255,226,140),(232,176,60)]
def grad_text(draw_img, xy, text, fnt, colors, anchor='mm'):
    d=ImageDraw.Draw(draw_img)
    bbox=d.textbbox(xy,text,font=fnt,anchor=anchor)
    w,h=bbox[2]-bbox[0],bbox[3]-bbox[1]
    mask=Image.new('L',draw_img.size,0); ImageDraw.Draw(mask).text(xy,text,font=fnt,fill=255,anchor=anchor)
    g=Image.new('RGBA',draw_img.size)
    gd=ImageDraw.Draw(g)
    for y in range(bbox[1],bbox[3]+1):
        t=(y-bbox[1])/max(1,h)
        c=tuple(int(colors[0][i]*(1-t)+colors[1][i]*t) for i in range(3))
        gd.line([(0,y),(W,y)],fill=c+(255,))
    draw_img.paste(g,(0,0),mask)
def shadow_layer(img,blur=18,alpha=170):
    blur=blur*S
    a=img.split()[3].filter(ImageFilter.GaussianBlur(blur))
    sh=Image.new('RGBA',img.size,(10,0,25,0)); sh.putalpha(a.point(lambda v:min(255,int(v*alpha/255))))
    out=Image.new('RGBA',img.size,(0,0,0,0)); out.alpha_composite(sh); out.alpha_composite(img); return out
def make(name, lines):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(img)
    for L in lines:
        if 'band' in L:
            y0,y1=L['band'][0]*S,L['band'][1]*S
            for y in range(y0,y1):
                t=min(y-y0,y1-y)/max(1,(y1-y0)*0.25)
                d.line([(0,y),(W,y)],fill=(14,4,30,int(225*min(1,t))))
            continue
        fnt=font(L.get('font','InterDisplay-Black.otf'),L['size'])
        xy=(L.get('x',W//(2*S))*S,L['y']*S)
        if L.get('gold'): grad_text(img,xy,L['t'],fnt,GOLD)
        else: d.text(xy,L['t'],font=fnt,fill=tuple(L.get('c',(255,255,255)))+(255,),anchor='mm')
    shadow_layer(img).save(OUT+name+'.png')
os.makedirs(OUT,exist_ok=True)
spec=json.load(open(sys.argv[1]))
for k,v in spec.items(): make(k,v)

# logos lado a lado
g=Image.open('src/logo_global.png').convert('RGBA'); u=Image.open('src/logo_ulisses.png').convert('RGBA')
gh=170*S; g=g.resize((int(g.width*gh/g.height),gh),Image.LANCZOS)
uh=230*S; u=u.resize((int(u.width*uh/u.height),uh),Image.LANCZOS)
gap=55*S; total=g.width+gap+4*S+gap+u.width; x0=(W-total)//2
def place(y):
    y=y*S; L2=Image.new('RGBA',(W,H),(0,0,0,0))
    L2.alpha_composite(g,(x0,y+(uh-gh)//2))
    ImageDraw.Draw(L2).rectangle([x0+g.width+gap,y+15*S,x0+g.width+gap+3*S,y+uh-15*S],fill=(232,176,60,255))
    L2.alpha_composite(u,(x0+g.width+gap+4*S+gap,y)); return L2
place(1280).save(OUT+'logos_cover.png'); place(1250).save(OUT+'logos_fecho.png')
