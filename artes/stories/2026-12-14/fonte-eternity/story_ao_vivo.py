# Stories AO VIVO AGORA 14/12 · 2 jogos (Lia) · 2160x3840, coordenadas 1080x1920 x S
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1].rstrip('/') + '/'; A, FD = D + 'a/', D + 'f/'
S = 2; W, H = 1080 * S, 1920 * S
def F(n, s): return ImageFont.truetype(FD + n + '.ttf', int(s * S))
BLK = 'BarlowCondensed-BlackItalic'; XB = 'BarlowCondensed-ExtraBoldItalic'; CB = 'BarlowCondensed-Bold'; BB = 'Barlow-Bold'; BS = 'Barlow-SemiBold'
WHITE = (255, 255, 255, 255); RED = (255, 46, 76, 255); SOFT = (214, 220, 240, 255); GOLD = (246, 200, 92, 255)
def load(p): im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def fit(im, w, h): k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)

# fundo: estúdio de transmissão noturno, grafite-azulado com feixe vermelho de "ON AIR"
y, x = np.mgrid[0:H, 0:W].astype(np.float32); nx, ny = x / W, y / H
base = np.array([6, 8, 18]) * (1 - ny[..., None]) + np.array([14, 10, 26]) * ny[..., None]
base += np.array([255, 30, 70]) * (np.exp(-(((nx - 0.5) / 0.55) ** 2 + ((ny - 0.13) / 0.10) ** 2)) * 0.30)[..., None]
base += np.array([60, 90, 255]) * (np.exp(-(((nx - 0.5) / 0.6) ** 2 + ((ny - 0.62) / 0.25) ** 2)) * 0.16)[..., None]
# linhas de varredura horizontais (sinal de TV) bem leves
base += ((np.mod(y, 6 * S) < 1 * S) * 3.5)[..., None]
# faixas diagonais tipo placar
for off, inten in [(0.30, 10), (0.34, 6), (0.80, 8)]:
    d = np.abs((nx * 0.55 - ny) + off); base += (np.exp(-(d / 0.004) ** 2) * inten)[..., None] * np.array([1.0, 0.5, 0.7])
base += np.random.default_rng(14).normal(0, 2.0, (H, W, 1))
base *= np.clip(1 - 0.5 * (((nx - 0.5) ** 2) * 1.4 + ((ny - 0.5) ** 2) * 1.2), 0.4, 1)[..., None]
bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA'); dr = ImageDraw.Draw(bg)

