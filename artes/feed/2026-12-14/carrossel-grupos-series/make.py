from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, os, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H = 2160, 2700
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
IBK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
F = lambda p, s: ImageFont.truetype(p, s)

def load(p): return Image.open(B + p).convert('RGBA')
def fit(im, w=None, h=None):
    im = im.crop(im.getbbox())
    if w and h:
        r = min(w / im.width, h / im.height)
    elif w: r = w / im.width
    else: r = h / im.height
    return im.resize((max(1, round(im.width * r)), max(1, round(im.height * r))), Image.LANCZOS)

GLOBAL = fit(load('a/global.png'), h=150)
ULI = fit(load('a/ulisses.png'), h=170)
FC = fit(load('a/fc27.png'), w=300)
TROPHY = load('a/a6e2c5a6-eeac-44a7-aa23-fe8eaeea05f0-trophy_image.webp')

E = {
 'death': 'e60e8ea58a6a5a497d60455cd69807cb', 'mvl': '7395bab33f2a79eace07f7f3812a2dae-ol',
 'maquina': '79e4b588ac9d10304a99d175bd1f1b92', 'vasco': 'a75ada6ae69aa47fcd195a13e30ac46c',
 'eleven': 'e8f6c494c1b82af9f763f4eada5d5ad0', 'morro': '911d3b04fdfd0a148057872563bf2475',
 'nexus': 'ad709a3986310c87666ec6188e4bd822', 'skull': '589f6dcda780597f0e4671ba778a9bf3',
 'kves': 'c5e957dcf40581f0ff0ce4832304b13f', 'varz': 'f9138a9a263a983b1b85c1cef7c2e5fa',
 'onze': '4b0b7b08280d14c2c08998db25ae6bd6', 'spart': '02702aba71b2ced80329d5e851edbbfc'}
CREST = {k: load(f'esc/{v}.png') for k, v in E.items()}
GROUPS = [
 ('A', (255, 46, 84), (120, 0, 30), [('death', 'DEATH ES'), ('mvl', 'MVL ES'), ('maquina', 'MAQUINA ESPORTS'), ('vasco', 'VASCO ESPORTS')]),
 ('B', (0, 200, 255), (0, 50, 110), [('eleven', 'ELEVEN STARS FP'), ('morro', 'MORRO ALTO FC'), ('nexus', 'NEXUS SAF'), ('skull', 'SKULLPTOR')]),
 ('C', (40, 235, 150), (0, 80, 55), [('kves', 'KV ES'), ('varz', 'KV VARZELONA'), ('onze', 'ONZE21'), ('spart', 'SPARTACUS ES')]),
]

def base(c1, c2, seed=0):
    """Carbon-dark background with a colored diagonal energy band and fine grid."""
    bg = Image.new('RGBA', (W, H), (8, 9, 16, 255))
    # radial tint
    t = Image.new('L', (W, H), 0); d = ImageDraw.Draw(t)
    d.ellipse((-600, 700, W + 600, H + 900), fill=150)
    t = t.filter(ImageFilter.GaussianBlur(380))
    bg = Image.composite(Image.new('RGBA', (W, H), c2 + (255,)), bg, t)
    # diagonal band
    band = Image.new('L', (W, H), 0); d = ImageDraw.Draw(band)
    d.polygon([(W * 0.55, 0), (W * 0.95, 0), (W * 0.35, H), (-W * 0.05, H)], fill=70)
    band = band.filter(ImageFilter.GaussianBlur(60))
    bg = Image.composite(Image.new('RGBA', (W, H), c1 + (255,)), bg, band)
    # thin sharp diagonal lines
    ln = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ln)
    for i, off in enumerate([-260, -200, 980, 1040]):
        x0 = W * 0.75 + off
        d.line((x0, 0, x0 - W * 0.6, H), fill=c1 + (90 if i % 2 else 50,), width=4)
    bg.alpha_composite(ln)
    # hex/dot grid
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(0, H, 54):
        for x in range((y // 54 % 2) * 27, W, 54):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255, 18))
    bg.alpha_composite(g)
    # vignette
    v = Image.new('L', (W, H), 0); d = ImageDraw.Draw(v)
    d.rectangle((0, 0, W, H), fill=170); d.ellipse((-300, -200, W + 300, H + 200), fill=0)
    v = v.filter(ImageFilter.GaussianBlur(220))
    bg = Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), bg, v)
    return bg

