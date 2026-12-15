# Reels GRUPOS DA GLOBAL SERIES v4 · Vini · 4K 2160x3840 24 fps
# 0-7 s abertura Gemini aprovada -> escurece -> BUM -> grupos A/B/C -> grupo da morte -> Ulisses TV -> fecho
# uso: render_v4.py out.mp4 | render_v4.py --q pasta t1,t2 | render_v4.py --part a b out
import math, random, subprocess, sys, os
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
KIT = R + '/kit/2026-12-14/para-o-vini/reels-grupos/escudos/'
K = 2; W, H, FPS = 1080, 1920, 24
PW, PH = W * K, H * K
OPEN = 7.0
S_G = [(7.0, 11.0), (11.0, 15.0), (15.0, 19.0)]
S_M = (19.0, 22.5); S_U = (22.5, 26.0); S_F = (26.0, 28.5)
T = S_F[1]; CUTS = [11.0, 15.0, 19.0, 22.5, 26.0]
FD = '/usr/share/fonts/opentype/inter/Inter-'
F = lru_cache(None)(lambda n, s: ImageFont.truetype(f'{FD}{n}.otf', int(s * K)))
GOLD = (255, 214, 90); WHITE = (255, 255, 255)
GR = [('A', (255, 196, 60), [('A-death-es', 'Death es'), ('A-mvl-es', 'MVL ES'), ('A-maquina-esports', 'Maquina eSports'), ('A-vasco-esports', 'Vasco Esports')]),
      ('B', (40, 220, 255), [('B-eleven-stars-fp', 'Eleven Stars FP'), ('B-morro-alto-fc', 'MORRO ALTO FC'), ('B-nexus-saf', 'NEXUS SAF'), ('B-skullptor', 'Skullptor')]),
      ('C', (255, 70, 190), [('C-kv-es', 'KV ES'), ('C-kv-varzelona', 'KV VARZELONA'), ('C-onze21', 'Onze21'), ('C-spartacus-es', 'SPARTACUS ES')])]

if os.environ.get('SEM_ELEVEN'): GR[1][2].pop(0)  # variante sem Eleven Stars FP (Grupo B com 3)

def cl(x): return max(0., min(1., x))
def ease(x): return 1 - (1 - cl(x)) ** 3
def back(x):
    x = cl(x); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def new(w, h): return Image.new('RGBA', (int(w * K), int(h * K)), (0, 0, 0, 0))
def blur(im, r):  # blur rapido em meia resolucao
    s = im.resize((max(1, im.width // 4), max(1, im.height // 4)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(r * K / 4))
    return s.resize(im.size, Image.BICUBIC)
def put(img, im, cx, cy, sc=1., a=1.):  # cx,cy em 1080
    if sc <= .01 or a <= .004: return
    if abs(sc - 1) > .001: im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.BICUBIC)
    if a < .996:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * a)))
    x, y = round(cx * K - im.width / 2), round(cy * K - im.height / 2)
    sx, sy = max(0, -x), max(0, -y)
    ex, ey = min(im.width, PW - x), min(im.height, PH - y)
    if ex <= sx or ey <= sy: return
    img.alpha_composite(im, (x + sx, y + sy), (sx, sy, ex, ey))

@lru_cache(None)
def txt(s, fn, size, fill, glow=None, gr=18):
    f = F(fn, size); w = f.getlength(s) / K; pad = 90
    im = new(w + 2 * pad, size * 1.3 + 2 * pad); c = (im.width / 2, im.height / 2)
    if glow:
        g = Image.new('RGBA', im.size, glow + (0,)); ImageDraw.Draw(g).text(c, s, font=f, fill=glow + (255,), anchor='mm'); im.alpha_composite(blur(g, gr))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((c[0], c[1] + 6 * K), s, font=f, fill=(0, 0, 0, 180), anchor='mm'); im.alpha_composite(blur(sh, 8))
    ImageDraw.Draw(im).text(c, s, font=f, fill=fill + (255,), anchor='mm'); return im

def esc(k, s):
    im = Image.open(KIT + k + '.png').convert('RGBA'); im = im.crop(im.getbbox()); r = s * K / max(im.size)
    return im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
