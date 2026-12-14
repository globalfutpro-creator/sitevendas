import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1]
W, H, FPS = 1080, 1920, 30
T = 25.0
N = int(T * FPS)
BLK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
F = lambda p, s: ImageFont.truetype(p, s)

def logo(k, s):
    im = Image.open(f'{D}/logos/{k}.png').convert('RGBA')
    bb = im.getbbox(); im = im.crop(bb)
    r = s / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

TOPO = Image.open(f'{D}/topo.png').convert('RGBA').resize((W, H), Image.LANCZOS)
FC = Image.open(f'{D}/fc27.png').convert('RGBA'); FC = FC.resize((220, int(220 * FC.height / FC.width)), Image.LANCZOS)

GROUPS = [
    ('A', (255, 196, 60), [('death', 'Death es'), ('mvl', 'MVL ES'), ('maquina', 'Maquina eSports'), ('vasco', 'Vasco Esports')]),
    ('B', (40, 220, 255), [('eleven', 'Eleven Stars FP'), ('morro', 'MORRO ALTO FC'), ('nexus', 'NEXUS SAF'), ('skull', 'Skullptor')]),
    ('C', (255, 70, 190), [('kves', 'KV ES'), ('kvv', 'KV VARZELONA'), ('onze', 'Onze21'), ('spart', 'SPARTACUS ES')]),
]
# cenas: (inicio, fim)
S_LOGO = (0.0, 2.0)
S_HOOK = (2.0, 4.4)
S_G = [(4.4, 8.4), (8.4, 12.4), (12.4, 16.4)]
S_MORTE = (16.4, 19.4)
S_JOGOS = (19.4, 23.2)
S_FIM = (23.2, 25.0)
CUTS = [2.0, 4.4, 8.4, 12.4, 16.4, 19.4, 23.2]
TROF = Image.open(f'{D}/trophy.webp').convert('RGBA'); TROF = TROF.crop(TROF.getbbox())
TROF = TROF.resize((int(TROF.width * 1000 / TROF.height), 1000), Image.LANCZOS)
EMO = Image.open(f'{D}/emoji_down.png').convert('RGBA').resize((92, 92), Image.LANCZOS)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0, min(1, x)); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def bg(t, col):
    # gradiente escuro com a cor do trecho + feixes diagonais em movimento
    base = Image.new('RGB', (W, H), (10, 6, 22))
    g = Image.linear_gradient('L').resize((W, H))
    tint = Image.new('RGB', (W, H), tuple(int(c * .35) for c in col))
    base = Image.composite(base, tint, g)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(6):
        x = ((i * 380 + t * 260) % (W + 1400)) - 700
        d.polygon([(x, 0), (x + 90, 0), (x - 900, H), (x - 990, H)], fill=col + (22,))
    # grade fina
    for y in range(0, H, 96):
        d.line([(0, y + int(t * 40) % 96), (W, y + int(t * 40) % 96)], fill=(255, 255, 255, 8))
    base = base.convert('RGBA'); base.alpha_composite(ov)
    # vinheta
    v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v)
    dv.ellipse([-300, -200, W + 300, H + 200], fill=255); v = v.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    return Image.composite(base, dark, v).convert('RGBA')

def glow_text(img, xy, s, font, fill, anchor='mm', glow=None, gr=18):
    if glow:
        m = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(m).text(xy, s, font=font, fill=glow, anchor=anchor)
        img.alpha_composite(m.filter(ImageFilter.GaussianBlur(gr)))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0], xy[1] + 6), s, font=font, fill=(0, 0, 0, 170), anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(img).text(xy, s, font=font, fill=fill, anchor=anchor)

