# Fundo panorâmico 4 lâminas (8640x2700) que se interliga nas emendas
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(11)
S = 2160; N = 4; W = S * N; H = 2700; FLOOR = 1760
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

def gblur(a, r):
    m = float(a.max()) or 1.0
    if a.ndim == 2:
        im = Image.fromarray((np.clip(a / m, 0, 1) * 255).astype(np.uint8))
    else:
        im = Image.fromarray((np.clip(a / m, 0, 1) * 255).astype(np.uint8), 'RGB')
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255 * m

def g(x, c, s):
    return np.exp(-((x - c) / s) ** 2)

img = np.zeros((H, W, 3), np.float32) + np.array([0.025, 0.015, 0.02], np.float32)
X = xx[0]  # 1D

# ---- telão de LED contínuo
L0, L1 = 300, FLOOR - 40
wall = ((yy >= L0) & (yy < L1)).astype(np.float32)
k = np.clip((xx // S), 0, N - 1); cx = k * S + S / 2
u = (xx - cx) / (S / 2); v = (yy - 1050) / 700
chev = (np.abs(u) * 6 + v * 3) % 1.0
stripes = (np.cos(chev * 2 * math.pi) * 0.5 + 0.5) ** 3
del chev
# intensidade/cor por lâmina (suave entre elas)
bright = (1.0 * g(X, 1080, 1300) + 0.55 * g(X, 3240, 1300) + 1.1 * g(X, 5400, 1300) + 0.6 * g(X, 7560, 1300))
goldmix = (0.9 * g(X, 1080, 1300) + 0.5 * g(X, 3240, 1300) + 1.2 * g(X, 5400, 1200) + 1.0 * g(X, 7560, 1300))
centers = [(1080, 1050), (3240, 1000), (5400, 900), (7560, 1050)]
rad = np.zeros((H, W), np.float32)
for (ccx, ccy) in centers:
    rad = np.maximum(rad, np.clip(1 - np.sqrt(((xx - ccx) / 1080) ** 2 * 0.9 + ((yy - ccy) / 700) ** 2), 0, 1))
red = np.array([0.75, 0.04, 0.10], np.float32); gold = np.array([1.0, 0.72, 0.25], np.float32)
m = (0.0 * g(X, 1080, 1200) + 0.12 * g(X, 3240, 1200) + 0.35 * g(X, 5400, 1200) + 0.85 * g(X, 7560, 1300))[None, :, None]
amber = np.array([0.80, 0.45, 0.08], np.float32)
basec = red[None, None] * (1 - m) + amber[None, None] * m
screen = (basec * (0.25 + 0.75 * rad[..., None]) + gold[None, None] * (rad[..., None] ** 3) * (0.9 * goldmix[None, :, None]))
screen *= (0.45 + 0.55 * stripes[..., None]) * bright[None, :, None]
del stripes, u, v, k, cx
grid = 0.55 + 0.45 * (np.cos(xx * 2 * math.pi / 7) * 0.5 + 0.5) * (np.cos(yy * 2 * math.pi / 7) * 0.5 + 0.5)
mods = ((np.abs((xx % 270) - 135) > 132) | (np.abs(((yy - L0) % 270) - 135) > 132)).astype(np.float32)
screen *= (grid * (1 - 0.6 * mods))[..., None] * 1.35
del grid, mods
img = img * (1 - wall[..., None]) + screen * wall[..., None]
img += gblur(screen * wall[..., None], 60) * 0.5
del screen, rad

# ---- treliça com moving heads (contínua)
tr = Image.new('L', (W, H), 0); td = ImageDraw.Draw(tr)
for y0 in (40, 95):
    td.rectangle([0, y0, W, y0 + 10], fill=255)
for x in range(0, W, 60):
    td.line([(x, 50), (x + 60, 95)], fill=255, width=5)
truss = np.asarray(tr).astype(np.float32) / 255
img = img * (1 - truss[..., None] * 0.9) + np.array([0.09, 0.08, 0.09])[None, None] * truss[..., None]
beams = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(beams)
heads = []
# lâmina 1 (igual à capa aprovada)
pairs = [((240, 125), (1300, 2000)), ((620, 125), (300, 2100)), ((1540, 125), (1860, 2100)), ((1920, 125), (860, 2000))]
# lâmina 2: feixes atravessando a emenda 1|2 e 2|3
pairs += [((2600, 125), (1700, 2200)), ((3700, 125), (4700, 2200)), ((4100, 125), (2900, 2300))]
# lâmina 3: canhão central + feixes cruzados nas laterais
pairs += [((4700, 125), (5600, 2100)), ((6100, 125), (5200, 2100)), ((4500, 125), (3900, 2200)), ((6300, 125), (6900, 2200))]
# lâmina 4: dois feixes suaves que vêm da 3
pairs += [((6800, 125), (7900, 2200)), ((8300, 125), (7200, 2200))]
for (hx, hy), (tx, ty) in pairs:
    a = math.atan2(ty - hy, tx - hx); sp = 0.05; Ln = 2600
    bd.polygon([(hx, hy), (hx + Ln * math.cos(a - sp), hy + Ln * math.sin(a - sp)), (hx + Ln * math.cos(a + sp), hy + Ln * math.sin(a + sp))], fill=60)
    heads.append((hx, hy))
# canhão central da lâmina 3 (cone largo sobre o troféu)
bd.polygon([(5400 - 60, 110), (5400 + 60, 110), (5400 + 700, 2000), (5400 - 700, 2000)], fill=55)
heads.append((5400, 125))
bm = np.asarray(beams.filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255
fall = np.clip(1.2 - (yy - 250) / 2200, 0.2, 1)
img += np.array([1.0, 0.92, 0.75])[None, None] * (bm * fall)[..., None] * 1.1
del bm, fall
for hx, hy in heads:
    x0, x1 = max(0, hx - 500), min(W, hx + 500)
    r2 = (xx[:700, x0:x1] - hx) ** 2 + (yy[:700, x0:x1] - hy) ** 2
    img[:700, x0:x1] += np.array([1, 0.95, 0.85])[None, None] * (2.5 * np.exp(-r2 / 18 ** 2) + 0.5 * np.exp(-r2 / 90 ** 2))[..., None]

# ---- trilhas de luz douradas atravessando as emendas (1→2 e 3→4)
rib = Image.new('L', (W, H), 0); rd = ImageDraw.Draw(rib)
def curve(p0, p1, p2, n=200):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]
for c in [curve((1500, 1740), (2300, 1500), (2900, 380)), curve((1560, 1745), (2400, 1560), (3050, 420)),
          curve((6200, 380), (6700, 1500), (7700, 1745)), curve((6050, 420), (6600, 1560), (7600, 1740))]:
    rd.line(c, fill=255, width=6)
rb = np.asarray(rib).astype(np.float32) / 255
rb = rb * 0.9 + gblur(rb, 10) * 1.2 + gblur(rb, 40) * 0.8
img += gold[None, None] * rb[..., None] * 0.8
del rb

# ---- piso espelhado contínuo
fl = (yy >= FLOOR).astype(np.float32)
src = img[2 * FLOOR - H:FLOOR][::-1].copy()
refl = np.zeros_like(img); refl[FLOOR:FLOOR + src.shape[0]] = src
refl = gblur(refl, 10)
fade = np.clip(1 - (yy - FLOOR) / 650, 0, 1) ** 1.5
img = img * (1 - fl[..., None]) + (refl * 0.7 * fade[..., None] + np.array([0.02, 0.01, 0.015])) * fl[..., None]
del refl, src, fl, fade
edge = np.exp(-((yy - FLOOR) / 4) ** 2)
img += gold[None, None] * (edge + gblur(edge, 14) * 0.6)[..., None] * 1.2
del edge

# ---- pirotecnia: fontes da capa + fontes NAS EMENDAS (metade em cada lâmina)
py = Image.new('RGB', (W, H), 0); pd = ImageDraw.Draw(py)
fountains = [(170, 1.0), (470, 1.0), (1690, 1.0), (1990, 1.0),
             (4320, 1.15), (6480, 1.15),            # emendas 2|3 e 3|4
             (4720, 1.0), (6080, 1.0),              # lâmina 3 (cerimônia)
             (8470, 0.7)]
for gx, sc in fountains:
    for _ in range(int(1300 * sc)):
        h = rng.uniform(0, 1) ** 0.7 * 1050 * sc
        x = gx + rng.normal(0, 8 + h * 0.07); y = FLOOR - h
        Ls = rng.uniform(6, 26); w = int(rng.choice([1, 2, 2, 3]))
        c = (255, int(rng.uniform(200, 240)), int(rng.uniform(120, 200))) if rng.random() < 0.7 else (255, 255, 240)
        f = max(0, 1 - h / (1200 * sc))
        pd.line([(x, y), (x + rng.normal(0, 2), y + Ls)], fill=tuple(int(cc * f) for cc in c), width=w)
pa = np.asarray(py).astype(np.float32) / 255
img += pa * 1.4 + gblur(pa, 12) * 2.2 + gblur(pa, 50) * 1.2
del pa

# ---- papel metalizado (contínuo, densidade diferente por lâmina; peças cruzam as emendas)
tp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
dens = [260, 150, 380, 110]
for i in range(N):
    for _ in range(dens[i]):
        x = rng.uniform(i * S - 60, (i + 1) * S + 60); y = rng.uniform(0, 2350)
        if y > 1900 and rng.random() < 0.7: continue
        lx = x - i * S
        if ((lx - 1080) / 480) ** 2 + ((y - 205) / 150) ** 2 < 1.4: continue
        if ((lx - 1870) / 260) ** 2 + ((y - 225) / 110) ** 2 < 1.4: continue
        depth = rng.uniform(0.4, 1.6)
        w = int(5 * depth + 3); h = int(34 * depth + 8)
        base = (246, 196, 70) if rng.random() < 0.6 else (220, 224, 235)
        shade = rng.uniform(0.45, 1.0)
        piece = Image.new('RGBA', (w, h), tuple(int(c * shade) for c in base) + (255,))
        piece = piece.rotate(rng.uniform(0, 180), expand=True, resample=Image.BICUBIC)
        if depth < 0.7 or depth > 1.4:
            piece = piece.filter(ImageFilter.GaussianBlur(3 if depth > 1.4 else 1.5))
        tp.alpha_composite(piece, (int(x), int(y)))
ta = np.asarray(tp).astype(np.float32) / 255
al = ta[..., 3]
img = img * (1 - al[..., None]) + ta[..., :3] * al[..., None]
del ta, al

# ---- logos do topo protegidos + legibilidade embaixo + vinheta contínua (só nas pontas)
lx = xx % S
top = np.clip(1 - yy / 330, 0, 1) ** 1.5
img *= (1 - 0.45 * top * np.exp(-((lx - 1080) / 500) ** 2))[..., None]
bot = np.clip((yy - 1750) / 600, 0, 1)
img *= (1 - 0.55 * bot)[..., None]
vy = np.clip(1.3 - np.abs((yy - 1200) / 1700) * 0.6, 0.4, 1)
vx = np.clip(np.minimum(xx, W - xx) / 900, 0, 1) * 0.35 + 0.65
img *= (vy * vx)[..., None]
img = 1 - np.exp(-img * 1.25)
out = Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8))
out.save('panorama-8640x2700.png')
for i in range(N):
    out.crop((i * S, 0, (i + 1) * S, H)).save(f'fundo-l{i+1}.png')
out.resize((W // 6, H // 6), Image.LANCZOS).save('panorama-prev.jpg')
print('ok')
