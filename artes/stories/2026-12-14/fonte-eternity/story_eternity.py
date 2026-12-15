# Stories Eternity Cup #2 · Últimas vagas (Lia, 14/12) · 2160x3840 (coordenadas em 1080x1920 x S)
import sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1].rstrip('/') + '/'
A, FD = D + 'a/', D + 'f/'
S = 2; W, H = 1080 * S, 1920 * S
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', int(s * S))
BLK = 'BarlowCondensed-BlackItalic'; XB = 'BarlowCondensed-ExtraBoldItalic'; CB = 'BarlowCondensed-Bold'
BB = 'Barlow-Bold'; BX = 'Barlow-ExtraBold'; BS = 'Barlow-SemiBold'
GOLD = (246, 200, 92, 255); TEAL = (40, 230, 214, 255); WHITE = (255, 255, 255, 255); SOFT = (186, 222, 226, 255)

def load(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def fit(im, w, h):
    k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)

# ---------- fundo: abismo verde-petróleo com o símbolo do infinito em luz ----------
y, x = np.mgrid[0:H, 0:W].astype(np.float32); nx, ny = x / W, y / H
c_top = np.array([3, 14, 20]); c_mid = np.array([4, 40, 48]); c_bot = np.array([2, 8, 14])
g = np.exp(-((ny - 0.36) ** 2) / 0.05)[..., None]
base = c_top * (1 - g) + c_mid * g
base = base * (1 - np.clip((ny - 0.6) / 0.4, 0, 1)[..., None] * 0.5) + c_bot * np.clip((ny - 0.6) / 0.4, 0, 1)[..., None] * 0.5
# lemniscata (infinito) atrás do troféu
cx, cy, a = 0.5 * W, 0.355 * H, 0.46 * W
t = np.linspace(0, 2 * np.pi, 5000)
lx = cx + a * np.cos(t) / (1 + np.sin(t) ** 2); ly = cy + a * 0.62 * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2)
mask = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(mask)
dm.line(list(zip(lx, ly)), fill=255, width=6 * S, joint='curve')
m = np.array(mask, np.float32) / 255
soft = np.array(mask.filter(ImageFilter.GaussianBlur(22 * S)), np.float32) / 255
wide = np.array(mask.filter(ImageFilter.GaussianBlur(70 * S)), np.float32) / 255
# brilho que corre: mais forte nas pontas laterais, dourado no cruzamento
side = np.clip(np.abs(nx - 0.5) * 2.2, 0, 1)
col_line = np.array([90, 255, 236])[None, None, :] * side[..., None] + np.array([255, 205, 110])[None, None, :] * (1 - side[..., None])
base += col_line * (m * 0.85 + soft * 1.1 + wide * 0.9)[..., None] * 0.55
# halo atrás do troféu
base += np.array([255, 190, 90]) * (np.exp(-(((nx - 0.5) / 0.20) ** 2 + ((ny - 0.37) / 0.11) ** 2)) * 0.32)[..., None]
# linhas finas de placar (diagonais leves)
grid = (np.mod(x * 0.94 + y * 0.34, 46 * S) < 1.1 * S)
base += grid[..., None] * 4.5
# partículas finas (pó de luz) controladas
rng = np.random.default_rng(29)
for _ in range(160):
    px, py = rng.uniform(0, W), rng.uniform(0.05 * H, 0.62 * H); r = rng.uniform(0.6, 2.0) * S
    d = ((x - px) ** 2 + (y - py) ** 2) / (r * r)
    if True:
        x0, x1, y0, y1 = int(max(px - 12 * r, 0)), int(min(px + 12 * r, W)), int(max(py - 12 * r, 0)), int(min(py + 12 * r, H))
        base[y0:y1, x0:x1] += np.array([140, 255, 240]) * (np.exp(-d[y0:y1, x0:x1]) * rng.uniform(0.15, 0.45))[..., None]
base += rng.normal(0, 2.0, (H, W, 1))
vig = 1 - 0.5 * (((nx - 0.5) ** 2) * 1.5 + ((ny - 0.45) ** 2) * 1.2)
base *= np.clip(vig, 0.4, 1)[..., None]
bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
dr = ImageDraw.Draw(bg)

