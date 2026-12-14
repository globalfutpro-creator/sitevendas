# Reels GRUPOS DA GLOBAL SERIES v3 · Vini · abertura "cerimonia de final" (0-7,5 s) + v2 a partir do Grupo A
import math, random, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.argv = [sys.argv[0], sys.argv[1]] + sys.argv[2:]
D = sys.argv[1]
import render_v2 as V  # usa D = argv[1]

W, H, FPS = 1080, 1920, 30
OPEN = 7.5                  # abertura
V2_FROM = 4.4               # v2 continua do Grupo A
T = OPEN + (25.0 - V2_FROM)  # 28,1 s
N = int(round(T * FPS))
WW, WH = 2160, 3840          # mundo (estadio)
rnd = random.Random(27)

# ---------- mundo: ceu + arquibancada + campo (fundo, vai ficar levemente desfocado = profundidade) ----------
def build_world():
    im = Image.new('RGBA', (WW, WH), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    # ceu: azul noite -> violeta no horizonte
    for y in range(0, 1500):
        k = y / 1500
        c = (int(4 + 26 * k), int(6 + 8 * k), int(20 + 48 * k))
        d.line([(0, y), (WW, y)], fill=c + (255,))
    for _ in range(260):  # estrelas
        x, y = rnd.randrange(WW), rnd.randrange(0, 1100); a = rnd.randrange(60, 200)
        d.point((x, y), fill=(255, 255, 255, a))
    # neblina de luz no horizonte
    hz = Image.new('RGBA', (WW, WH), (0, 0, 0, 0))
    ImageDraw.Draw(hz).ellipse([-400, 1050, WW + 400, 1900], fill=(120, 70, 200, 120))
    im.alpha_composite(hz.filter(ImageFilter.GaussianBlur(160)))
    # arquibancada (anel com borda superior em arco)
    st = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.ellipse([-900, 1180, WW + 900, 3300], fill=(14, 10, 26, 255))
    ds.rectangle([0, 2240, WW, WH], fill=(0, 0, 0, 0))
    # faixas de anel (setores)
    for r, col in [(0, (40, 26, 70)), (180, (24, 16, 44)), (360, (32, 22, 58))]:
        ds.arc([-900 + r // 3, 1180 + r, WW + 900 - r // 3, 3300 - r // 4], 180, 360, fill=col + (255,), width=6)
    im.alpha_composite(st)
    # anel de LED no topo da arquibancada (dourado/violeta)
    led = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); dl = ImageDraw.Draw(led)
    dl.arc([-900, 1180, WW + 900, 3300], 196, 344, fill=(255, 196, 80, 255), width=10)
    dl.arc([-860, 1260, WW + 860, 3220], 196, 344, fill=(150, 90, 255, 255), width=6)
    im.alpha_composite(led.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(led)
    # torcida: pontinhos (celulares/flashes)
    cr = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); dc = ImageDraw.Draw(cr)
    for _ in range(26000):
        x = rnd.uniform(0, WW); y = rnd.uniform(1300, 2230)
        # dentro da elipse
        ex = (x - WW / 2) / (WW / 2 + 900); ey = (y - 2240) / 1060
        if ex * ex + ey * ey > .97: continue
        c = rnd.choice([(255, 220, 150), (255, 255, 255), (170, 120, 255), (255, 180, 80), (90, 70, 140), (60, 50, 100)])
        a = rnd.randrange(60, 220); s = rnd.choice([1, 1, 2, 2, 3])
        dc.ellipse([x, y, x + s, y + s], fill=c + (a,))
    im.alpha_composite(cr)
    # campo em perspectiva
    pf = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); dp = ImageDraw.Draw(pf)
    dp.rectangle([0, 2230, WW, WH], fill=(10, 46, 26, 255))
    n = 14
    for i in range(n):  # faixas de grama
        y0 = 2230 + (WH - 2230) * ((i / n) ** 1.6); y1 = 2230 + (WH - 2230) * (((i + 1) / n) ** 1.6)
        if i % 2: dp.rectangle([0, y0, WW, y1], fill=(14, 58, 32, 255))
    dp.line([(0, 2232), (WW, 2232)], fill=(220, 230, 220, 90), width=4)
    im.alpha_composite(pf)
    # luz do campo (refletores)
    lg = Image.new('RGBA', (WW, WH), (0, 0, 0, 0))
    ImageDraw.Draw(lg).ellipse([300, 2300, WW - 300, 3500], fill=(255, 240, 200, 60))
    im.alpha_composite(lg.filter(ImageFilter.GaussianBlur(200)))
    # torres de refletor
    for x in (260, WW - 260):
        tw = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); dt = ImageDraw.Draw(tw)
        dt.rectangle([x - 150, 620, x + 150, 760], fill=(30, 30, 40, 255))
        for gx in range(5):
            for gy in range(2):
                cx, cy = x - 120 + gx * 60, 655 + gy * 60
                dt.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(255, 255, 240, 255))
        gl = tw.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(gl); im.alpha_composite(gl); im.alpha_composite(tw)
    return im.filter(ImageFilter.GaussianBlur(2))

