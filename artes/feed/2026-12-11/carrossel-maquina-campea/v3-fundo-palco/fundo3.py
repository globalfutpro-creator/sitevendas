import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(11)
W, H = 2160, 2700
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def blur(a, r):
    m = a.max() or 1
    return np.asarray(Image.fromarray((np.clip(a / m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255 * m
def blurrgb(a, r):
    m = a.max() or 1
    return np.asarray(Image.fromarray((np.clip(a / m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255 * m

img = np.zeros((H, W, 3), np.float32) + np.array([0.025, 0.015, 0.02])
FLOOR = 1760
# ---- telão de LED (palco de premiação)
L0, L1 = 300, FLOOR - 40
wall = ((yy >= L0) & (yy < L1)).astype(np.float32)
u = (xx - 1080) / 1080; v = (yy - 1050) / 700
# chevrons diagonais apontando para o centro + gradiente preto→vermelho→dourado
chev = (np.abs(u) * 6 + v * 3) % 1.0
stripes = np.clip(np.cos(chev * 2 * math.pi) * 0.5 + 0.5, 0, 1) ** 3
rad = np.clip(1 - np.sqrt(u ** 2 * 0.9 + v ** 2), 0, 1)
col = (np.array([0.75, 0.04, 0.10])[None, None] * (0.25 + 0.75 * rad[..., None])
       + np.array([1.0, 0.72, 0.25])[None, None] * (rad[..., None] ** 3) * 0.9)
screen = col * (0.45 + 0.55 * stripes[..., None])
# grade de pixels do LED
grid = (0.55 + 0.45 * (np.cos(xx * 2 * math.pi / 7) * 0.5 + 0.5) * (np.cos(yy * 2 * math.pi / 7) * 0.5 + 0.5))
screen *= grid[..., None]
# moldura/divisões dos módulos do telão
mods = ((np.abs((xx % 270) - 135) > 132) | (np.abs(((yy - L0) % 270) - 135) > 132)).astype(np.float32)
screen *= (1 - 0.6 * mods)[..., None]
img = img * (1 - wall[..., None]) + screen * 1.35 * wall[..., None]
# brilho do telão espalhando
img += blurrgb(screen * wall[..., None], 60) * 0.5

# ---- treliça no topo com moving heads
tr = Image.new('L', (W, H), 0); td = ImageDraw.Draw(tr)
for y0 in (40, 95):
    td.rectangle([0, y0, W, y0 + 10], fill=255)
for x in range(0, W, 60):
    td.line([(x, 50), (x + 60, 95)], fill=255, width=5)
truss = np.asarray(tr).astype(np.float32) / 255
img = img * (1 - truss[..., None] * 0.9) + np.array([0.09, 0.08, 0.09])[None, None] * truss[..., None]
beams = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(beams)
heads = [(240, 125), (620, 125), (1080, 125), (1540, 125), (1920, 125)]
tgts = [(1300, 2000), (300, 2100), (760, 2200), (1860, 2100), (860, 2000)]
for (hx, hy), (tx, ty) in zip(heads, tgts):
    a = math.atan2(ty - hy, tx - hx); sp = 0.05; Ln = 2600
    bd.polygon([(hx, hy), (hx + Ln * math.cos(a - sp), hy + Ln * math.sin(a - sp)), (hx + Ln * math.cos(a + sp), hy + Ln * math.sin(a + sp))], fill=60)
bm = np.asarray(beams.filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255
fall = np.clip(1.2 - (yy - 250) / 2200, 0.2, 1)
img += np.array([1.0, 0.92, 0.75])[None, None] * (bm * fall)[..., None] * 1.1
for hx, hy in heads:
    r2 = (xx - hx) ** 2 + (yy - hy) ** 2
    img += np.array([1, 0.95, 0.85])[None, None] * (2.5 * np.exp(-r2 / 18 ** 2) + 0.5 * np.exp(-r2 / 90 ** 2))[..., None]

# ---- piso do palco espelhado
fl = (yy >= FLOOR).astype(np.float32)
src = img[max(0, 2 * FLOOR - H):FLOOR][::-1]
refl = np.zeros_like(img); refl[FLOOR:FLOOR + src.shape[0]] = src
refl = blurrgb(refl, 10)
fade = np.clip(1 - (yy - FLOOR) / 650, 0, 1) ** 1.5
img = img * (1 - fl[..., None]) + (refl * 0.7 * fade[..., None] + np.array([0.02, 0.01, 0.015])) * fl[..., None]
edge = np.exp(-((yy - FLOOR) / 4) ** 2)
img += np.array([1.0, 0.75, 0.3])[None, None] * (edge + blur(edge, 14) * 0.6)[..., None] * 1.2

# ---- fontes de pirotecnia (gerbs) no palco
py = Image.new('RGB', (W, H), 0); pd = ImageDraw.Draw(py)
for gx in (170, 470, 1690, 1990):
    for _ in range(1300):
        h = rng.uniform(0, 1) ** 0.7 * 1050
        x = gx + rng.normal(0, 8 + h * 0.07); y = FLOOR - h
        Ls = rng.uniform(6, 26); w = int(rng.choice([1, 2, 2, 3]))
        c = (255, int(rng.uniform(200, 240)), int(rng.uniform(120, 200))) if rng.random() < 0.7 else (255, 255, 240)
        f = 1 - h / 1200
        pd.line([(x, y), (x + rng.normal(0, 2), y + Ls)], fill=tuple(int(cc * f) for cc in c), width=w)
pa = np.asarray(py).astype(np.float32) / 255
img += pa * 1.4 + blurrgb(pa, 12) * 2.2 + blurrgb(pa, 50) * 1.2

# ---- chuva de papel picado metálico (ticker tape) dourado e prata
tp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
for i in range(260):
    x = rng.uniform(0, W); y = rng.uniform(0, 2350)
    if y > 1900 and rng.random() < 0.7: continue
    depth = rng.uniform(0.4, 1.6)
    w = int(5 * depth + 3); h = int(34 * depth + 8)
    gold = rng.random() < 0.6
    base = (246, 196, 70) if gold else (220, 224, 235)
    shade = rng.uniform(0.45, 1.0)
    piece = Image.new('RGBA', (w, h), tuple(int(c * shade) for c in base) + (255,))
    piece = piece.rotate(rng.uniform(0, 180), expand=True, resample=Image.BICUBIC)
    if depth < 0.7 or depth > 1.4:
        piece = piece.filter(ImageFilter.GaussianBlur(3 if depth > 1.4 else 1.5))
    tp.alpha_composite(piece, (int(x), int(y)))
ta = np.asarray(tp).astype(np.float32) / 255
logo_safe = 1 - 0.9 * np.exp(-(((xx - 1080) / 480) ** 2 + ((yy - 205) / 150) ** 2)) - 0.9 * np.exp(-(((xx - 1870) / 260) ** 2 + ((yy - 225) / 110) ** 2))
al = ta[..., 3] * np.clip(logo_safe, 0, 1)
img = img * (1 - al[..., None]) + ta[..., :3] * 1.0 * al[..., None]

# ---- legibilidade dos textos de baixo + vinheta
bot = np.clip((yy - 1750) / 600, 0, 1)
img *= (1 - 0.55 * bot)[..., None]
vig = np.sqrt(((xx - 1080) / 1400) ** 2 + ((yy - 1200) / 1700) ** 2)
img *= np.clip(1.3 - vig * 0.6, 0.4, 1)[..., None]
img = 1 - np.exp(-img * 1.25)
Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8)).save('fundo-novo-2160x2700.png')
print('ok')
