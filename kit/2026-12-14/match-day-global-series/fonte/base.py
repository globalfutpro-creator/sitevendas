# Match Day Global Series 14/12 · base comum (Lia)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
D = '/tmp/claude-0/-home-claude/5cc14160-6855-535c-b1a1-44441fb9d471/scratchpad/md/'
A, FD = D + 'a/', D + 'f/'
BCB = FD + 'BarlowCondensed-BlackItalic.ttf'
BCX = FD + 'BarlowCondensed-ExtraBoldItalic.ttf'
BB = FD + 'Barlow-Bold.ttf'; BSB = FD + 'Barlow-SemiBold.ttf'; BXB = FD + 'Barlow-ExtraBold.ttf'
GOLD = (244, 196, 78, 255); GOLD2 = (255, 228, 150, 255); WHITE = (255, 255, 255, 255)
NAVY = (8, 12, 34, 255); VIO = (124, 82, 255, 255); SOFT = (196, 204, 236, 255); RED = (235, 40, 60, 255)

def F(p, s): return ImageFont.truetype(p, s)
def load(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def fit(im, box):
    k = min(box[0] / im.width, box[1] / im.height)
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)

TOPO = load(A + 'topo.png'); FC = load(A + 'fc27.png'); TROF = load(A + 'trophy.webp')
LOGO = {k: load(A + k + '.png') for k in ['death', 'vasco', 'nexus', 'eleven']}
JOGOS = [
    dict(h='23h10', a='DEATH ES', b='VASCO ESPORTS', la='death', lb='vasco', fa='DEATH ES', fb='VASCO ESPORTS',
         grupo='GRUPO A', rod='FASE DE GRUPOS', tag='ESTREIA DA GLOBAL SERIES'),
    dict(h='23h40', a='NEXUS SAF', b='ELEVEN STARS FP', la='nexus', lb='eleven', fa='NEXUS SAF', fb='ELEVEN STARS FP',
         grupo='GRUPO B', rod='FASE DE GRUPOS', tag='GRUPO B EM CAMPO'),
]

