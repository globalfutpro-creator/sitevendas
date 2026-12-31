# Gera PNGs de texto (1080x1920, fundo transparente) com tipografia Inter Display
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, json
W,H=1080,1920
F='/usr/share/fonts/opentype/inter/'
def font(name,size): return ImageFont.truetype(F+name,size)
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
    a=img.split()[3].filter(ImageFilter.GaussianBlur(blur))
    sh=Image.new('RGBA',img.size,(10,0,25,0)); sh.putalpha(a.point(lambda v:min(255,int(v*alpha/255))))
    out=Image.new('RGBA',img.size,(0,0,0,0)); out.alpha_composite(sh); out.alpha_composite(img); return out
def make(name, lines):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(img)
    for L in lines:
        if 'band' in L:
            y0,y1=L['band']
            for y in range(y0,y1):
                t=min(y-y0,y1-y)/max(1,(y1-y0)*0.25)
                d.line([(0,y),(W,y)],fill=(14,4,30,int(225*min(1,t))))
            continue
        fnt=font(L.get('font','InterDisplay-Black.otf'),L['size'])
        xy=(L.get('x',W//2),L['y'])
        if L.get('gold'): grad_text(img,xy,L['t'],fnt,GOLD)
        else: d.text(xy,L['t'],font=fnt,fill=tuple(L.get('c',(255,255,255)))+(255,),anchor='mm')
    shadow_layer(img).save('txt/'+name+'.png')
spec=json.load(open(sys.argv[1]))
for k,v in spec.items(): make(k,v)