def glow(fn, color, r):
    mk = Image.new('L', bg.size, 0); fn(ImageDraw.Draw(mk)); mk = mk.filter(ImageFilter.GaussianBlur(r))
    g = Image.new('RGBA', bg.size, color); g.putalpha(mk.point(lambda p: p * color[3] // 255)); bg.alpha_composite(g)
def text(xy, s, font, fill, anchor='mm', shadow=160, gr=12):
    if shadow: glow(lambda d: d.text(xy, s, font=font, fill=255, anchor=anchor), (0, 0, 0, shadow), gr * S)
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)
def spaced(xy, s, font, fill, sp):
    d = ImageDraw.Draw(bg); w = sum(d.textlength(c, font=font) for c in s) + sp * S * (len(s) - 1); xx = xy[0] - w / 2
    for c in s: d.text((xx, xy[1]), c, font=font, fill=fill, anchor='lm'); xx += d.textlength(c, font=font) + sp * S

# topo
topo = fit(load(A + 'topo.png'), 330 * S, 74 * S); bg.alpha_composite(topo, (60 * S, 62 * S))
fc = fit(load(A + 'selo-fc27.png'), 150 * S, 44 * S); bg.alpha_composite(fc, (W - 60 * S - fc.width, 62 * S + (74 * S - fc.height) // 2))

# selo AO VIVO + título
px0, px1, py0, py1 = W / 2 - 120 * S, W / 2 + 120 * S, 190 * S, 246 * S
glow(lambda d: d.rounded_rectangle([px0, py0, px1, py1], 28 * S, fill=255), (255, 46, 76, 160), 18 * S)
dr.rounded_rectangle([px0, py0, px1, py1], 28 * S, fill=RED)
dr.ellipse([px0 + 26 * S, (py0 + py1) / 2 - 9 * S, px0 + 44 * S, (py0 + py1) / 2 + 9 * S], fill=WHITE)
ImageDraw.Draw(bg).text((W / 2 + 14 * S, (py0 + py1) / 2), 'AO VIVO', font=F(BLK, 40), fill=WHITE, anchor='mm')
text((W / 2, 330 * S), 'AGORA NA LIVE', F(BLK, 112), WHITE, gr=16)
spaced((W / 2, 410 * S), '2 JOGOS HOJE · ULISSES TV', F(CB, 34), SOFT, 6)

def card(y0, hora, comp, ta, tb, la, lb, accent):
    x0, x1, y1 = 60 * S, W - 60 * S, (y0 + 380) * S; y0s = y0 * S
    glow(lambda d: d.rounded_rectangle([x0, y0s, x1, y1], 30 * S, fill=255), accent[:3] + (70,), 22 * S)
    pnl = Image.new('RGBA', (x1 - x0, y1 - y0s)); a = np.zeros((pnl.height, pnl.width, 4), np.uint8); k = np.linspace(0, 1, pnl.height)[:, None]
    for j, (t0, t1) in enumerate([(24, 10), (22, 12), (44, 26)]): a[..., j] = (t0 * (1 - k) + t1 * k).astype(np.uint8)
    a[..., 3] = 235; pnl = Image.fromarray(a); mk = Image.new('L', pnl.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, pnl.width - 1, pnl.height - 1], 30 * S, fill=235); pnl.putalpha(mk)
    bg.alpha_composite(pnl, (x0, y0s)); dr.rounded_rectangle([x0, y0s, x1, y1], 30 * S, outline=accent, width=3 * S)
    # faixa do horário
    dr.rounded_rectangle([W / 2 - 110 * S, y0s - 30 * S, W / 2 + 110 * S, y0s + 30 * S], 30 * S, fill=accent)
    ImageDraw.Draw(bg).text((W / 2, y0s), hora, font=F(BLK, 48), fill=(12, 10, 20, 255), anchor='mm')
    spaced((W / 2, y0s + 66 * S), comp, F(CB, 30), accent, 5)
    for (lg, nm, cx) in [(la, ta, 255), (lb, tb, 825)]:
        im = fit(load(A + lg + '.png'), 190 * S, 190 * S)
        bg.alpha_composite(im, (int(cx * S - im.width / 2), int(y0s + 100 * S + (190 * S - im.height) / 2)))
        text((cx * S, y0s + 330 * S), nm, F(XB, 40), WHITE, gr=8)
    text((W / 2, y0s + 196 * S), 'X', F(BLK, 96), accent, gr=10)

card(470, '22H40', 'DIVISION SEMI-PRO', 'VIBE ESPORTS', 'CLUBE ARMENIO', 'vibe', 'armenio', (255, 46, 76, 255))
# y 880–1020 livre para a figurinha de link
text((W / 2, 1048 * S), 'TOQUE NO LINK ACIMA E ASSISTA', F(BB, 25), SOFT, shadow=120, gr=8)
card(1110, '23H10', 'GLOBAL SERIES · GRUPO A', 'DEATH ES', 'VASCO ESPORTS', 'death', 'vasco', GOLD)
text((W / 2, 1585 * S), 'Narração ao vivo · @ulissescostatv', F(BS, 28), SOFT, shadow=130, gr=8)

out = sys.argv[2]
bg.convert('RGB').save(out + '-2160x3840.jpg', quality=93)
bg.convert('RGB').resize((1080, 1920), Image.LANCZOS).save(out + '-1080x1920.jpg', quality=93)
print('ok')