def fundo(W, H, t=0.0, seed=7):
    """Fundo 'Órbita de ouro': azul-meia-noite, anéis orbitais dourados/violeta (do globo do troféu),
    feixes de refletor do topo, malha fina. t (0..1) move os anéis para o loop animado."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = x / W, y / H
    base = np.zeros((H, W, 3), np.float32)
    # gradiente meia-noite -> azul profundo
    c1 = np.array([5, 8, 24]); c2 = np.array([12, 26, 78]); c3 = np.array([46, 22, 96])
    g = np.clip(1 - ny, 0, 1)[..., None]
    base = c1 * (1 - g) + c2 * g
    base += (c3 - c2) * np.exp(-((nx - 0.78) ** 2 / 0.08 + (ny - 0.55) ** 2 / 0.12))[..., None] * 0.9
    # anéis orbitais (elipses inclinadas) centrados à direita
    cx, cy = 0.66 * W, 0.52 * H
    R = max(W, H)
    for i, (rx, ry, ang, col, wid, inten) in enumerate([
        (0.62, 0.20, -16, (255, 196, 80), 0.0022, 1.0),
        (0.50, 0.30, 24, (140, 96, 255), 0.0020, 0.85),
        (0.78, 0.14, 6, (255, 220, 140), 0.0014, 0.6),
        (0.40, 0.16, -38, (110, 150, 255), 0.0016, 0.55)]):
        a = math.radians(ang + 8 * math.sin(2 * math.pi * (t + i * 0.25)))
        dx, dy = (x - cx) / R, (y - cy) / R
        u = dx * math.cos(a) + dy * math.sin(a); v = -dx * math.sin(a) + dy * math.cos(a)
        r = np.sqrt((u / rx) ** 2 + (v / ry) ** 2)
        d = np.abs(r - 1)
        line = np.exp(-(d / wid) ** 2) * 1.5 + np.exp(-(d / (wid * 8)) ** 2) * 0.45
        # brilho que corre no anel
        th = np.arctan2(v / ry, u / rx)
        run = 0.35 + 0.65 * (0.5 + 0.5 * np.cos(th - 2 * math.pi * t - i * 1.7)) ** 6
        base += np.array(col)[None, None, :] * (line * run * inten)[..., None]
    # núcleo de luz dourada no centro das órbitas + brilho de palco embaixo
    base += np.array([255, 170, 60]) * (np.exp(-(((x - cx) / W) ** 2 / 0.02 + ((y - cy) / H) ** 2 / 0.05)) * 0.30)[..., None]
    base += np.array([120, 80, 255]) * (np.exp(-((ny - 1.02) ** 2) / 0.012) * 0.30)[..., None]
    # feixes de refletor do topo
    for bx, ang, inten in [(0.18, 14, 0.16), (0.46, -6, 0.12), (0.86, -18, 0.15)]:
        a = math.radians(ang)
        px = (x - bx * W) * math.cos(a) - (y + 0.05 * H) * math.sin(a)
        wv = 0.02 * W + 0.18 * y
        beam = np.exp(-(px / wv) ** 2) * np.clip(1 - ny * 1.15, 0, 1)
        base += np.array([150, 170, 255]) * (beam * inten)[..., None]
    # malha fina diagonal
    grid = ((np.mod(x + y, 64 * W / 3840) < 1.2 * W / 3840) | (np.mod(x - y, 64 * W / 3840) < 1.2 * W / 3840))
    base += grid[..., None] * 6
    # grão leve + vinheta
    rng = np.random.default_rng(seed)
    base += rng.normal(0, 2.2, (H, W, 1))
    vig = 1 - 0.55 * (((nx - 0.5) ** 2) * 1.6 + ((ny - 0.5) ** 2) * 1.6)
    base *= np.clip(vig, 0.35, 1)[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

def glow(bg, draw_fn, color, r):
    m = Image.new('L', bg.size, 0); draw_fn(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(r))
    g = Image.new('RGBA', bg.size, color); g.putalpha(m.point(lambda p: p * color[3] // 255))
    bg.alpha_composite(g)

def text(bg, xy, s, font, fill, anchor='la', shadow=170, gr=16, sp=0):
    if sp:
        return spaced(bg, xy, s, font, fill, anchor, sp, shadow, gr)
    if shadow:
        glow(bg, lambda d: d.text(xy, s, font=font, fill=255, anchor=anchor), (0, 0, 0, shadow), gr)
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)

def tw(s, font, sp=0):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    return d.textlength(s, font=font) + sp * (len(s) - 1)

def spaced(bg, xy, s, font, fill, anchor, sp, shadow=0, gr=10):
    w = tw(s, font, sp); x, y = xy
    if anchor[0] == 'm': x -= w / 2
    elif anchor[0] == 'r': x -= w
    va = 'l' + anchor[1]
    def dr(d, f):
        cx = x
        for c in s:
            d.text((cx, y), c, font=font, fill=f, anchor=va); cx += d.textlength(c, font=font) + sp
    if shadow: glow(bg, lambda d: dr(d, 255), (0, 0, 0, shadow), gr)
    dr(ImageDraw.Draw(bg), fill)

def gold_text(bg, xy, s, font, anchor='la', top=(255, 236, 170), bot=(230, 160, 40), glow_c=(255, 170, 60, 110), gr=30):
    m = Image.new('L', bg.size, 0); ImageDraw.Draw(m).text(xy, s, font=font, fill=255, anchor=anchor)
    bb = m.getbbox()
    if glow_c:
        g = Image.new('RGBA', bg.size, glow_c); g.putalpha(m.filter(ImageFilter.GaussianBlur(gr)).point(lambda p: p * glow_c[3] // 255)); bg.alpha_composite(g)
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 150)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(8)).point(lambda p: p * 150 // 255))
    bg.alpha_composite(sh, (0, 6))
    grad = np.zeros((bg.size[1], bg.size[0], 4), np.uint8)
    y0, y1 = bb[1], bb[3]
    k = np.clip((np.arange(bg.size[1]) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    for i in range(3): grad[..., i] = (top[i] * (1 - k) + bot[i] * k).astype(np.uint8)
    grad[..., 3] = np.array(m)
    bg.alpha_composite(Image.fromarray(grad))

def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def pill(bg, cx, cy, s, font, fg, bgc, padx=40, h=None, sp=0, outline=None):
    h = h or int(font.size * 1.85); w = tw(s, font, sp) + 2 * padx
    d = ImageDraw.Draw(bg)
    rrect(d, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=bgc, outline=outline, width=4 if outline else 0)
    spaced(bg, (cx, cy), s, font, fg, 'mm', sp) if sp else d.text((cx, cy), s, font=font, fill=fg, anchor='mm')
    return w

def logo_glow(bg, im, xy, col=(255, 200, 90, 90), r=26):
    p = r * 3
    big = Image.new('L', (im.width + 2 * p, im.height + 2 * p), 0); big.paste(im.split()[3], (p, p))
    a = big.filter(ImageFilter.GaussianBlur(r))
    g = Image.new('RGBA', big.size, col); g.putalpha(a.point(lambda q: q * col[3] // 255))
    pad = Image.new('RGBA', bg.size, (0, 0, 0, 0)); pad.alpha_composite(g, (max(0, xy[0] - p), max(0, xy[1] - p)), (max(0, p - xy[0]), max(0, p - xy[1])))
    bg.alpha_composite(pad); bg.alpha_composite(im, xy)
