from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H = 2160, 2700
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
GOLD = (244, 197, 66, 255); WHITE = (255, 255, 255, 255)

def load(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def fit(im, w=None, h=None):
    if w: return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

TOP = fit(load('05-topo-global-ulisses-4k.png'), w=680)
FC = fit(load('selo-fc27.png'), w=300)
TROF = load('trofeu-division-pro-glow.png')
MAQ = load('escudo-maquina-original-512.png')
MDB = load('escudo-mdb-original-512.png')
BRX = load('the-bronx-es-hd.png')

def header(bg):
    bg.alpha_composite(TOP, (1080 - TOP.width // 2, 120))
    bg.alpha_composite(FC, (2160 - 120 - FC.width, 172))

def text(bg, xy, s, font, fill, anchor='la', glow=(0, 0, 0, 210), gr=22):
    if glow:
        g = Image.new('RGBA', bg.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).text(xy, s, font=font, fill=glow, anchor=anchor)
        bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(gr)))
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)

def shadow_paste(bg, im, xy, a=160, r=30):
    sh = Image.new('RGBA', (im.width + 2 * r * 2, im.height + 2 * r * 2), (0, 0, 0, 0))
    sh.paste((0, 0, 0, a), (r * 2, r * 2), im.split()[3])
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r)), (xy[0] - r * 2, xy[1] - r * 2 + 10))
    bg.alpha_composite(im, xy)

def gold_title(bg, s, size, cy, anchor_x=1080):
    f = ImageFont.truetype(ANTON, size)
    d = ImageDraw.Draw(bg); bb = d.textbbox((anchor_x, cy), s, font=f, anchor='mm')
    mask = Image.new('L', bg.size, 0); ImageDraw.Draw(mask).text((anchor_x, cy), s, font=f, fill=255, anchor='mm')
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 220), (0, 0), mask)
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(28)))
    gl = Image.new('RGBA', bg.size, (0, 0, 0, 0)); gl.paste((255, 170, 40, 110), (0, 0), mask)
    bg.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
    grad = np.zeros((bg.height, bg.width, 4), np.uint8)
    y0, y1 = bb[1], bb[3]
    for y in range(max(0, y0), min(bg.height, y1 + 1)):
        t = (y - y0) / max(1, y1 - y0)
        grad[y, :, :3] = (np.array([255, 236, 150]) * (1 - t) + np.array([243, 170, 28]) * t).astype(np.uint8)
    grad[..., 3] = np.asarray(mask)
    bg.alpha_composite(Image.fromarray(grad))

def save(bg, name):
    out = bg.convert('RGB')
    out.save(f'{name}-2160x2700.jpg', quality=93)
    out.resize((1080, 1350), Image.LANCZOS).save(f'{name}-1080x1350.jpg', quality=92)

