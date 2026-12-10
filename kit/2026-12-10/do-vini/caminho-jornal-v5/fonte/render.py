"""Caminho ate a final · estilo JORNAL · animacao (Vini). uso: python3 render.py stills t1 t2 ... | python3 render.py video out.mp4"""
import sys, math, os, subprocess
import numpy as np, cv2

BASE = os.path.dirname(os.path.abspath(__file__))
LY = BASE + '/layers/'
W, H, FPS = 1080, 1920, 30


def load(path):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0
    if im.shape[2] == 3:
        im = np.dstack([im, np.ones(im.shape[:2], np.float32)])
    im = im[:, :, [2, 1, 0, 3]]
    im[:, :, :3] *= im[:, :, 3:4]  # premultiplied RGBA
    return im


def rect(page):
    return [float(v) for v in open(LY + page + '/panel.txt').read().split()]


P = {}
for pg in sorted(os.listdir(LY)):
    P[pg] = {f[:-4]: load(LY + pg + '/' + f) for f in os.listdir(LY + pg) if f.endswith('.png')}
HEADER = P['_comum']['header']
FC = P['_comum']['fc']
TOPSH = P['_comum']['topshade']

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, d): return clamp((t - t0) / d)
def oc(x): return 1 - (1 - x) ** 3
def ic(x): return x ** 3
def oexpo(x): return 1 if x >= 1 else 1 - 2 ** (-10 * x)
def oback(x, s=1.4):
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def over(dst, src, a=1.0):
    if a <= 0: return dst
    s = src if a >= 1 else src * a
    return s + dst * (1 - s[:, :, 3:4])


def warp(img, scale=1.0, rot=0.0, tx=0.0, ty=0.0, cx=W / 2, cy=H / 2):
    if scale == 1 and rot == 0 and tx == 0 and ty == 0:
        return img
    M = cv2.getRotationMatrix2D((cx, cy), rot, scale)
    M[0, 2] += tx; M[1, 2] += ty
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def rowmask(img, y0, y1):
    out = np.zeros_like(img)
    y0, y1 = int(max(0, y0)), int(min(H, y1))
    if y1 > y0: out[y0:y1] = img[y0:y1]
    return out


def colmask(img, x1):
    out = np.zeros_like(img)
    x1 = int(clamp(x1, 0, W))
    out[:, :x1] = img[:, :x1]
    return out


# ---------- fundo vivo: poeira ----------
rng = np.random.default_rng(7)
NP = 70
PX = rng.uniform(0, W, NP); PY = rng.uniform(0, H, NP); PS = rng.uniform(1.2, 3.2, NP)
PV = rng.uniform(8, 26, NP); PA = rng.uniform(0.08, 0.35, NP); PPH = rng.uniform(0, 6.28, NP)


# ---------- fundo vivo: ROTATIVA de jornal (Cal7 02:19: sem anel, fundo em movimento) ----------
def _press_tex(seed, wtex=900, htex=2600):
    r = np.random.default_rng(seed)
    t = np.zeros((htex, wtex), np.float32)
    y = 0
    while y < htex:
        # bloco de pagina: manchete + colunas de texto + foto
        hh = int(r.integers(14, 26))
        t[y:y + hh, 30:int(r.integers(400, wtex - 30))] = 0.9
        y += hh + 14
        ncol = int(r.integers(3, 5))
        cw = (wtex - 60 - 18 * (ncol - 1)) // ncol
        blk = int(r.integers(160, 380))
        for c in range(ncol):
            x0 = 30 + c * (cw + 18)
            if r.random() < 0.25:
                ph = int(r.integers(60, min(140, blk)))
                t[y:y + ph, x0:x0 + cw] = 0.55
                yy = y + ph + 8
            else:
                yy = y
            while yy < y + blk:
                ln = cw if r.random() > 0.15 else int(cw * r.uniform(0.3, 0.8))
                t[yy:yy + 4, x0:x0 + ln] = 0.65
                yy += 10
        y += blk + 26
        t[y - 13:y - 11, 30:wtex - 30] = 0.8
    return np.vstack([t, t])