# feixes de refletor (animados levemente)
def beams(t):
    b = Image.new('RGBA', (WW, WH), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    for x, s in ((260, 1), (WW - 260, -1)):
        for j in range(3):
            an = math.radians(62 + j * 9 + 3 * math.sin(t * .9 + j)) * s
            ex = x + s * abs(math.tan(an)) * 1700 if s > 0 else x - abs(math.tan(an)) * 1700
            d.polygon([(x - 40, 700), (x + 40, 700), (ex + 260, 2600), (ex - 260, 2600)], fill=(255, 245, 210, 16))
    return b.filter(ImageFilter.GaussianBlur(30))

# ---------- palco da premiacao em alta (regiao ampliada) ----------
SX0, SY0, SW, SH = 480, 1640, 1200, 1400   # regiao no mundo
SK = 3                                      # resolucao 3x
TROF = Image.open(f'{D}/trophy.webp').convert('RGBA'); TROF = TROF.crop(TROF.getbbox())
TR_H = 430                                   # altura do trofeu no mundo (bem menor que a v2)
TR_CX, TR_BASE = 1080, 2330                  # base do trofeu (topo do pedestal)
TR_CY = TR_BASE - TR_H / 2

def build_stage():
    im = Image.new('RGBA', (SW * SK, SH * SK), (0, 0, 0, 0))
    def P(x, y): return ((x - SX0) * SK, (y - SY0) * SK)
    d = ImageDraw.Draw(im)
    # plataforma (palco) com degraus
    for k, (w, y, c) in enumerate([(980, 2600, (20, 16, 34)), (860, 2560, (26, 20, 44)), (740, 2520, (34, 26, 56))]):
        d.rectangle([*P(TR_CX - w / 2, y), *P(TR_CX + w / 2, y + 60 + k * 0)], fill=c + (255,))
        d.line([P(TR_CX - w / 2, y), P(TR_CX + w / 2, y)], fill=(255, 200, 90, 255), width=2 * SK)
    d.rectangle([*P(TR_CX - 980 / 2, 2660), *P(TR_CX + 980 / 2, 2700)], fill=(14, 10, 24, 255))
    # arco de premiacao (trelica com LEDs)
    arc = Image.new('RGBA', im.size, (0, 0, 0, 0)); da = ImageDraw.Draw(arc)
    box_o = [*P(TR_CX - 470, 1760), *P(TR_CX + 470, 3280)]
    box_i = [*P(TR_CX - 410, 1830), *P(TR_CX + 410, 3210)]
    da.arc(box_o, 180, 360, fill=(46, 40, 62, 255), width=10 * SK)
    da.arc(box_i, 180, 360, fill=(46, 40, 62, 255), width=10 * SK)
    for x0 in (TR_CX - 470, TR_CX + 410):  # pernas
        da.rectangle([*P(x0, 2520), *P(x0 + 60, 2560)], fill=(46, 40, 62, 255))
        da.rectangle([*P(x0, 2520 - 0), *P(x0 + 10, 2520)], fill=(46, 40, 62, 255))
    # pernas verticais da trelica ate a base do arco (arco termina em y=2520)
    for x0 in (TR_CX - 470, TR_CX + 410):
        da.rectangle([*P(x0, 2520 - 2), *P(x0 + 60, 2560)], fill=(46, 40, 62, 255))
    # diagonais da trelica
    for k in range(34):
        a0 = math.pi + k * math.pi / 34; a1 = math.pi + (k + 1) * math.pi / 34
        def pt(a, rx, ry): return P(TR_CX + rx * math.cos(a), 2520 + ry * math.sin(a))
        da.line([pt(a0, 470, 760), pt(a1, 410, 690)], fill=(70, 62, 92, 255), width=3 * SK)
    im.alpha_composite(arc)
    # LEDs dourados no arco
    led = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(led)
    dl.arc([*P(TR_CX - 440, 1795), *P(TR_CX + 440, 3245)], 180, 360, fill=(255, 205, 100, 255), width=6 * SK)
    for k in range(41):
        a = math.pi + k * math.pi / 40; x, y = P(TR_CX + 440 * math.cos(a), 2520 + 725 * math.sin(a))
        dl.ellipse([x - 7 * SK, y - 7 * SK, x + 7 * SK, y + 7 * SK], fill=(255, 250, 225, 255))
    im.alpha_composite(led.filter(ImageFilter.GaussianBlur(14 * SK))); im.alpha_composite(led.filter(ImageFilter.GaussianBlur(5 * SK))); im.alpha_composite(led)
    # pedestal (coluna escura com filetes dourados)
    pw = 150
    d.polygon([P(TR_CX - pw / 2 - 30, 2520), P(TR_CX + pw / 2 + 30, 2520), P(TR_CX + pw / 2, 2470), P(TR_CX - pw / 2, 2470)], fill=(24, 20, 36, 255))
    d.rectangle([*P(TR_CX - pw / 2, TR_BASE + 20), *P(TR_CX + pw / 2, 2470)], fill=(20, 16, 30, 255))
    d.rectangle([*P(TR_CX - pw / 2 - 18, TR_BASE), *P(TR_CX + pw / 2 + 18, TR_BASE + 22)], fill=(36, 30, 52, 255))
    for yy in (TR_BASE, TR_BASE + 22, 2470):
        d.line([P(TR_CX - pw / 2 - 18, yy), P(TR_CX + pw / 2 + 18, yy)], fill=(255, 205, 100, 255), width=2 * SK)
    d.line([P(TR_CX - pw / 2, TR_BASE + 22), P(TR_CX - pw / 2, 2470)], fill=(255, 205, 100, 160), width=SK)
    d.line([P(TR_CX + pw / 2, TR_BASE + 22), P(TR_CX + pw / 2, 2470)], fill=(255, 205, 100, 160), width=SK)
    return im

WORLD = build_world()
STAGE = build_stage()

def spotlight_layer(t):
    # canhao de luz de cima no trofeu + halo
    L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx = TR_CX - SX0
    d.polygon([(cx - 40, 0), (cx + 40, 0), (cx + 230, TR_BASE - SY0 + 40), (cx - 230, TR_BASE - SY0 + 40)], fill=(255, 240, 200, 34))
    pul = .85 + .15 * math.sin(t * 2.2)
    d.ellipse([cx - 260, TR_CY - SY0 - 300, cx + 260, TR_CY - SY0 + 300], fill=(255, 190, 80, int(70 * pul)))
    d.ellipse([cx - 260, TR_BASE - SY0 + 150, cx + 260, TR_BASE - SY0 + 230], fill=(255, 230, 170, 60))
    return L.filter(ImageFilter.GaussianBlur(40))

# ---------- fogos (particulas) ----------
COLS = [(255, 205, 90), (255, 255, 240), (170, 110, 255), (60, 220, 255), (255, 150, 60)]
def cam(t):
    u = max(0, min(1, t / OPEN))
    # zoom continuo, exponencial (velocidade percebida constante) com leve ease no inicio
    e = u * u * (3 - 2 * u) * .35 + u * .65
    s0, s1 = 0.5, 1.62
    s = s0 * (s1 / s0) ** e
    cy = 1920 + (TR_CY - 1920) * e
    return s, TR_CX, cy

BURSTS = []
def make_bursts():
    t = .35
    while t < OPEN - .3:
        s, cx, cy = cam(t + .3)
        vh = H / s; vw = W / s
        x = cx + rnd.uniform(-.42, .42) * vw
        y = cy - vh / 2 + rnd.uniform(.1, .34) * vh
        BURSTS.append(dict(t0=t, x=x, y=y, r=rnd.uniform(.14, .26) * vw, col=rnd.choice(COLS), n=rnd.randrange(90, 150),
                           seed=rnd.randrange(10 ** 6), rise=rnd.uniform(.25, .4)))
        t += rnd.uniform(.12, .3)
make_bursts()

def fireworks(img, t, s, x0, y0):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    Fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); FL = ImageDraw.Draw(Fl)
    for b in BURSTS:
        dt = t - b['t0']
        if dt < 0 or dt > b['rise'] + 1.6: continue
        def S(x, y): return ((x - x0) * s, (y - y0) * s)
        if dt < b['rise']:  # subida
            k = dt / b['rise']
            sx, sy = S(b['x'], b['y'] + (1 - k) * 900)
            d.line([sx, sy, sx, sy + 60 * s], fill=b['col'] + (200,), width=max(2, int(3 * s)))
            continue
        e = dt - b['rise']; k = 1 - (1 - min(1, e / 1.0)) ** 3
        al = max(0, 1 - e / 1.6); r = random.Random(b['seed'])
        for j in range(b['n']):
            an = j / b['n'] * 2 * math.pi + r.uniform(-.05, .05); sp = r.uniform(.75, 1)
            R = b['r'] * k * sp
            px = b['x'] + R * math.cos(an); py = b['y'] + R * math.sin(an) + 120 * e * e
            sx, sy = S(px, py)
            # rastro
            R2 = b['r'] * max(0, k - .12) * sp
            tx, ty = S(b['x'] + R2 * math.cos(an), b['y'] + R2 * math.sin(an) + 120 * e * e)
            col = b['col'] if r.random() > .15 else (255, 255, 255)
            tw = .6 + .4 * math.sin(t * 40 + j) if e > .8 else 1
            d.line([tx, ty, sx, sy], fill=col + (int(150 * al * tw),), width=max(1, int(2 * s)))
            rr = max(1.5, 3 * s)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=col + (int(255 * al * tw),))
        # clarao do estouro
        if e < .3:
            cx_, cy_ = S(b['x'], b['y']); rr = b['r'] * s * .7
            FL.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=b['col'] + (int(70 * (1 - e / .3)),))
    img.alpha_composite(Fl.filter(ImageFilter.GaussianBlur(60)))
    img.alpha_composite(L.filter(ImageFilter.GaussianBlur(9)))
    img.alpha_composite(L)