# ================= LÂMINA 2 · CAMINHO DO TÍTULO =================
bg = Image.open('fundo-l2.png').convert('RGBA'); header(bg)
text(bg, (1080, 405), 'DIVISION PRO · FC 27 CLUBS', ImageFont.truetype(IXB, 58), GOLD, 'mm')
text(bg, (1080, 560), 'O CAMINHO DO TÍTULO', ImageFont.truetype(ANTON, 200), WHITE, 'mm', gr=30)
cards = [('FASE DE LIGA', 'liga'), ('QUARTAS DE FINAL', 'quartas'), ('SEMIFINAL', 'semi'), ('GRANDE FINAL', 'final')]
cx0, cw, ch, gap, cy0 = 110, 1380, 290, 70, 760
mq = fit(MAQ, h=190)
fbig = ImageFont.truetype(ANTON, 150); fmid = ImageFont.truetype(ANTON, 100); flab = ImageFont.truetype(IXB, 40); fsm = ImageFont.truetype(ISB, 34)
centers_y = []
for i, (lab, kind) in enumerate(cards):
    y = cy0 + i * (ch + gap)
    panel = Image.new('RGBA', bg.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle([cx0, y, cx0 + cw, y + ch], radius=26, fill=(10, 6, 8, 200), outline=(244, 197, 66, 230), width=4)
    bg.alpha_composite(panel)
    text(bg, (cx0 + 44, y + 28), lab, flab, GOLD, glow=None)
    shadow_paste(bg, mq, (cx0 + 40, y + 80))
    mid = y + 80 + 95
    if kind == 'liga':
        text(bg, (cx0 + 280, mid), '4º LUGAR', fbig, WHITE, 'lm', glow=None)
        text(bg, (cx0 + cw - 50, mid), '42 PONTOS', fmid, GOLD, 'rm', glow=None)
    elif kind == 'quartas':
        text(bg, (cx0 + 420, mid), '0 × 0', fbig, WHITE, 'mm', glow=None)
        text(bg, (cx0 + 420, y + ch - 22), 'Ida 0×0 · Volta 0×0', fsm, (210, 210, 215, 255), 'mb', glow=None)
        shadow_paste(bg, fit(BRX, h=190), (cx0 + 620, y + 80))
        text(bg, (cx0 + cw - 50, mid), 'NOS PÊNALTIS', fmid, GOLD, 'rm', glow=None)
    elif kind == 'semi':
        text(bg, (cx0 + 280, mid), 'VAGA NA FINAL', fbig, WHITE, 'lm', glow=None)
    else:
        text(bg, (cx0 + 420, mid), '×', fbig, WHITE, 'mm', glow=None)
        shadow_paste(bg, fit(MDB, h=190), (cx0 + 540, y + 80))
        text(bg, (cx0 + cw - 50, mid), 'CAMPEÃ', fmid, GOLD, 'rm', glow=None)
    centers_y.append(y + ch // 2)
# chave ligando ao troféu
d = ImageDraw.Draw(bg); xl = cx0 + cw; xv = xl + 90
for cyv in centers_y:
    d.line([(xl, cyv), (xv, cyv)], fill=GOLD, width=6); d.ellipse([xv - 12, cyv - 12, xv + 12, cyv + 12], fill=GOLD)
d.line([(xv, centers_y[0]), (xv, centers_y[-1])], fill=GOLD, width=6)
tr = fit(TROF, h=700); tx = 1810 - tr.width // 2; ty = centers_y[-1] - 520
d.line([(xv, centers_y[-1]), (tx + 40, centers_y[-1])], fill=GOLD, width=6)
shadow_paste(bg, tr, (tx, ty))
text(bg, (1810, ty + tr.height + 70), 'TÍTULO', ImageFont.truetype(ANTON, 110), GOLD, 'mm')
text(bg, (1080, 2440), 'MÁQUINA ESPORTS · CAMPEÃ DA DIVISION PRO', ImageFont.truetype(ANTON, 96), WHITE, 'mm')
text(bg, (1080, 2545), 'Dados oficiais · globalproesports.com', ImageFont.truetype(ISB, 38), (200, 200, 205, 255), 'mm')
save(bg, '02-chaveamento-maquina-campea')

# ================= LÂMINA 3 · CERIMÔNIA =================
bg = Image.open('fundo-l3.png').convert('RGBA')
cap = Image.open('C03-capitao-B-trofeu-levantado.png').convert('RGBA')
grp = Image.open('C02-grupo-costas-B-bracos-para-cima.png').convert('RGBA')
OFF = -330
bg.alpha_composite(cap, (0, OFF)); bg.alpha_composite(grp, (0, OFF))
let = fit(load('C06-lettering-campea.png'), w=1360)
bg.alpha_composite(let, (1080 - let.width // 2, 300))
header(bg)
save(bg, '03-cerimonia-maquina-campea')

# ================= LÂMINA 4 · FECHO =================
bg = Image.open('fundo-l4.png').convert('RGBA'); header(bg)
hal = Image.open('03-escudo-halo-4k.png'); side = 1686
crop = hal.crop((1080 - side // 2, 1380 - side // 2, 1080 + side // 2, 1380 + side // 2))
yy, xx = np.mgrid[0:side, 0:side]; r = np.sqrt((xx - side / 2) ** 2 + (yy - side / 2) ** 2) / (side / 2)
a = np.asarray(crop).copy(); a[..., 3] = (a[..., 3] * np.clip((1 - r) / 0.12, 0, 1)).astype(np.uint8)
s2 = int(side * 0.58); crop = Image.fromarray(a).resize((s2, s2), Image.LANCZOS)
bg.alpha_composite(crop, (760 - s2 // 2, 900 - s2 // 2))
tr = fit(TROF, h=800); shadow_paste(bg, tr, (1420 - tr.width // 2, 520))
text(bg, (1080, 1560), 'MÁQUINA ESPORTS', ImageFont.truetype(ANTON, 200), WHITE, 'mm', gr=30)
gold_title(bg, 'CAMPEÃ DA DIVISION PRO', 120, 1750)
text(bg, (1080, 1880), 'FC 27 CLUBS · GRANDE FINAL 10/12/2026', ImageFont.truetype(IB, 50), (235, 235, 240, 255), 'mm')
ImageDraw.Draw(bg).rounded_rectangle([1080 - 260, 1975, 1080 + 260, 1981], radius=3, fill=GOLD)
text(bg, (1080, 2110), 'VEM PRA GLOBAL', ImageFont.truetype(ANTON, 140), WHITE, 'mm', gr=26)
text(bg, (1080, 2240), 'globalproesports.com', ImageFont.truetype(IXB, 60), GOLD, 'mm')
text(bg, (1080, 2520), 'Realização Global Pro Esports  |  Apoio Ulisses TV', ImageFont.truetype(IB, 44), (225, 225, 230, 255), 'mm')
save(bg, '04-fecho-maquina-campea')
print('ok')