PRESS = []
for i, (sc, sp, bl, al) in enumerate([(1.0, 340, 3, 0.17), (1.7, 760, 9, 0.26)]):
    tx = _press_tex(11 + i)
    tx = cv2.resize(tx, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    tx = cv2.GaussianBlur(tx, (0, 0), sigmaX=bl * 0.4, sigmaY=bl * 2.2)  # borrao de velocidade
    PRESS.append((tx, sp, al))
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def press_layer(tx, speed, t, ang=-11.0):
    th, tw_ = tx.shape[0] // 2, tx.shape[1]
    off = (speed * t) % th
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    cx, cy = W / 2, H / 2
    u = (XX - cx) * ca + (YY - cy) * sa + tw_ / 2
    v = -(XX - cx) * sa + (YY - cy) * ca + th / 2 + off
    v = np.mod(v, th)
    u = np.mod(u, tw_)
    return cv2.remap(tx, u, v, cv2.INTER_LINEAR)


_bgcache = {}
def background(pg, t):
    if pg not in _bgcache:
        _bgcache[pg] = P[pg]['bg'].copy()
    out = _bgcache[pg].copy()
    tint = np.array([0.62, 0.48, 1.0], np.float32)
    for tx, sp, al in PRESS:
        lay = press_layer(tx, sp, t)
        out[:, :, :3] += lay[:, :, None] * al * tint
    # luz que passa (branco-violeta, sem amarelo)
    ph = (t % 3.2) / 3.2
    c = -500 + ph * (W + H * 0.6 + 1000)
    d = (XX * 0.8 + YY * 0.45) - c
    band = np.exp(-(d / 260) ** 2) * 0.10
    out[:, :, 0] += band * 0.85; out[:, :, 1] += band * 0.8; out[:, :, 2] += band
    # vinheta para segurar a leitura
    out[:, :, :3] *= VIG
    # poeira
    dust = np.zeros((H, W), np.float32)
    for i in range(NP):
        x = (PX[i] + 14 * math.sin(t * 0.5 + PPH[i])) % W
        y = (PY[i] - PV[i] * t) % H
        a_ = PA[i] * (0.6 + 0.4 * math.sin(t * 2 + PPH[i]))
        cv2.circle(dust, (int(x), int(y)), int(PS[i]), a_, -1, cv2.LINE_AA)
    dust = cv2.GaussianBlur(dust, (0, 0), 1.2)
    out[:, :, 0] += dust * 0.85; out[:, :, 1] += dust * 0.85; out[:, :, 2] += dust * 0.95
    return out


_r = np.sqrt(((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H / 2) / (H * 0.62)) ** 2)
VIG = np.clip(1.15 - 0.55 * _r, 0.35, 1.0)[:, :, None].astype(np.float32)


def sweep(group, t, t0):
    """brilho dourado passando na folha"""
    x = prog(t, t0, 1.1)
    if x <= 0 or x >= 1: return group
    xx = np.arange(W, dtype=np.float32)[None, :]
    yy = np.arange(H, dtype=np.float32)[:, None]
    c = -600 + x * (W + 1800)
    d = (xx + yy * 0.45) - c
    band = np.exp(-(d / 140) ** 2) * 0.16
    a = group[:, :, 3]
    g = group.copy()
    g[:, :, 0] += band * a * 1.0; g[:, :, 1] += band * a * 0.85; g[:, :, 2] += band * a * 0.5
    return g


# ---------- paginas ----------
def materia(pg, lt, dur):
    L = P[pg]
    x0, y0, x1, y1 = rect(pg)
    g = L['paper'].copy()
    # kicker carimba
    k = prog(lt, 0.05, 0.2)
    if k > 0: g = over(g, warp(L['kicker'], 1.35 - 0.35 * oc(k), 0, 0, 0, W / 2, 480), k)
    # manchete linha a linha
    i = 0
    while f'hl{i}' in L:
        h = prog(lt, 0.14 + 0.14 * i, 0.35)
        if h > 0: g = over(g, warp(L[f'hl{i}'], 1, 0, 0, 26 * (1 - oc(h))), oc(h))
        i += 1
    s = prog(lt, 0.45, 0.35)
    if s > 0: g = over(g, warp(L['sub'], 1, 0, 0, 16 * (1 - oc(s))), oc(s))
    # painel revela de cima para baixo
    r = prog(lt, 0.6, 0.45)
    if r > 0:
        g = over(g, rowmask(L['panel'], y0, y0 + oc(r) * (y1 - y0 + 40)))
    # placar bate com flash
    c = prog(lt, 1.0, 0.28)
    if c > 0:
        g = over(g, warp(L['panelc'], 1.14 - 0.14 * oback(c), 0, 0, 0, (x0 + x1) / 2, (y0 + y1) / 2), clamp(c * 2))
        fl = prog(lt, 1.1, 0.35)
        if 0 < fl < 1:
            f = np.zeros((H, W, 4), np.float32)
            f[int(y0):int(y1), int(x0):int(x1)] = (1.0, 0.86, 0.5, 1.0)
            g = over(g, f * 0.45 * (1 - fl) * g[:, :, 3:4])
    co = prog(lt, 1.35, 0.45)
    if co > 0: g = over(g, warp(L['cols'], 1, 0, 0, 30 * (1 - oc(co))), oc(co))
    return sweep(g, lt, 2.2)


def abertura(lt):
    L = P['m0']
    x0, y0, x1, y1 = rect('m0')
    g = L['paper'].copy()
    g = over(g, L['kicker'])
    for i in range(2):
        h = prog(lt, 0.02 + 0.12 * i, 0.22)
        if h > 0: g = over(g, warp(L[f'hl{i}'], 1.5 - 0.5 * oexpo(h), 0, 0, 0, W / 2, 640 + 140 * i), clamp(h * 1.5))
    s = prog(lt, 0.35, 0.3)
    if s > 0: g = over(g, L['sub'], oc(s))
    r = prog(lt, 0.3, 0.35)
    if r > 0: g = over(g, rowmask(L['panel'], y0, y0 + oc(r) * (y1 - y0 + 40)))
    for key, side in [('esc_maquina', -1), ('esc_mdb', 1)]:
        e = prog(lt, 0.5, 0.35)
        if e > 0: g = over(g, warp(L[key], 1, 0, side * 420 * (1 - oc(e)), 0), clamp(e * 2))
    v = prog(lt, 0.8, 0.25)
    if v > 0: g = over(g, warp(L['vs'], 1.8 - 0.8 * oback(v), 0, 0, 0, W / 2, (y0 + y1) / 2 - 40), clamp(v * 2))
    return sweep(g, lt, 1.5)


SX, SY = [float(v) for v in open(LY + 'm4/stamp.txt').read().split()]


def capa(lt):
    L = P['m4']
    x0, y0, x1, y1 = rect('m4')
    g = L['paper'].copy()
    k = prog(lt, 0.05, 0.2)
    if k > 0: g = over(g, warp(L['kicker'], 1.35 - 0.35 * oc(k), 0, 0, 0, W / 2, 470), k)
    h = prog(lt, 0.2, 0.25)
    if h > 0: g = over(g, warp(L['hl0'], 1.45 - 0.45 * oexpo(h), 0, 0, 0, W / 2, 560), clamp(h * 1.6))
    s = prog(lt, 0.55, 0.35)
    if s > 0: g = over(g, warp(L['sub'], 1, 0, 0, 16 * (1 - oc(s))), oc(s))
    r = prog(lt, 0.75, 0.45)
    if r > 0: g = over(g, rowmask(L['panel'], y0, y0 + oc(r) * (y1 - y0 + 40)))
    tr = prog(lt, 1.1, 0.6)
    if tr > 0: g = over(g, warp(L['trofeu'], 0.9 + 0.1 * oc(tr), 0, 0, 70 * (1 - oc(tr)), W / 2, y1), clamp(tr * 1.5))
    for key, side, t0 in [('esc_maquina', -1, 1.5), ('esc_mdb', 1, 1.65)]:
        e = prog(lt, t0, 0.35)
        if e > 0: g = over(g, warp(L[key], 1, 0, side * 380 * (1 - oc(e)), 0), clamp(e * 2))
    b = prog(lt, 2.1, 0.4)
    if b > 0: g = over(g, colmask(L['bar'], oc(b) * W))
    co = prog(lt, 2.45, 0.45)
    if co > 0: g = over(g, warp(L['cols'], 1, 0, 0, 30 * (1 - oc(co))), oc(co))
    st = prog(lt, 3.2, 0.16)
    if st > 0: g = over(g, warp(L['stamp'], 2.6 - 1.6 * oc(st), 0, 0, 0, SX, SY), clamp(st * 1.3))
    fl = prog(lt, 3.36, 0.3)  # flash curto na batida do carimbo
    if 0 < fl < 1:
        f = np.zeros((H, W, 4), np.float32)
        cv2.circle(f, (int(SX), int(SY)), 190, (1.0, 0.9, 0.7, 1.0), -1)
        f = cv2.GaussianBlur(f, (0, 0), 40)
        g = over(g, f * 0.55 * (1 - fl) * g[:, :, 3:4])
    return sweep(g, lt, 3.9)


def shake(lt, t0, amp=10, d=0.3):
    x = prog(lt, t0, d)
    if x <= 0 or x >= 1: return 0, 0
    a = amp * (1 - x)
    return a * math.sin(lt * 90), a * math.cos(lt * 77)


# timeline: (pagina, inicio, duracao)
ENTRY, EXIT = 0.6, 0.5
SEQ = [('m0', 0.0, 2.9), ('m1', 2.7, 4.0), ('m2', 6.7, 4.0), ('m3', 10.7, 4.0), ('m4', 14.7, 4.4)]
FECHO = 19.1
LAND = FECHO + 1.05
SIG = LAND + 1.6
TOTAL = SIG + 3.2
SX6, SY6 = [float(v) for v in open(LY + 'm6/stamp.txt').read().split()]


SPD = 1 / 0.75  # Cal7 10/12: cada informacao 3-4 s e troca -> montagem 33% mais rapida


def page_group(pg, lt):
    if pg == 'm0': return abertura(lt)
    if pg == 'm4': return capa(lt * SPD)
    return materia(pg, lt * SPD, 0)


def frame(t):
    # fundo: o da pagina ativa (cross-fade na troca)
    active = [s for s in SEQ if s[1] <= t] or [SEQ[0]]
    cur = active[-1]
    pgbg = 'm6' if t >= FECHO else cur[0]
    out = background(pgbg, t)
    if t < FECHO + 0.6:
        for i, (pg, t0, dur) in enumerate(SEQ):
            lt = t - t0
            nxt = SEQ[i + 1][1] if i + 1 < len(SEQ) else FECHO
            if lt < 0 or t > nxt + EXIT: continue
            g = page_group(pg, lt)
            # entrada
            if pg == 'm0':
                e = oexpo(prog(lt, 0, 0.35))
                sc, rot, ty = 1.35 - 0.35 * e, 0, 0
                a = clamp(lt / 0.12)
                sx, sy = shake(lt, 0.33, 16, 0.32)
            else:
                e = oc(prog(lt, 0, ENTRY))
                sc, rot, ty = 1.0, -4 * (1 - e), (H + 80) * (1 - e)
                a = 1
                sx, sy = (0, 0)
                if pg == 'm4':
                    sx, sy = shake(lt, 3.33 / SPD, 18, 0.32)
            # camera respirando (push-in lento)
            sc *= 1 + 0.03 * oc(clamp((lt - 0.6) / max(1, dur)))
            # saida: folha puxada para cima
            xo = prog(t, nxt, EXIT)
            if xo > 0 and pg == 'm4':
                q = ic(xo)
                rot += 400 * q; sc *= 1 - 0.97 * q
            elif xo > 0:
                q = ic(xo)
                ty -= (H + 200) * q; rot += 7 * q; sc *= 1 - 0.05 * q
            out = over(out, warp(g, sc, rot, sx, ty + sy, W / 2, 900), a)
    if t >= FECHO + 0.15:
        # jornal girando entra e BATE (classico de manchete de cinema)
        lt = t - (FECHO + 0.15)
        e = prog(lt, 0, LAND - FECHO - 0.15)
        q = oc(e)
        g = P['m6']['full']
        st = prog(t, LAND + 0.7, 0.16)
        if st > 0:
            g = over(g, warp(P['m6']['stamp'], 2.6 - 1.6 * oc(st), 0, 0, 0, SX6, SY6), clamp(st * 1.3))
        sc = 0.04 + 0.96 * q
        rot = -4 + 1084 * (1 - q)
        if e >= 1:
            # respira e, no fim, empurra
            z = ic(prog(t, SIG - 0.1, 0.4))
            sc = (1 + 0.025 * oc(prog(t, LAND, 1.6))) * (1 + 2.4 * z)
            rot = -4 * (1 - oc(prog(t, LAND, 0.25)))
        sx, sy = shake(t, LAND, 26, 0.38)
        sx2, sy2 = shake(t, LAND + 0.85, 16, 0.3)
        pa = 1 - prog(t, SIG + 0.1, 0.2)
        cyz = 900 + (330 - 900) * oc(prog(t, SIG - 0.1, 0.3))  # mira no cabecalho Arquibancada Global
        if pa > 0: out = over(out, warp(g, sc, rot, sx + sx2, sy + sy2, W / 2, cyz), pa)
    if t >= SIG + 0.1:
        lt = t - (SIG + 0.1)
        A = P['m7']
        k = prog(lt, 0.0, 0.25)
        tt = prog(lt, 0.05, 0.3)
        if tt > 0: out = over(out, warp(A['title'], 1.6 - 0.6 * oexpo(tt), 0, 0, 0, W / 2, 880), clamp(tt * 1.8))
        if k > 0: out = over(out, warp(A['kick'], 1, 0, 0, 20 * (1 - oc(k))), oc(k))
        ru = prog(lt, 0.35, 0.4)
        if ru > 0:
            hw = int(oc(ru) * W / 2)
            m = np.zeros_like(A['rule']); m[:, W // 2 - hw:W // 2 + hw] = A['rule'][:, W // 2 - hw:W // 2 + hw]
            out = over(out, m)
        for key, side in [('left', -1), ('right', 1)]:
            e = prog(lt, 0.6, 0.45)
            if e > 0: out = over(out, warp(A[key], 1, 0, side * 380 * (1 - oc(e)), 0), clamp(e * 2))
        dv = prog(lt, 0.85, 0.35)
        if dv > 0: out = over(out, A['div'], oc(dv))
        sx3, sy3 = shake(lt, 0.33, 14, 0.25)
        fl = prog(lt, 0.33, 0.25)
        if 0 < fl < 1: out[:, :, :3] += 0.35 * (1 - fl) ** 2
        if sx3 or sy3: out = warp(out, 1, 0, sx3, sy3)
        out = warp(out, 1 + 0.03 * prog(lt, 0.3, 2.8), 0)  # respira ate o fim
        for tf, amt in [(LAND, 0.55), (LAND + 0.85, 0.3)]:
            fl = prog(t, tf, 0.28)
            if 0 < fl < 1:
                out[:, :, :3] += amt * (1 - fl) ** 2
    # topo Global | Ulisses TV SEMPRE por cima da folha (sai no fecho); FC27 o video todo
    if t < FECHO + 0.3:
        hv = 1 - prog(t, FECHO, 0.3)
        out = over(out, TOPSH, hv)
        out = over(out, HEADER, hv)
    out = over(out, FC)
    # fade final curto
    fo = prog(t, TOTAL - 0.2, 0.2)
    rgb = np.clip(out[:, :, :3] * (1 - fo), 0, 1)
    return (rgb * 255 + 0.5).astype(np.uint8)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        os.makedirs(BASE + '/stills', exist_ok=True)
        for ts in sys.argv[2:]:
            t = float(ts)
            cv2.imwrite(BASE + f'/stills/t{t:05.2f}.png', frame(t)[:, :, ::-1])
    else:
        out = sys.argv[2]
        a, b = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0, TOTAL)
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
               '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        n0, n1 = int(a * FPS), int(b * FPS)
        for n in range(n0, n1):
            p.stdin.write(frame(n / FPS).tobytes())
            if n % 150 == 0: print(n, '/', n1, flush=True)
        p.stdin.close(); p.wait()
        print('done')
