from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H = 2160, 2700
bg = Image.open('fundo-novo-2160x2700.png').convert('RGBA')

# escudo com halo (mesmo da capa atual)
hal = Image.open('03-escudo-halo-4k.png')
side = 1686; cx, cy = 1080, 1380
crop = hal.crop((cx - side // 2, cy - side // 2, cx + side // 2, cy + side // 2))
yy, xx = np.mgrid[0:side, 0:side]
r = np.sqrt((xx - side / 2) ** 2 + (yy - side / 2) ** 2) / (side / 2)
fade = np.clip((1 - r) / 0.12, 0, 1)
a = np.asarray(crop).copy(); a[..., 3] = (a[..., 3] * fade).astype(np.uint8)
crop = Image.fromarray(a)
sc = 0.693; s2 = int(side * sc)
crop = crop.resize((s2, s2), Image.LANCZOS)
bg.alpha_composite(crop, (810 - s2 // 2, 1040 - s2 // 2))

# troféu Division Pro
tr = Image.open('trofeu-division-pro-glow.png').convert('RGBA')
tr = tr.crop(tr.getbbox())
th = 930; tw = int(tr.width * th / tr.height)
tr = tr.resize((tw, th), Image.LANCZOS)
# sombra/escurecimento leve atrás para destacar do fundo vivo
sh = Image.new('RGBA', (tw + 200, th + 200), (0, 0, 0, 0))
sh.paste((0, 0, 0, 150), (100, 100), tr.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(40))
tx, ty = 1560 - tw // 2, 590
bg.alpha_composite(sh, (tx - 100, ty - 80))
bg.alpha_composite(tr, (tx, ty))

# topo Global | Ulisses TV
top = Image.open('05-topo-global-ulisses-4k.png').convert('RGBA'); top = top.crop(top.getbbox())
tw2 = 680; top = top.resize((tw2, int(top.height * tw2 / top.width)), Image.LANCZOS)
bg.alpha_composite(top, (1080 - tw2 // 2, 120))
# FC27 oficial no canto
fc = Image.open('selo-fc27.png').convert('RGBA'); fc = fc.crop(fc.getbbox())
fw = 300; fc = fc.resize((fw, int(fc.height * fw / fc.width)), Image.LANCZOS)
bg.alpha_composite(fc, (2160 - 120 - fw, 172))

d = ImageDraw.Draw(bg)
anton = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def center_text(txt, font, y, fill, glow=None):
    bb = d.textbbox((0, 0), txt, font=font); w = bb[2] - bb[0]
    x = (W - w) // 2 - bb[0]
    if glow:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.text((x, y), txt, font=font, fill=glow)
        bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    d.text((x, y), txt, font=font, fill=fill)
    return x, bb

# CAMPEÃO dourado em degradê
f = ImageFont.truetype(anton, 390)
txt = 'CAMPEÃO'
bb = d.textbbox((0, 0), txt, font=f); w = bb[2] - bb[0]
x = (W - w) // 2 - bb[0]; y = 2195 - bb[3]
mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).text((x, y), txt, font=f, fill=255)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 220), (0, 0), mask)
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); glow.paste((255, 170, 40, 120), (0, 0), mask)
bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(45)))
y0, y1 = y + bb[1], y + bb[3]
grad = np.zeros((H, W, 4), np.uint8)
for yy_ in range(y0, y1 + 1):
    t = (yy_ - y0) / max(1, y1 - y0)
    c1 = np.array([255, 236, 150]); c2 = np.array([243, 170, 28])
    grad[yy_, :, :3] = (c1 * (1 - t) + c2 * t).astype(np.uint8)
grad[..., 3] = np.asarray(mask)
bg.alpha_composite(Image.fromarray(grad))

f2 = ImageFont.truetype(anton, 150)
center_text('MÁQUINA ESPORTS', f2, 2260, (255, 255, 255, 255), glow=(0, 0, 0, 200))
d.rounded_rectangle([1080 - 190, 2462, 1080 + 190, 2468], radius=3, fill=(244, 197, 66, 255))
fi = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 68)
center_text('DIVISION PRO · FC 27 CLUBS', fi, 2490, (244, 197, 66, 255), glow=(0, 0, 0, 220))
fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 46)
center_text('GRANDE FINAL · 10/12/2026', fs, 2585, (225, 225, 230, 255), glow=(0, 0, 0, 220))

out = bg.convert('RGB')
out.save('01-capa-maquina-campea-2160x2700.jpg', quality=93)
out.resize((1080, 1350), Image.LANCZOS).save('01-capa-maquina-campea-1080x1350.jpg', quality=92)
print('ok')