@lru_cache(None)
def card(k, n, col):
    c = new(480, 470); d = ImageDraw.Draw(c)
    d.rounded_rectangle([6 * K, 6 * K, 474 * K, 464 * K], 36 * K, fill=(16, 10, 32, 225), outline=col + (255,), width=5 * K)
    g = Image.new('RGBA', c.size, col + (0,)); ImageDraw.Draw(g).ellipse([90 * K, 40 * K, 390 * K, 340 * K], fill=col + (100,)); c.alpha_composite(blur(g, 45))
    l = esc(k, 308); c.alpha_composite(l, ((c.width - l.width) // 2, int(38 * K + (308 * K - l.height) / 2)))
    d.text((240 * K, 408 * K), n, font=F('ExtraBold', 44 if len(n) <= 12 else 42), fill=WHITE, anchor='mm'); return c
@lru_cache(None)
def mcard(g, col):
    c = new(320, 540); d = ImageDraw.Draw(c)
    d.rounded_rectangle([6 * K, 6 * K, 314 * K, 534 * K], 36 * K, fill=(18, 10, 26, 230), outline=col + (255,), width=6 * K)
    gl = Image.new('RGBA', c.size, col + (0,)); ImageDraw.Draw(gl).ellipse([40 * K, 200 * K, 280 * K, 480 * K], fill=col + (120,)); c.alpha_composite(blur(gl, 45))
    d.text((160 * K, 72 * K), 'GRUPO', font=F('ExtraBold', 46), fill=WHITE, anchor='mm')
    d.text((160 * K, 160 * K), g, font=F('Black', 120), fill=col, anchor='mm'); return c
@lru_cache(None)
def big(g, col):
    c = new(900, 900); ImageDraw.Draw(c).text((450 * K, 450 * K), g, font=F('Black', 860), fill=col + (30,), anchor='mm'); return c
@lru_cache(None)
def pill(s, fs, w, h, fill, fg, emoji=False):
    c = new(w, h); d = ImageDraw.Draw(c); d.rounded_rectangle([4, 4, c.width - 4, c.height - 4], h * K // 2, fill=fill)
    d.text(((w / 2 - (48 if emoji else 0)) * K, h * K / 2), s, font=F('Black', fs), fill=fg, anchor='mm')
    if emoji:
        e = Image.new('RGBA', (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), '👇', font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), embedded_color=True)
        e = e.crop(e.getbbox()); r = 88 * K / e.height; e = e.resize((int(e.width * r), int(e.height * r)), Image.LANCZOS); c.alpha_composite(e, (int((w - 130) * K), int((h / 2 - 44) * K)))
    return c

TOPO = Image.open(R + '/kit/2026-12-10/para-o-vini/campeao/camadas-chaves/05-topo-global-ulisses-4k.png').convert('RGBA'); TOPO = TOPO.resize((PW, PH))
FC = Image.open(R + '/artes/reels/2026-12-11/partes-maquina-titulo/selo-fc27.png').convert('RGBA')
@lru_cache(None)
def uli():
    u = Image.open(R + '/assets/ulisses-recorte.png').convert('RGBA'); u = u.crop(u.getbbox()); r = 1010 * K / u.height
    return u.resize((int(u.width * r), int(u.height * r)), Image.LANCZOS)

_ns = np.random.default_rng(5).normal(0, 2.2, (PH, PW, 1)).astype('float32')
@lru_cache(None)
def base(col):
    y = np.linspace(0, 1, PH)[:, None, None]; x = np.linspace(-1, 1, PW)[None, :, None]
    a = np.array([c * .36 for c in col]) * (1 - y) + np.array([10, 6, 22]) * y
    v = np.clip(1.15 - .42 * np.sqrt((x * .9) ** 2 + ((y - .45) * 1.7) ** 2), .25, 1)
    return Image.fromarray(np.clip(a * v + _ns, 0, 255).astype('uint8')).convert('RGBA')
def bg(t, col):
    img = base(col).copy(); ov = Image.new('RGBA', (PW // 2, PH // 2), col + (0,)); d = ImageDraw.Draw(ov)
    for i in range(6):
        x = ((i * 413 + t * 260) % (W + 1400)) - 300
        d.polygon([(x, 0), (x + 90, 0), (x - 810, H), (x - 900, H)], fill=col + (26,))
    img.alpha_composite(ov.resize((PW, PH), Image.BILINEAR)); return img

rnd = random.Random(27)
CONF = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(500, 2300), rnd.uniform(7, 17), rnd.uniform(0, 6), rnd.uniform(3, 11), rnd.choice([(255, 206, 84), (255, 236, 170), (214, 150, 40), (150, 90, 255)])) for _ in range(210)]
def boom(img, lt):  # explosao dourada saindo do preto: onda de choque + confete
    if lt < .9:
        ov = Image.new('RGBA', (W, H), (255, 200, 90, 0)); d = ImageDraw.Draw(ov); r = 1500 * ease(lt / .8); a = int(230 * (1 - lt / .9))
        d.ellipse([540 - r, 900 - r, 540 + r, 900 + r], outline=(255, 220, 130, a), width=int(8 + 60 * (1 - lt / .9)))
        img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(7)).resize((PW, PH), Image.BILINEAR))
    if lt < 2.6:
        d = ImageDraw.Draw(img, 'RGBA'); p = (1 - math.exp(-2.6 * lt)) / 1.6; al = int(255 * cl((2.6 - lt) / .9))
        for an, v, s, ph, w, c in CONF:
            x = (540 + math.cos(an) * v * p) * K; y = (900 + math.sin(an) * v * p + 330 * lt * lt) * K
            if not (-40 < x < PW + 40 and -40 < y < PH + 40): continue
            q = ph + w * lt; a1 = s * K; b1 = s * K * .55 * abs(math.cos(q * 1.3)) + 2; cs, sn = math.cos(q), math.sin(q)
            d.polygon([(x + cs * i * a1 - sn * j * b1, y + sn * i * a1 + cs * j * b1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=c + (al,))

def frame(t):
    if t < S_G[-1][1]:
        gi = [k for k, (a, b) in enumerate(S_G) if a <= t < b][0]; g, col, tm = GR[gi]; lt = t - S_G[gi][0]; img = bg(t, col)
        put(img, big(g, col), 540 - (lt - 2) * 30, 1000)
        if gi == 0: boom(img, lt)
        a = ease(lt / .22); sl = (1 - ease(lt / .3))
        put(img, txt('GRUPO', 'Black', 96, WHITE), 540 - 500 * sl, 290, 1, a)
        put(img, txt(g, 'Black', 220, col, col, 30), 540, 435, 1 + 1.3 * sl, a)
        for j, (k, n) in enumerate(tm):
            p = (lt - .3 - j * .2) / .36
            if p > 0: put(img, card(k, n, col), 540 if len(tm) == 3 and j == 2 else (285, 795)[j % 2], (790, 1285)[j // 2] + (1 - ease(p)) * 160, (.55 + .45 * back(p)) * (1 + .012 * math.sin(lt * 3 + j)), ease(p))
        put(img, txt('OS GRUPOS DA GLOBAL SERIES', 'ExtraBold', 46, WHITE), 540, 1590, 1, ease((lt - 1.1) / .35))
    elif t < S_M[1]:
        col = (230, 30, 50); lt = t - S_M[0]; img = bg(t, col); a = ease(lt / .25); sl = 1 - ease(lt / .3)
        put(img, txt('NA SUA OPINIÃO,', 'ExtraBold', 76, WHITE), 540 - 500 * sl, 320, 1, a)
        put(img, txt('QUAL É O', 'Black', 130, WHITE, col, 22), 540 + 500 * sl, 450, 1, a)
        put(img, txt('GRUPO DA MORTE?', 'Black', 100, (255, 74, 84), (255, 0, 30), 30), 540, 605, (1 + .03 * math.sin(lt * 7)) * (1 + .4 * sl), a)
        for j, (g, gc, _) in enumerate(GR):
            p = (lt - .4 - j * .16) / .33
            if p <= 0: continue
            y = 1020 + (1 - ease(p)) * 200; x = 540 + (j - 1) * 340; s = .6 + .4 * back(p)
            put(img, mcard(g, gc), x, y, s, ease(p))
            put(img, txt('?', 'Black', 260, WHITE, gc, 24), x, y + 95 * s, s * (1 + .07 * math.sin(lt * 8 + j * 1.3)), ease(p))
        b = ease((lt - 1.0) / .33)
        put(img, pill('Comenta aqui', 66, 660, 150, (255, 255, 255, 255), (20, 10, 30), True), 540, 1470 + 8 * math.sin(lt * 6), .7 + .3 * back(b), b)
    elif t < S_U[1]:
        col = (40, 110, 255); lt = t - S_U[0]; img = bg(t, col); a = ease(lt / .25); sl = 1 - ease(lt / .32)
        h = Image.new('RGBA', (W // 2, H // 2), (90, 150, 255, 0)); ImageDraw.Draw(h).ellipse([60, 420, 480, 860], fill=(90, 150, 255, 120)); img.alpha_composite(h.filter(ImageFilter.GaussianBlur(60)).resize((PW, PH), Image.BICUBIC))
        u = ease((lt - .15) / .45); put(img, uli(), 540, 1920 - 505 + 8 + (1 - u) * 260, 1 + .035 * cl(lt / 3.5), u)
        put(img, txt('ACOMPANHE OS JOGOS', 'ExtraBold', 76, WHITE), 540 - 500 * sl, 310, 1, a)
        put(img, txt('AO VIVO', 'Black', 190, GOLD, (255, 150, 30), 28), 540, 465, 1 + .8 * sl, a)
        put(img, txt('NA ULISSES TV', 'Black', 112, WHITE, col, 22), 540 + 500 * sl, 635, 1, a)
        b = ease((lt - .65) / .33); put(img, pill('@ulissescostatv', 78, 780, 156, GOLD + (255,), (14, 10, 34)), 540, 1530, (.7 + .3 * back(b)) * (1 + .015 * math.sin(lt * 6)), b)
    else:
        col = (170, 90, 255); lt = t - S_F[0]; img = bg(t, col); a = ease(lt / .22); b = ease((lt - .25) / .35)
        put(img, TR, 540, 720, (.75 + .25 * back(lt / .45)) * (1 + .012 * lt), a)
        put(img, txt('VEM PRA GLOBAL', 'Black', 104, GOLD, (255, 150, 30), 30), 540, 1180, 1 + .5 * (1 - ease(lt / .35)), a)
        put(img, txt('Realização Global Pro Esports', 'Bold', 50, WHITE), 540, 1325, 1, b); put(img, txt('Apoio Ulisses TV', 'Bold', 50, WHITE), 540, 1400, 1, b)
        put(img, FC, 540, 1530, 1.1, b)
    img.alpha_composite(TOPO)
    dt = t - OPEN; amp = 0
    if 0 <= dt < .5:
        k = (1 - dt / .5) ** 2.2; img.alpha_composite(Image.new('RGBA', img.size, (255, 238, 200, int(250 * k)))); amp = 26 * (1 - dt / .5) ** 2
    for c in CUTS:
        dt = t - c
        if 0 <= dt < .25:
            img.alpha_composite(Image.new('RGBA', img.size, (255, 255, 255, int(215 * (1 - dt / .25) ** 1.6))))
            s = Image.new('RGBA', (W // 2, H // 2), (255, 255, 255, 0)); x = -200 + dt / .25 * (W / 2 + 500)
            ImageDraw.Draw(s).polygon([(x, 0), (x + 80, 0), (x - 220, H / 2), (x - 300, H / 2)], fill=(255, 255, 255, 140)); img.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)).resize((PW, PH), Image.BILINEAR)); amp = 9 * (1 - dt / .25)
    if amp > .5:  # tremor de camera
        z = 1 + amp / 400; n = img.resize((int(PW * z), int(PH * z)), Image.BILINEAR); m = (n.width - PW) // 2
        ox = int(m + m * .9 * math.sin(t * 91)); oy = int((n.height - PH) / 2 + m * .9 * math.cos(t * 77)); img = n.crop((ox, oy, ox + PW, oy + PH))
    return img.convert('RGB')

TR = Image.open(R + '/kit/2026-12-14/para-o-vini/reels-grupos/trofeu-global-series.webp').convert('RGBA'); TR = TR.crop(TR.getbbox()); TR = TR.resize((int(TR.width * 720 * K / TR.height), 720 * K), Image.LANCZOS)
if __name__ == '__main__':
    if sys.argv[1] == '--q':
        for s in sys.argv[3].split(','): frame(float(s)).resize((W, H), Image.LANCZOS).save(f'{sys.argv[2]}/q_{float(s):05.2f}.jpg', quality=90)
        sys.exit()
    a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]  # --part quadro_ini quadro_fim out
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '8', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