# chuva de faiscas (fontes de pirotecnia nos lados do palco)
def gerbs(img, t, s, x0, y0):
    if t < 2.4: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = random.Random(int(t * FPS))
    for bx in (TR_CX - 520, TR_CX + 520):
        for _ in range(70):
            age = r.uniform(0, 1.1); vx = r.uniform(-60, 60); vy = r.uniform(-620, -480)
            x = bx + vx * age; y = 2600 + vy * age + 520 * age * age
            sx, sy = (x - x0) * s, (y - y0) * s; a = int(255 * (1 - age / 1.1))
            rr = max(1.2, 2.2 * s)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(255, 215, 120, a))
    img.alpha_composite(L.filter(ImageFilter.GaussianBlur(6))); img.alpha_composite(L)

def fumaca(img, t, s, x0, y0):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for j in range(7):
        x = TR_CX + (j - 3) * 170 + 40 * math.sin(t * .6 + j); y = 2640 - 30 * math.sin(t * .4 + j * 2)
        sx, sy = (x - x0) * s, (y - y0) * s; rr = 190 * s
        d.ellipse([sx - rr * 1.4, sy - rr * .6, sx + rr * 1.4, sy + rr * .6], fill=(150, 130, 200, 34))
    img.alpha_composite(L.filter(ImageFilter.GaussianBlur(max(10, int(40 * s)))))