def glow_mask(draw_fn, color, r):
    mk = Image.new('L', bg.size, 0); draw_fn(ImageDraw.Draw(mk)); mk = mk.filter(ImageFilter.GaussianBlur(r))
    gl = Image.new('RGBA', bg.size, color); gl.putalpha(mk.point(lambda p: p * color[3] // 255)); bg.alpha_composite(gl)
def text(xy, s, font, fill, anchor='mm', shadow=160, gr=14):
    if shadow: glow_mask(lambda d: d.text(xy, s, font=font, fill=255, anchor=anchor), (0, 0, 0, shadow), gr * S)
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)
def spaced(xy, s, font, fill, sp, anchor='m'):
    d = ImageDraw.Draw(bg); w = sum(d.textlength(c, font=font) for c in s) + sp * S * (len(s) - 1)
    xx = xy[0] - w / 2 if anchor == 'm' else xy[0]
    for c in s:
        d.text((xx, xy[1]), c, font=font, fill=fill, anchor='lm'); xx += d.textlength(c, font=font) + sp * S
def grad_text(xy, s, font, top, bot, anchor='mm', gl=None):
    mk = Image.new('L', bg.size, 0); ImageDraw.Draw(mk).text(xy, s, font=font, fill=255, anchor=anchor); bb = mk.getbbox()
    if gl:
        g2 = Image.new('RGBA', bg.size, gl); g2.putalpha(mk.filter(ImageFilter.GaussianBlur(26 * S)).point(lambda p: p * gl[3] // 255)); bg.alpha_composite(g2)
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 170)); sh.putalpha(mk.filter(ImageFilter.GaussianBlur(7 * S)).point(lambda p: p * 170 // 255)); bg.alpha_composite(sh, (0, 5 * S))
    k = np.clip((np.arange(H) - bb[1]) / max(1, bb[3] - bb[1]), 0, 1)[:, None]
    arr = np.zeros((H, W, 4), np.uint8)
    for i in range(3): arr[..., i] = (top[i] * (1 - k) + bot[i] * k).astype(np.uint8)
    arr[..., 3] = np.array(mk); bg.alpha_composite(Image.fromarray(arr))
    return bb

# ---------- topo: Global | Ulisses à esquerda, FC27 no canto direito ----------
topo = fit(load(A + 'topo.png'), 330 * S, 74 * S); bg.alpha_composite(topo, (60 * S, 62 * S))
fc = fit(load(A + 'selo-fc27.png'), 150 * S, 44 * S); bg.alpha_composite(fc, (W - 60 * S - fc.width, 62 * S + (74 * S - fc.height) // 2))

# ---------- título ----------
spaced((W / 2, 200 * S), 'ETERNITY CUP #2', F(CB, 40), GOLD, 9)
dr.line([(W / 2 - 300 * S, 200 * S), (W / 2 - 190 * S, 200 * S)], fill=(246, 200, 92, 200), width=2 * S)
dr.line([(W / 2 + 190 * S, 200 * S), (W / 2 + 300 * S, 200 * S)], fill=(246, 200, 92, 200), width=2 * S)
grad_text((W / 2, 300 * S), 'ÚLTIMAS', F(BLK, 150), (255, 255, 255), (205, 240, 242), gl=(40, 230, 214, 70))
grad_text((W / 2, 440 * S), 'VAGAS', F(BLK, 190), (255, 238, 170), (226, 150, 40), gl=(255, 170, 60, 120))

# ---------- troféu oficial ----------
tro = fit(load(A + 'trophy.webp'), 470 * S, 330 * S)
glow_mask(lambda d: d.ellipse([W / 2 - 200 * S, 560 * S, W / 2 + 200 * S, 860 * S], fill=255), (255, 190, 90, 70), 60 * S)
bg.alpha_composite(tro, ((W - tro.width) // 2, 535 * S))
# pedestal de luz sob o troféu
glow_mask(lambda d: d.ellipse([W / 2 - 230 * S, 850 * S, W / 2 + 230 * S, 880 * S], fill=255), (40, 230, 214, 150), 14 * S)

# (y 880–1020 livre para a figurinha de link)
text((W / 2, 1052 * S), 'TOQUE NO LINK ACIMA E GARANTA A SUA', F(BB, 25), SOFT, shadow=120, gr=8)

# ---------- 12 vagas: 8 confirmadas + 4 abertas ----------
cols, rows, cw, ch, gx, gy = 4, 3, 214, 96, 18, 16
x0 = (1080 - (cols * cw + (cols - 1) * gx)) / 2; y0 = 1104
for i in range(12):
    r, c = divmod(i, cols); bx = (x0 + c * (cw + gx)) * S; by = (y0 + r * (ch + gy)) * S
    box = [bx, by, bx + cw * S, by + ch * S]
    if i < 8:
        glow_mask(lambda d, b=box: d.rounded_rectangle(b, 16 * S, fill=255), (246, 200, 92, 60), 10 * S)
        sl = Image.new('RGBA', (cw * S, ch * S)); a2 = np.zeros((ch * S, cw * S, 4), np.uint8)
        kk = np.linspace(0, 1, ch * S)[:, None]
        for j, (t0, t1) in enumerate([(52, 22), (44, 34), (40, 46)]): a2[..., j] = (t0 * (1 - kk) + t1 * kk).astype(np.uint8)
        a2[..., 3] = 255; sl = Image.fromarray(a2)
        mk = Image.new('L', sl.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, sl.width - 1, sl.height - 1], 16 * S, fill=255); sl.putalpha(mk)
        bg.alpha_composite(sl, (int(bx), int(by)))
        dr.rounded_rectangle(box, 16 * S, outline=GOLD, width=3 * S)
        cxm = bx + cw * S / 2
        # selo de confirmada: círculo dourado com check
        ccy = by + 34 * S
        dr.ellipse([cxm - 17 * S, ccy - 17 * S, cxm + 17 * S, ccy + 17 * S], fill=GOLD)
        dr.line([(cxm - 8 * S, ccy + 1 * S), (cxm - 2 * S, ccy + 7 * S), (cxm + 9 * S, ccy - 6 * S)], fill=(20, 30, 34, 255), width=4 * S, joint='curve')
        ImageDraw.Draw(bg).text((cxm, by + 74 * S), 'CONFIRMADA', font=F(CB, 24), fill=(255, 236, 190, 255), anchor='mm')
    else:
        glow_mask(lambda d, b=box: d.rounded_rectangle(b, 16 * S, outline=255, width=4 * S), (40, 230, 214, 170), 9 * S)
        # borda tracejada
        L = [(box[0] + 16 * S, box[1]), (box[2] - 16 * S, box[1])]
        dr.rounded_rectangle(box, 16 * S, fill=(6, 38, 44, 200))
        dr.rounded_rectangle(box, 16 * S, outline=TEAL, width=3 * S)
        cxm = bx + cw * S / 2
        ImageDraw.Draw(bg).text((cxm, by + 36 * S), 'SUA EQUIPE', font=F(BLK, 34), fill=WHITE, anchor='mm')
        ImageDraw.Draw(bg).text((cxm, by + 72 * S), 'VAGA ABERTA', font=F(CB, 22), fill=TEAL, anchor='mm')

# ---------- faixa de contagem ----------
yb = 1462
text((W / 2, (yb + 4) * S), '8 EQUIPES CONFIRMADAS  ·  RESTAM 4 VAGAS', F(XB, 44), WHITE, shadow=150, gr=10)
# ---------- data / inscrição ----------
pill = [W / 2 - 400 * S, 1520 * S, W / 2 + 400 * S, 1610 * S]
glow_mask(lambda d: d.rounded_rectangle(pill, 45 * S, fill=255), (246, 200, 92, 90), 16 * S)
pg = np.zeros((90 * S, 800 * S, 4), np.uint8); kx = np.linspace(0, 1, 800 * S)[None, :]
for j, (t0, t1) in enumerate([(255, 232), (226, 170), (130, 70)]): pg[..., j] = (t0 * (1 - kx) + t1 * kx).astype(np.uint8)
pg[..., 3] = 255; pim = Image.fromarray(pg); mk = Image.new('L', pim.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, pim.width - 1, pim.height - 1], 45 * S, fill=255); pim.putalpha(mk)
bg.alpha_composite(pim, (int(pill[0]), int(pill[1])))
ImageDraw.Draw(bg).text((W / 2, 1566 * S), 'COMEÇA QUINTA · 17/12 · 21H40', font=F(BLK, 50), fill=(22, 18, 10, 255), anchor='mm')
text((W / 2, 1650 * S), 'Inscrição R$ 59,90 · globalproesports.com', F(BS, 28), SOFT, shadow=130, gr=8)

out = sys.argv[2]
bg.convert('RGB').save(out + '-2160x3840.jpg', quality=93)
bg.convert('RGB').resize((1080, 1920), Image.LANCZOS).save(out + '-1080x1920.jpg', quality=93)
print('ok')