def header(bg):
    # Global | Ulisses TV centered, FC27 top-right corner
    gap = 70
    tot = GLOBAL.width + gap * 2 + ULI.width
    x = (W - tot) // 2 - 40; y = 120
    bg.alpha_composite(GLOBAL, (x, y + (ULI.height - GLOBAL.height) // 2))
    d = ImageDraw.Draw(bg)
    lx = x + GLOBAL.width + gap
    d.line((lx, y + 10, lx, y + ULI.height - 10), fill=(255, 255, 255, 110), width=4)
    bg.alpha_composite(ULI, (lx + gap, y))
    bg.alpha_composite(FC, (W - FC.width - 110, y + (ULI.height - FC.height) // 2))

def glow_text(bg, xy, s, font, fill, glow, r=26, anchor='mm', a=150):
    m = Image.new('L', bg.size, 0); ImageDraw.Draw(m).text(xy, s, font=font, fill=255, anchor=anchor)
    m = m.filter(ImageFilter.GaussianBlur(r)).point(lambda p: min(255, int(p * a / 255 * 1.6)))
    bg.paste(Image.new('RGBA', bg.size, glow + (255,)), (0, 0), m)
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)

def outline_letter(bg, s, cx, cy, size, color, width=10, alpha=120):
    f = F(ANTON, size)
    m = Image.new('L', bg.size, 0); d = ImageDraw.Draw(m)
    d.text((cx, cy), s, font=f, fill=255, anchor='mm', stroke_width=width, stroke_fill=255)
    inner = Image.new('L', bg.size, 0); ImageDraw.Draw(inner).text((cx, cy), s, font=f, fill=255, anchor='mm')
    ring = ImageChops.subtract(m, inner).point(lambda p: p * alpha // 255)
    bg.paste(Image.new('RGBA', bg.size, color + (255,)), (0, 0), ring)
    fillm = inner.point(lambda p: p * 22 // 255)
    bg.paste(Image.new('RGBA', bg.size, color + (255,)), (0, 0), fillm)

def crest_with_shadow(bg, im, x, y, glow=None):
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    a = im.split()[3]
    blk = Image.new('RGBA', im.size, (0, 0, 0, 200)); blk.putalpha(a.point(lambda p: p * 200 // 255))
    sh.alpha_composite(blk, (x + 10, y + 18)); sh = sh.filter(ImageFilter.GaussianBlur(16))
    bg.alpha_composite(sh)
    if glow:
        gl = Image.new('RGBA', bg.size, (0, 0, 0, 0))
        c = Image.new('RGBA', im.size, glow + (0,)); c.putalpha(a.point(lambda p: p * 140 // 255))
        gl.alpha_composite(c, (x, y)); gl = gl.filter(ImageFilter.GaussianBlur(30))
        bg.alpha_composite(gl)
    bg.alpha_composite(im, (x, y))

def chip(bg, cx, cy, s, font, fg, bgc, padx=40, h=86):
    d = ImageDraw.Draw(bg); tw = d.textlength(s, font=font)
    box = (cx - tw / 2 - padx, cy - h / 2, cx + tw / 2 + padx, cy + h / 2)
    d.rounded_rectangle(box, h // 2, fill=bgc)
    d.text((cx, cy + 2), s, font=font, fill=fg, anchor='mm')

def group_slide(gi):
    L, c1, c2, teams = GROUPS[gi]
    bg = base(c1, c2)
    outline_letter(bg, L, 1600, 1500, 2300, c1, width=12, alpha=95)
    header(bg)
    d = ImageDraw.Draw(bg)
    # title block left
    d.text((150, 470), 'GLOBAL SERIES · FC 27', font=F(IXB, 52), fill=c1, anchor='ls')
    glow_text(bg, (140, 700), 'GRUPO', F(ANTON, 230), (255, 255, 255), c1, anchor='ls', r=30, a=90)
    gw = d.textlength('GRUPO ', font=F(ANTON, 230))
    glow_text(bg, (140 + gw, 700), L, F(ANTON, 230), c1, c1, anchor='ls', r=36, a=160)
    d = ImageDraw.Draw(bg)
    d.rectangle((150, 740, 150 + 260, 752), fill=c1)
    # 4 team rows
    top, rh, gap = 860, 380, 34
    for i, (k, name) in enumerate(teams):
        y = top + i * (rh + gap)
        x0, x1 = 120, W - 120
        panel = Image.new('RGBA', bg.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
        # slanted panel
        sk = 60
        pd.polygon([(x0 + sk, y), (x1, y), (x1 - sk, y + rh), (x0, y + rh)], fill=(12, 14, 24, 205))
        bg.alpha_composite(panel)
        d = ImageDraw.Draw(bg)
        d.polygon([(x0 + sk, y), (x0 + sk + 26, y), (x0 + 26, y + rh), (x0, y + rh)], fill=c1)
        d.line((x0 + sk, y, x1, y), fill=c1 + (120,), width=3)
        d.line((x0, y + rh, x1 - sk, y + rh), fill=(255, 255, 255, 40), width=2)
        # seed number
        d.text((x0 + 150, y + rh // 2), f'{L}{i+1}', font=F(ANTON, 110), fill=c1 + (255,), anchor='mm')
        cr = fit(CREST[k], w=300, h=300)
        crest_with_shadow(bg, cr, 380 + (300 - cr.width) // 2, y + (rh - cr.height) // 2, glow=c1)
        d = ImageDraw.Draw(bg)
        fs = 120 if len(name) <= 12 else 100
        d.text((760, y + rh // 2 - 8), name, font=F(ANTON, fs), fill=(255, 255, 255), anchor='lm')
    # footer
    d.text((W // 2, 2600), 'globalproesports.com', font=F(ISB, 44), fill=(255, 255, 255, 170), anchor='mm')
    return bg

def capa(progress=1.0, sweep=None):
    c1, c2 = (150, 90, 255), (40, 10, 90)
    bg = base(c1, c2)
    header(bg)
    d = ImageDraw.Draw(bg)
    # trophy center-right
    tr = fit(TROPHY, h=1050)
    tg = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    tga = Image.new('RGBA', tr.size, (170, 110, 255, 0)); tga.putalpha(tr.split()[3].point(lambda p: p * 160 // 255))
    tg.alpha_composite(tga, (W - tr.width - 170, 430)); tg = tg.filter(ImageFilter.GaussianBlur(60))
    bg.alpha_composite(tg)
    bg.alpha_composite(tr, (W - tr.width - 170, 430))
    d = ImageDraw.Draw(bg)
    d.text((150, 520), 'GLOBAL SERIES · FC 27', font=F(IXB, 56), fill=(200, 170, 255), anchor='ls')
    glow_text(bg, (140, 840), 'OS', F(ANTON, 300), (255, 255, 255), c1, anchor='ls', r=30, a=80)
    glow_text(bg, (140, 1160), 'GRUPOS', F(ANTON, 300), (255, 255, 255), c1, anchor='ls', r=30, a=80)
    d = ImageDraw.Draw(bg)
    d.text((150, 1290), 'DA GLOBAL SERIES', font=F(ANTON, 120), fill=(230, 215, 255), anchor='ls')
    d.rectangle((150, 1340, 150 + 300, 1352), fill=c1)
    # three group columns with crests
    cw, gapc = 600, 60
    x0 = (W - (cw * 3 + gapc * 2)) // 2
    ytop = 1560
    n = 0
    for gi, (L, gc1, gc2, teams) in enumerate(GROUPS):
        x = x0 + gi * (cw + gapc)
        col = Image.new('RGBA', bg.size, (0, 0, 0, 0)); cd = ImageDraw.Draw(col)
        cd.rounded_rectangle((x, ytop, x + cw, ytop + 960), 30, fill=(10, 12, 22, 215), outline=gc1 + (200,), width=4)
        bg.alpha_composite(col)
        d = ImageDraw.Draw(bg)
        d.rounded_rectangle((x, ytop, x + cw, ytop + 120), 30, fill=gc1)
        d.rectangle((x, ytop + 60, x + cw, ytop + 120), fill=gc1)
        d.text((x + cw // 2, ytop + 62), f'GRUPO {L}', font=F(ANTON, 84), fill=(8, 9, 16), anchor='mm')
        for i, (k, name) in enumerate(teams):
            cx = x + (150 if i % 2 == 0 else cw - 150)
            cy = ytop + 330 + (i // 2) * 380
            appear = max(0.0, min(1.0, progress * 12 - n * 0.85))
            n += 1
            if appear <= 0: continue
            s = int(230 * (0.6 + 0.4 * appear))
            cr = fit(CREST[k], w=s, h=s)
            if appear < 1:
                a = cr.split()[3].point(lambda p: int(p * appear)); cr.putalpha(a)
            crest_with_shadow(bg, cr, cx - cr.width // 2, cy - cr.height // 2 - 20)
            d = ImageDraw.Draw(bg)
            nm = name
            d.text((cx, cy + 150), nm, font=F(IXB, 30 if len(nm) > 12 else 34), fill=(255, 255, 255, int(230 * appear)), anchor='mm')
    if sweep is not None:
        sw = Image.new('L', bg.size, 0); sd = ImageDraw.Draw(sw)
        xs = sweep
        sd.polygon([(xs, ytop), (xs + 160, ytop), (xs - 140, ytop + 960), (xs - 300, ytop + 960)], fill=70)
        sw = sw.filter(ImageFilter.GaussianBlur(40))
        cm = Image.new('L', bg.size, 0); ImageDraw.Draw(cm).rectangle((x0, ytop, x0 + cw * 3 + gapc * 2, ytop + 960), fill=255)
        sw = ImageChops.multiply(sw, cm)
        bg.paste(Image.new('RGBA', bg.size, (255, 255, 255, 255)), (0, 0), sw)
    return bg

def fecho():
    c1, c2 = (255, 70, 110), (60, 0, 40)
    bg = base((90, 120, 255), (10, 20, 70))
    header(bg)
    d = ImageDraw.Draw(bg)
    d.text((W // 2, 520), 'GLOBAL SERIES · FC 27', font=F(IXB, 56), fill=(170, 190, 255), anchor='ms')
    glow_text(bg, (W // 2, 820), 'HOJE TEM', F(ANTON, 260), (255, 255, 255), (90, 120, 255), anchor='ms', r=30, a=90)
    d = ImageDraw.Draw(bg)
    chip(bg, W // 2, 940, 'AO VIVO NA ULISSES TV', F(IXB, 58), (255, 255, 255), (230, 30, 60))
    games = [('23H10', 'GRUPO A', ('death', 'DEATH ES'), ('vasco', 'VASCO ESPORTS'), GROUPS[0][1]),
             ('23H40', 'GRUPO B', ('nexus', 'NEXUS SAF'), ('eleven', 'ELEVEN STARS FP'), GROUPS[1][1])]
    for i, (hr, grp, a, b, gc) in enumerate(games):
        y = 1110 + i * 700
        x0, x1 = 120, W - 120
        p = Image.new('RGBA', bg.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(p)
        pd.rounded_rectangle((x0, y, x1, y + 620), 36, fill=(10, 12, 22, 215), outline=gc + (220,), width=4)
        bg.alpha_composite(p)
        d = ImageDraw.Draw(bg)
        chip(bg, W // 2, y, f'{hr}  ·  {grp}', F(ANTON, 64), (8, 9, 16), gc, padx=50, h=100)
        for side, (k, nm) in enumerate((a, b)):
            cx = 560 if side == 0 else W - 560
            cr = fit(CREST[k], w=330, h=330)
            crest_with_shadow(bg, cr, cx - cr.width // 2, y + 80 + (330 - cr.height) // 2, glow=gc)
            d = ImageDraw.Draw(bg)
            fs = 72 if len(nm) <= 12 else 60
            d.text((cx, y + 520), nm, font=F(ANTON, fs), fill=(255, 255, 255), anchor='mm')
        glow_text(bg, (W // 2, y + 280), 'X', F(ANTON, 200), gc, gc, r=26, a=150)
    d = ImageDraw.Draw(bg)
    d.text((W // 2, 2560), 'globalproesports.com', font=F(ISB, 44), fill=(255, 255, 255, 190), anchor='mm')
    return bg

if __name__ == '__main__':
    out = B + 'out/'; os.makedirs(out, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    names = ['02-grupo-a', '03-grupo-b', '04-grupo-c']
    if what in ('all', 'static'):
        c = capa().convert('RGB'); c.save(out + '01-capa-grupos-series-2160x2700.jpg', quality=93)
        c.resize((1080, 1350), Image.LANCZOS).save(out + '01-capa-grupos-series-1080x1350.jpg', quality=93)
        for gi in range(3):
            im = group_slide(gi).convert('RGB')
            im.save(out + names[gi] + '-2160x2700.jpg', quality=93)
            im.resize((1080, 1350), Image.LANCZOS).save(out + names[gi] + '-1080x1350.jpg', quality=93)
        im = fecho().convert('RGB')
        im.save(out + '05-hoje-ao-vivo-2160x2700.jpg', quality=93)
        im.resize((1080, 1350), Image.LANCZOS).save(out + '05-hoje-ao-vivo-1080x1350.jpg', quality=93)
    if what in ('all', 'anim'):
        fr = B + 'frames/'; os.makedirs(fr, exist_ok=True)
        fps, secs = 30, 7
        N = fps * secs
        for i in range(N):
            t = i / N
            prog = min(1.0, t / 0.55)
            sweep = None
            if t > 0.6:
                sweep = int(-300 + (t - 0.6) / 0.4 * (W + 900))
            im = capa(prog, sweep).convert('RGB').resize((1080, 1350), Image.LANCZOS)
            im.save(fr + f'{i:04d}.jpg', quality=92)