def opening(t):
    s, cx, cy = cam(t)
    vw, vh = W / s, H / s; x0, y0 = cx - vw / 2, cy - vh / 2
    wl = WORLD.copy(); wl.alpha_composite(beams(t))
    img = wl.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + vw, y0 + vh))
    fireworks(img, t, s, x0, y0)
    # palco em alta
    st = STAGE.resize((max(1, int(SW * s)), max(1, int(SH * s))), Image.LANCZOS)
    img.alpha_composite(st, (int(round((SX0 - x0) * s)), int(round((SY0 - y0) * s))))
    sp = spotlight_layer(t).resize((int(SW * s), int(SH * s)), Image.BICUBIC)
    img.alpha_composite(sp, (int(round((SX0 - x0) * s)), int(round((SY0 - y0) * s))))
    fumaca(img, t, s, x0, y0)
    # trofeu sozinho, com brilho passando
    th = int(TR_H * s); tr = TROF.resize((int(TROF.width * th / TROF.height), th), Image.LANCZOS)
    sp2 = ((t - 1.2) % 2.6) / .7
    if 0 <= sp2 <= 1:
        m = Image.new('L', tr.size, 0); xx = int(-tr.width + sp2 * tr.width * 3)
        ImageDraw.Draw(m).polygon([(xx, 0), (xx + tr.width // 5, 0), (xx - tr.width // 2, tr.height), (xx - tr.width // 2 - tr.width // 5, tr.height)], fill=190)
        m = ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(max(2, tr.width // 40))), tr.getchannel('A'))
        wl2 = Image.new('RGBA', tr.size, (255, 255, 235, 0)); wl2.putalpha(m); tr.alpha_composite(wl2)
    img.alpha_composite(tr, (int((TR_CX - x0) * s - tr.width / 2), int((TR_BASE - y0) * s - tr.height)))
    gerbs(img, t, s, x0, y0)
    # vinheta
    v = V.bg.__globals__  # noqa
    # entrada do preto
    if t < .5:
        img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - t / .5)))))
    # texto nos ultimos ~1,8 s
    lt = t - 5.7
    if lt > 0:
        a = V.ease(lt / .35); sc = 1.35 - .35 * V.ease(lt / .45)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([0, 1300, W, H], fill=(0, 0, 0, int(150 * a)))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(80)))
        Lt = Image.new('RGBA', (W, 520), (0, 0, 0, 0))
        V.glow_text(Lt, (W // 2, 80), 'GLOBAL SERIES', V.F(V.XB, 62), (255, 255, 255), glow=(150, 90, 255, 255), gr=20)
        V.glow_text(Lt, (W // 2, 230), 'OS GRUPOS', V.F(V.BLK, 150), (255, 214, 90), glow=(255, 160, 40, 255), gr=28)
        V.glow_text(Lt, (W // 2, 390), 'ESTÃO DEFINIDOS', V.F(V.BLK, 104), (255, 255, 255), glow=(150, 90, 255, 255), gr=22)
        V.paste_c(img, Lt, W // 2, 1600, sc, a)
    img.alpha_composite(V.TOPO)
    return img

def frame(i):
    t = i / FPS
    if t < OPEN:
        img = opening(t)
        dt = t - (OPEN - .05)
        if dt >= 0:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(235 * min(1, dt / .05)))))
        return img.convert('RGB')
    tv = t - OPEN + V2_FROM
    return V.frame(int(round(tv * FPS)))

if __name__ == '__main__':
    out = sys.argv[2]
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','):
            frame(int(float(s) * FPS)).save(f'{os.path.dirname(out)}/q3_{s}.jpg', quality=88)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-maxrate', '14M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
