import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(27); random.seed(27)
W, H = 2160, 2700

def add(base, layer):  # additive float
    return np.clip(base + layer, 0, None)

def blur(arr, r):
    im = Image.fromarray(np.clip(arr * 255 / max(arr.max(), 1e-6), 0, 255).astype(np.uint8))
    s = arr.max()
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255 * s

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
img = np.zeros((H, W, 3), np.float32)

# --- céu: vermelho vivo com bloom dourado no centro
d = np.sqrt(((xx - 1080) / 1300) ** 2 + ((yy - 1000) / 1100) ** 2)
sky = np.clip(1 - d, 0, 1) ** 1.6
red = np.array([0.84, 0.07, 0.13]); deep = np.array([0.20, 0.01, 0.04]); gold = np.array([1.0, 0.70, 0.22])
img += deep[None, None] * 1.0
img += red[None, None] * sky[..., None] * 1.15
core = np.exp(-(((xx - 1080) / 620) ** 2 + ((yy - 1040) / 520) ** 2))
img += gold[None, None] * core[..., None] * 0.55

# névoa / fumaça
n = rng.random((H // 60 + 2, W // 60 + 2)).astype(np.float32)
smoke = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
smoke = blur(smoke, 40)
img += np.array([0.55, 0.12, 0.10])[None, None] * (smoke[..., None] * 0.35) * np.clip(1.3 - yy / H, 0, 1)[..., None]

# --- refletores: feixes volumétricos
beams = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(beams)
lights = [(170, 860), (330, 860), (490, 920), (1670, 920), (1830, 860), (1990, 860)]
targets = [(1300, 2300), (1500, 2400), (1100,2300), (1060,2300), (660, 2400), (860, 2300)]
for (lx, ly), (tx, ty) in zip(lights, targets):
    ang = math.atan2(ty - ly, tx - lx); spread = 0.13; L = 2200
    p1 = (lx + L * math.cos(ang - spread), ly + L * math.sin(ang - spread))
    p2 = (lx + L * math.cos(ang + spread), ly + L * math.sin(ang + spread))
    bd.polygon([(lx, ly), p1, p2], fill=46)
beams = np.asarray(beams.filter(ImageFilter.GaussianBlur(50))).astype(np.float32) / 255
img += np.array([1.0, 0.93, 0.85])[None, None] * beams[..., None] * 0.9

# --- arquibancada (bowl), mais alta nas laterais
def top_edge(x):
    return 1330 - 330 * ((x - 1080) / 1150) ** 2
te = top_edge(xx)
stand = (yy > te).astype(np.float32)
# torcida em baixa resolução
def crowdtex(s):
    h3, w3 = H // s + 1, W // s + 1
    idx = rng.choice(len(pal), size=(h3, w3), p=[0.30, 0.16, 0.30, 0.12, 0.08, 0.04])
    c = pal[idx] * (0.35 + 0.65 * rng.random((h3, w3, 1)) ** 1.5)
    return np.asarray(Image.fromarray((c * 255).astype(np.uint8)).resize((W, H), Image.NEAREST).filter(ImageFilter.GaussianBlur(s*0.45))).astype(np.float32) / 255
pal = np.array([[0.85, 0.08, 0.12], [0.95, 0.92, 0.9], [0.08, 0.06, 0.07], [0.75, 0.5, 0.38], [0.6, 0.05, 0.08], [0.98, 0.78, 0.3]], np.float32)
c1, c2, c3 = crowdtex(3), crowdtex(5), crowdtex(8)
# fileiras (perspectiva: mais finas em cima)
rel = np.clip((yy - te) / (2700 - te + 1), 0, 1)
rows = 0.88 + 0.12 * np.cos((rel ** 0.7) * 2 * math.pi * 30 + 0.002*xx)
wa = np.clip(1 - rel * 2.2, 0, 1)[..., None]; wc = np.clip(rel * 2.2 - 1.2, 0, 1)[..., None]
crowd = c1 * wa + c3 * wc + c2 * (1 - wa - wc)
# luz sobre a torcida: forte perto do topo/centro, some embaixo
lit = np.clip(1.15 - rel * 1.25, 0.08, 1.15) * (0.75 + 0.5 * np.exp(-((xx - 1080) / 900) ** 2))
crowd_l = crowd * (rows * lit)[..., None] * 0.95 + red[None, None] * 0.10 * lit[..., None]
img = img * (1 - stand[..., None]) + (crowd_l + img * 0.25) * stand[..., None]
# anel de LED entre os anéis + borda do topo dourada
for off, col, k in [(0, gold, 1.6), (300, red, 1.4)]:
    band = np.exp(-((yy - (te + off)) / (9 if off == 0 else 16)) ** 2)
    img += col[None, None] * band[..., None] * k
    img += col[None, None] * blur(band, 22)[..., None] * 0.8
# flashes de celular na torcida
fl = np.zeros((H, W), np.float32)
for _ in range(1400):
    x = rng.integers(0, W); y = rng.integers(0, H)
    if y > top_edge(x) + 6 and y < 2300:
        fl[y, x] = rng.uniform(0.6, 2.2)
fl = blur(fl, 2.2) * 6 + fl
img += np.array([1, 0.97, 0.92])[None, None] * fl[..., None]

# estrutura da cobertura (silhueta escura acima da arquibancada, nas laterais)
roof = ((yy > te - 210 * (np.abs(xx - 1080) / 1080) ** 1.5) & (yy <= te)).astype(np.float32)
roof = blur(roof, 3)
img = img * (1 - 0.8 * roof[..., None]) + np.array([0.06, 0.02, 0.03])[None, None] * roof[..., None]
# --- refletores (núcleos)
lg = np.zeros((H, W), np.float32)
for lx, ly in lights:
    r2 = (xx - lx) ** 2 + (yy - ly) ** 2
    for dx in (-34, 0, 34):
        for dy in (-22, 22):
            lg += 2.2 * np.exp(-((xx - lx - dx) ** 2 + (yy - ly - dy) ** 2) / (13 ** 2))
    lg += 0.9 * np.exp(-r2 / (110 ** 2)) + 0.22 * np.exp(-r2 / (420 ** 2))
img += np.array([1, 0.96, 0.9])[None, None] * lg[..., None]

# --- fogos de artifício
fw = Image.new('RGB', (W, H), 0); fd = ImageDraw.Draw(fw)
bursts = [(330, 360, 290, (255, 205, 90)), (1830, 340, 280, (235, 240, 255)), (700, 620, 200, (255, 110, 90)),
          (1460, 600, 210, (255, 200, 80)), (1080, 470, 150, (240, 240, 255))]
for cx, cy, R, col in bursts:
    for i in range(170):
        a = rng.uniform(0, 2 * math.pi); r = R * rng.uniform(0.55, 1.0)
        pts = []
        for t in np.linspace(0.12, 1, 14):
            px = cx + math.cos(a) * r * t; py = cy + math.sin(a) * r * t + 60 * t ** 2.2
            pts.append((px, py))
        c = tuple(int(v * rng.uniform(0.55, 1)) for v in col)
        fd.line(pts, fill=c, width=2)
        for t in np.linspace(0.75, 1.15, 4):  # cauda pontilhada
            px = cx + math.cos(a) * r * t; py = cy + math.sin(a) * r * t + 60 * t ** 2.2 + 18 * (t - .75) * 10
            fd.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
fwa = np.asarray(fw).astype(np.float32) / 255
fwg = np.asarray(fw.filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255
# proteger a área dos logos do topo
logo_mask = 1 - 0.85 * np.exp(-(((xx - 1080) / 420) ** 2 + ((yy - 205) / 140) ** 2))
img += (fwa * 1.3 + fwg * 2.6) * logo_mask[..., None]
for cx, cy, R, col in bursts:
    r2 = (xx - cx) ** 2 + (yy - cy) ** 2
    img += np.array(col)[None, None] / 255 * (0.35 * np.exp(-r2 / ((R * 0.9) ** 2)))[..., None] * logo_mask[..., None]

# --- chuva de faíscas douradas e prata
sp = Image.new('RGB', (W, H), 0); sd = ImageDraw.Draw(sp)
for _ in range(1500):
    x = rng.uniform(-100, W + 100); y = rng.uniform(-50, 2250)
    dens = 1.0 if y < 1300 else 0.35
    if rng.random() > dens: continue
    L = rng.uniform(4, 26) ** 1.0; w = int(rng.choice([2, 2, 3, 3, 4, 5]))
    col = (255, int(rng.uniform(175, 215)), int(rng.uniform(60, 110))) if rng.random() < 0.62 else (235, 238, 250)
    f = rng.uniform(0.4, 1)
    c = tuple(int(v * f) for v in col)
    ang = rng.uniform(-0.5, 0.5)
    sd.line([(x, y), (x + L * math.sin(ang), y + L * math.cos(ang))], fill=c, width=w)
    if rng.random() < 0.06:
        g = rng.uniform(14, 36); sd.line([(x - g, y), (x + g, y)], fill=c, width=2); sd.line([(x, y - g), (x, y + g)], fill=c, width=2)
spa = np.asarray(sp).astype(np.float32) / 255
spg = np.asarray(sp.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
img += (spa * 1.25 + spg * 1.6) * logo_mask[..., None]

# --- legibilidade embaixo (textos) e vinheta
bot = np.clip((yy - 1650) / 700, 0, 1) ** 1.3
img = img * (1 - 0.72 * bot)[..., None] + deep[None, None] * 0.25 * bot[..., None]
top = np.clip(1 - yy / 330, 0, 1) ** 1.5
img = img * (1 - 0.45 * top * np.exp(-((xx - 1080) / 500) ** 2))[..., None]
vig = np.sqrt(((xx - 1080) / 1500) ** 2 + ((yy - 1250) / 1700) ** 2)
img *= np.clip(1.25 - vig * 0.55, 0.45, 1)[..., None]

# tone map suave
img = 1 - np.exp(-img * 1.15)
out = Image.fromarray(np.clip(img * 255, 0, 255).astype(np.uint8))
out.save('fundo-novo-2160x2700.png')
print('ok')