def paste_c(img, im, cx, cy, sc=1.0, a=1.0):
    if sc <= 0.01 or a <= 0: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if a < 1:
        im = im.copy(); al = im.getchannel('A').point(lambda p: int(p * a)); im.putalpha(al)
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# camadas prontas
LG = {k: logo(k, 300) for _, _, tm in GROUPS for k, _n in tm}
LGs = {k: logo(k, 210) for k in ['death', 'vasco', 'nexus', 'eleven']}
CARD = {}
for g, col, tm in GROUPS:
    for k, n in tm:
        c = Image.new('RGBA', (470, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([6, 6, 464, 464], 36, fill=(18, 12, 36, 215), outline=col + (255,), width=5)
        gl = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse([95, 40, 375, 320], fill=col + (90,))
        c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(50)))
        l = LG[k]; c.alpha_composite(l, ((470 - l.width) // 2, 40 + (300 - l.height) // 2))
        f = F(XB, 40 if len(n) <= 12 else 34)
        ImageDraw.Draw(c).text((235, 410), n, font=f, fill=(255, 255, 255), anchor='mm')
        CARD[k] = c

def frame(i):
    t = i / FPS
    if t < S_LOGO[1]:
        col = (170, 90, 255); img = bg(t, col); lt = t
        # halo dourado atrás da logo
        p = ease(lt / .5)
        halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        r = int(260 + 160 * p + 30 * math.sin(lt * 6))
        ImageDraw.Draw(halo).ellipse([W // 2 - r, 840 - r, W // 2 + r, 840 + r], fill=(255, 190, 60, int(120 * p)))
        img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(120)))
        # raios girando
        ray = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ray)
        for k in range(12):
            an = lt * .6 + k * math.pi / 6
            dr.polygon([(W // 2, 820), (W // 2 + 1400 * math.cos(an - .05), 820 + 1400 * math.sin(an - .05)),
                        (W // 2 + 1400 * math.cos(an + .05), 820 + 1400 * math.sin(an + .05))], fill=(255, 220, 140, int(26 * p)))
        img.alpha_composite(ray.filter(ImageFilter.GaussianBlur(6)))
        sc = .55 + .45 * back(lt / .6); a = ease(lt / .3)
        tr = TROF
        # brilho diagonal passando na logo (0,7 a 1,3 s)
        sp = (lt - .7) / .6
        if 0 <= sp <= 1:
            tr = TROF.copy(); m = Image.new('L', tr.size, 0); x = int(-300 + sp * (tr.width + 600))
            ImageDraw.Draw(m).polygon([(x, 0), (x + 110, 0), (x - 290, tr.height), (x - 400, tr.height)], fill=200)
            m = m.filter(ImageFilter.GaussianBlur(18)); al = tr.getchannel('A')
            from PIL import ImageChops
            m = ImageChops.multiply(m, al)
            wl = Image.new('RGBA', tr.size, (255, 255, 240, 0)); wl.putalpha(m); tr.alpha_composite(wl)
        paste_c(img, tr, W // 2, 840, sc, a)
        b = ease((lt - .6) / .4)
        glow_text(img, (W // 2, 1480), 'GLOBAL SERIES', F(BLK, 104), (255, 214, 90, int(255 * b)), glow=(255, 150, 30, 255) if b > .5 else None, gr=26)
        glow_text(img, (W // 2, 1590), 'EA SPORTS FC 27 · CLUBS 11v11', F(SB, 40), (230, 220, 255, int(255 * b)))
    elif t < S_HOOK[1]:
        col = (170, 90, 255); lt = t - S_HOOK[0]; img = bg(t, col)
        a = ease(lt / .35); sc = 1.6 - .6 * ease(lt / .45)
        L = Image.new('RGBA', (W, 700), (0, 0, 0, 0))
        glow_text(L, (W // 2, 160), 'GLOBAL SERIES', F(BLK, 112), (255, 255, 255), glow=col + (255,), gr=26)
        glow_text(L, (W // 2, 330), 'OS GRUPOS', F(BLK, 150), (255, 214, 90), glow=(255, 160, 40, 255), gr=28)
        glow_text(L, (W // 2, 490), 'ESTÃO DEFINIDOS', F(BLK, 104), (255, 255, 255), glow=col + (255,), gr=22)
        paste_c(img, L, W // 2, 900, sc, a)
        b = ease((lt - .9) / .4)
        paste_c(img, FC, W // 2, 1330, 1, b)
        glow_text(img, (W // 2, 1450), 'EA SPORTS FC 27 · CLUBS 11v11', F(SB, 40), (220, 210, 255, int(255 * b)))
        # 3 letras pulsando
        for j, (g, gc, _) in enumerate(GROUPS):
            p = ease((lt - 1.2 - j * .15) / .3)
            if p > 0:
                pill = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
                d.rounded_rectangle([4, 4, 166, 166], 30, fill=(15, 10, 30, 230), outline=gc + (255,), width=6)
                d.text((85, 88), g, font=F(BLK, 110), fill=gc, anchor='mm')
                paste_c(img, pill, W // 2 + (j - 1) * 230, 1640, back(p), p)
    elif t < S_G[-1][1]:
        gi = [k for k, (a0, a1) in enumerate(S_G) if a0 <= t < a1][0]
        g, col, tm = GROUPS[gi]; lt = t - S_G[gi][0]
        img = bg(t, col)
        # letra gigante de fundo
        big = Image.new('RGBA', (W, 900), (0, 0, 0, 0))
        ImageDraw.Draw(big).text((W // 2, 450), g, font=F(BLK, 820), fill=col + (34,), anchor='mm')
        paste_c(img, big, W // 2 + int((lt - 2) * -30), 1000)
        a = ease(lt / .3); x = int((1 - ease(lt / .35)) * -500)
        glow_text(img, (W // 2 + x, 330), 'GRUPO', F(BLK, 90), (255, 255, 255, int(255 * a)))
        glow_text(img, (W // 2 - x, 470), g, F(BLK, 210), col + (int(255 * a),), glow=col + (255,), gr=30)
        pos = [(285, 900), (795, 900), (285, 1410), (795, 1410)]
        for j, (k, n) in enumerate(tm):
            p = (lt - .35 - j * .22) / .38
            if p > 0:
                paste_c(img, CARD[k], pos[j][0], pos[j][1] + int((1 - ease(p)) * 160), .55 + .45 * back(p), ease(p))
        if lt > 3.2:
            pass
        glow_text(img, (W // 2, 1770), 'GLOBAL SERIES · FC 27', F(XB, 40), (230, 225, 255, int(230 * ease((lt - 1.4) / .4))))
    elif t < S_MORTE[1]:
        col = (230, 30, 50); lt = t - S_MORTE[0]; img = bg(t, col)
        a = ease(lt / .3); x = int((1 - ease(lt / .35)) * -500)
        glow_text(img, (W // 2 + x, 370), 'NA SUA OPINIÃO,', F(XB, 70), (255, 255, 255, int(255 * a)))
        glow_text(img, (W // 2 - x, 500), 'QUAL É O', F(BLK, 120), (255, 255, 255, int(255 * a)), glow=col + (255,), gr=22)
        pz = 1 + .04 * math.sin(lt * 7)
        L = Image.new('RGBA', (W, 220), (0, 0, 0, 0))
        glow_text(L, (W // 2, 110), 'GRUPO DA MORTE?', F(BLK, 98), (255, 60, 70), glow=(255, 0, 30, 255), gr=30)
        paste_c(L if False else img, L, W // 2, 650, pz * (1.12 - .12 * ease(lt / .4)), a)
        for j, (g, gc, _) in enumerate(GROUPS):
            p = (lt - .45 - j * .18) / .35
            if p <= 0: continue
            c = Image.new('RGBA', (310, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
            d.rounded_rectangle([6, 6, 304, 514], 36, fill=(18, 10, 26, 225), outline=gc + (255,), width=6)
            gl = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse([40, 170, 270, 440], fill=gc + (110,))
            c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(45)))
            d.text((155, 72), 'GRUPO', font=F(XB, 40), fill=(255, 255, 255), anchor='mm')
            d.text((155, 150), g, font=F(BLK, 110), fill=gc, anchor='mm')
            q = Image.new('RGBA', c.size, (0, 0, 0, 0))
            glow_text(q, (155, 360), '?', F(BLK, 250), (255, 255, 255), glow=gc + (255,), gr=24)
            qs = 1 + .08 * math.sin(lt * 8 + j * 1.3)
            paste_c(c, q, 155, 260, qs)
            paste_c(img, c, W // 2 + (j - 1) * 340, 1140 + int((1 - ease(p)) * 200), .6 + .4 * back(p), ease(p))
        b = ease((lt - 1.1) / .35)
        if b > 0:
            pill = Image.new('RGBA', (620, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
            d.rounded_rectangle([4, 4, 616, 136], 70, fill=(255, 255, 255))
            d.text((265, 72), 'Comenta aqui', font=F(BLK, 62), fill=(20, 10, 30), anchor='mm')
            pill.alpha_composite(EMO, (500, 24))
            paste_c(img, pill, W // 2, 1600 + int(8 * math.sin(lt * 6)), .7 + .3 * back(b), b)
    elif t < S_JOGOS[1]:
        col = (255, 196, 60); lt = t - S_JOGOS[0]; img = bg(t, col)
        a = ease(lt / .3)
        glow_text(img, (W // 2, 300), 'HOJE', F(BLK, 170), (255, 214, 90, int(255 * a)), glow=(255, 150, 30, 255), gr=28)
        glow_text(img, (W // 2, 440), 'AO VIVO NA ULISSES TV', F(BLK, 66), (255, 255, 255, int(255 * a)))
        for j, (hh, k1, n1, k2, n2, gc) in enumerate([('23h10', 'death', 'Death es', 'vasco', 'Vasco Esports', (255, 196, 60)),
                                                     ('23h40', 'nexus', 'NEXUS SAF', 'eleven', 'Eleven Stars FP', (40, 220, 255))]):
            p = ease((lt - .4 - j * .5) / .4); y = 820 + j * 560
            if p <= 0: continue
            card = Image.new('RGBA', (980, 500), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
            d.rounded_rectangle([5, 5, 975, 495], 40, fill=(16, 10, 32, 225), outline=gc + (255,), width=5)
            d.rounded_rectangle([340, 22, 640, 102], 40, fill=gc)
            d.text((490, 63), hh, font=F(BLK, 56), fill=(16, 10, 32), anchor='mm')
            l1, l2 = LGs[k1], LGs[k2]
            card.alpha_composite(l1, (200 - l1.width // 2, 245 - l1.height // 2))
            card.alpha_composite(l2, (780 - l2.width // 2, 245 - l2.height // 2))
            d.text((490, 250), 'X', font=F(BLK, 110), fill=gc, anchor='mm')
            d.text((200, 425), n1, font=F(XB, 40), fill=(255, 255, 255), anchor='mm')
            d.text((780, 425), n2, font=F(XB, 40), fill=(255, 255, 255), anchor='mm')
            paste_c(img, card, W // 2 + int((1 - p) * (700 if j else -700)), y, 1, p)
    else:
        col = (170, 90, 255); lt = t - S_FIM[0]; img = bg(t, col)
        sc = 1.25 - .25 * ease(lt / .4); a = ease(lt / .25)
        L = Image.new('RGBA', (W, 400), (0, 0, 0, 0))
        glow_text(L, (W // 2, 200), 'VEM PRA GLOBAL', F(BLK, 96), (255, 214, 90), glow=(255, 150, 30, 255), gr=30)
        paste_c(img, L, W // 2, 900, sc, a)
        b = ease((lt - .3) / .4)
        glow_text(img, (W // 2, 1180), 'Realização Global Pro Esports', F(SB, 44), (255, 255, 255, int(255 * b)))
        glow_text(img, (W // 2, 1245), 'Apoio Ulisses TV', F(SB, 44), (255, 255, 255, int(255 * b)))
        glow_text(img, (W // 2, 720), 'GLOBAL SERIES · FC 27', F(XB, 48), (220, 210, 255, int(255 * b)))
        paste_c(img, FC, W // 2, 1420, 1, b)
    img.alpha_composite(TOPO)
    # flash/brilho nos cortes
    for c in CUTS:
        dt = t - c
        if -0.05 <= dt < 0.22:
            k = max(0, 1 - abs(dt) / 0.22)
            fl = Image.new('RGBA', (W, H), (255, 255, 255, int(235 * k ** 1.5)))
            img.alpha_composite(fl)
            # faixa de brilho diagonal
            sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); x = int(-400 + (dt + .05) / .27 * (W + 800))
            ImageDraw.Draw(sh).polygon([(x, 0), (x + 160, 0), (x - 440, H), (x - 600, H)], fill=(255, 255, 255, 140))
            img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
    return img.convert('RGB')

if __name__ == '__main__':
    out = sys.argv[2]
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','):
            frame(int(float(s) * FPS)).save(f'{D}/q_{s}.jpg', quality=88)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-maxrate', '14M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
