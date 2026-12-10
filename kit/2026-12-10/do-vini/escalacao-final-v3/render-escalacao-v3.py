#!/usr/bin/env python3
# Escalação da Final v3 · Vini · fundo vivo + card segura 2,5 s
import sys, math, json, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

K = '/tmp/vsb/kit/2026-12-10/para-o-vini/escalacao-final/'
W, H, FPS = 1080, 1920, 30
FA = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
FC = '/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-BoldItalic.ttf'
FM = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
GOLD = (233, 196, 106); GOLD_L = (255, 232, 170)
TEAM = {'maquina': (226, 38, 46), 'mdb': (242, 102, 27)}

def font(p, s, w=None):
    f = ImageFont.truetype(p, s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f

def L(p, scale=0.5):
    im = Image.open(K + p).convert('RGBA')
    if scale != 1: im = im.resize((round(im.width*scale), round(im.height*scale)), Image.LANCZOS)
    return im

def ease(x): x = min(max(x, 0), 1); return 1 - (1-x)**3
def eio(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def back(x, s=1.6):
    x = min(max(x, 0), 1); x -= 1; return x*x*((s+1)*x + s) + 1
def clamp01(x): return min(max(x, 0), 1)

def alpha_mul(im, a):
    if a >= 0.999: return im
    im = im.copy(); A = im.getchannel('A').point(lambda v: int(v*a)); im.putalpha(A); return im

def paste(base, im, cx, cy, a=1.0, scale=1.0):
    if a <= 0.003: return
    if abs(scale-1) > 0.003:
        im = im.resize((max(1, round(im.width*scale)), max(1, round(im.height*scale))), Image.BILINEAR)
    im = alpha_mul(im, a)
    base.alpha_composite(im, (int(round(cx - im.width/2)), int(round(cy - im.height/2))))

# ---------- assets ----------
BG = {'abertura': L('fundos/bg-0-abertura-holofote.png'), 'maquina': L('fundos/bg-1-maquina.png'), 'mdb': L('fundos/bg-2-mdb.png')}
g1 = Image.open(K+'campo/campo-1-gramado.png').convert('RGBA')
g2 = Image.open(K+'campo/campo-2-linhas.png').convert('RGBA')
g3 = Image.open(K+'campo/campo-3-luz.png').convert('RGBA')
FIELD_FULL = g1.copy(); FIELD_FULL.alpha_composite(g2); FIELD_FULL.alpha_composite(g3)
FIELD = FIELD_FULL.resize((W, H), Image.LANCZOS)
GRASS_MASK = g1.getchannel('A').resize((W, H), Image.LANCZOS)
TROFEU = L('escudos/trofeu-division-pro-glow.png', 0.42)
ESC = {'maquina': L('escudos/escudo-maquina-glow.png', 0.36), 'mdb': L('escudos/escudo-mdb-glow.png', 0.36)}
L1 = L('letterings/L1-ESCALACAO-DA-FINAL.png', 0.5)
L2 = L('letterings/L2-FRENTE-A-FRENTE.png', 0.42)
L3 = L('letterings/L3-MAQUINA-x-MDB-DIVISION-PRO.png', 0.42)
HEAD = {'maquina': L('letterings/L4-MAQUINA-ESPORTS-4-3-3.png', 0.44), 'mdb': L('letterings/L5-MDB-TEAM-ES-4-2-3-1.png', 0.5)}
SELO = L('letterings/L6-selo-PROVAVEL-ESCALACAO.png', 0.3)
SELO5 = L('letterings/L7-selo-5-VITORIAS-SEGUIDAS.png', 0.36)
MANAGER = {k: v.crop((0, 0, v.width, int(v.height*0.745))) for k, v in {'maquina': L('manager/manager-maquina-LORDCHRIS.png', 0.5), 'mdb': L('manager/manager-mdb-MDB_jonatas.png', 0.5)}.items()}
MANAGER_NAME = {'maquina': 'LORDCHRIS_-', 'mdb': 'MDB_jonatas'}
# logo do topo e FC27: recorte do card final da Lia (fundo preto -> alfa por luminância)
L8 = Image.open(K+'letterings/L8-card-final-quadro-inteiro-1080.png').convert('RGB')
def lumakey(im):
    a = np.asarray(im).astype(np.float32); m = a.max(axis=2)
    al = np.clip((m-18)*2.2, 0, 255).astype(np.uint8)
    out = Image.fromarray(np.dstack([a.astype(np.uint8), al]), 'RGBA'); return out
LOGO = lumakey(L8.crop((300, 30, 780, 170)))
FC27 = lumakey(L8.crop((860, 1830, 1060, 1900)))

coords = json.load(open(K+'campo/formacoes-coordenadas.json'))['formacoes']
LINEUP = {
 'maquina': ('4-3-3', ['Mayklaren', 'Thiago_simoa157', 'NXS_ProFeSSoR', 'NXS_Montes', 'Kz_SCAR_I88I', 'SantZera14', 'NXS_Hans', 'RafaelMonohBR', 'RafaelCezarino', 'LORDCHRIS_-', 'IcaroBH']),
 'mdb': ('4-2-3-1', ['STYLES__1910', 'Patola_10', 'yNoelzin77', 'Jaansky', 'ACR_Lidson', 'xChriz_08', 'XmarcekioX', 'DTR_Prado', 'Alboinus_', 'MDB_jonatas', 'yBielGoL-']),
}
POSN = {'GOL': 'GOLEIRO', 'LE': 'LATERAL ESQUERDO', 'LD': 'LATERAL DIREITO', 'ZAG': 'ZAGUEIRO', 'MEI': 'MEIO-CAMPO', 'VOL': 'VOLANTE',
        'ME': 'MEIA ESQUERDA', 'MD': 'MEIA DIREITA', 'PE': 'PONTA ESQUERDA', 'PD': 'PONTA DIREITA', 'ATA': 'CENTROAVANTE'}

def round_card(path, width):
    im = Image.open(path).convert('RGBA')
    h = round(im.height*width/im.width); im = im.resize((width, h), Image.LANCZOS)
    m = Image.new('L', (width*4, h*4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, width*4-1, h*4-1), radius=int(width*0.05*4), fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel('A'), m.resize((width, h), Image.LANCZOS))); return im

CARDS = {}
for team, (form, names) in LINEUP.items():
    for n in names:
        CARDS[(team, n, 'big')] = round_card(K+f'cards/{team}/{n}.png', 500)
        CARDS[(team, n, 'small')] = round_card(K+f'cards/{team}/{n}.png', 150)

# ---------- fundo vivo ----------
rng = np.random.default_rng(7)
def make_haze(w, h, seed):
    r = np.random.default_rng(seed); n = np.zeros((h, w), np.float32)
    for s, amp in [(8, 1), (16, .6), (40, .35)]:
        sm = Image.fromarray((r.random((h//s+2, w//s+2))*255).astype(np.uint8)).resize((w+2*s, h+2*s), Image.BICUBIC)
        n += np.asarray(sm, np.float32)[:h, :w]/255*amp
    n /= n.max(); return n
HAZE = make_haze(W, H*2, 3)
PART = [(rng.random()*W, rng.random()*H, 0.6+rng.random()*2.2, 8+rng.random()*30, rng.random()*6.28) for _ in range(170)]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

def beam(x0, y0, ang, spread, length, t):
    # cone de luz a partir de (x0,y0), ângulo em rad (0 = para baixo)
    dx, dy = XX-x0, YY-y0
    a = np.arctan2(dx, dy) - ang
    d = np.sqrt(dx*dx+dy*dy)
    core = np.exp(-(a/spread)**2) * np.clip(1 - d/length, 0, 1)**1.3 * (d > 4)
    return core

BEAM_CACHE = {}
def beams(t, power):
    # 4 torres: 2 em cima varrendo; varredura lenta
    acc = np.zeros((H, W), np.float32)
    k = round(t*FPS/2)  # meia taxa para economizar (15 fps de luz, imperceptível)
    if k in BEAM_CACHE: return BEAM_CACHE[k]*power
    tt = k*2/FPS
    acc += beam(-60, -80, -0.55 + 0.32*math.sin(tt*0.55), 0.13, 2600, tt)
    acc += beam(W+60, -80, 0.55 + 0.32*math.sin(tt*0.55+2.1), 0.13, 2600, tt)
    acc += 0.55*beam(W*0.5, -200, 0.25*math.sin(tt*0.8+1), 0.08, 2400, tt)
    BEAM_CACHE.clear(); BEAM_CACHE[k] = acc
    return acc*power

def background(t, kind, power=1.0, pulse=True):
    base = np.asarray(BG[kind].convert('RGB'), np.float32)
    b = beams(t, power)
    off = int((t*22) % H)
    hz = HAZE[off:off+H]
    light = b*(0.55+0.45*hz)
    col = np.array([1.0, 0.86, 0.6], np.float32)*255
    img = base + light[..., None]*col*0.62
    # neblina geral discreta
    img += (hz[..., None]*np.array([18, 15, 10], np.float32))*power
    if pulse:
        p = 0.5+0.5*math.sin(t*2*math.pi/2.4)
        r = np.exp(-(((XX-W/2)/520)**2 + ((YY-330)/260)**2))*(0.10+0.08*p)
        img += r[..., None]*np.array(GOLD, np.float32)
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img, 'RGB').convert('RGBA')
    # partículas de estádio (poeira na luz)
    d = ImageDraw.Draw(im)
    for (x, y, r, sp, ph) in PART:
        yy = (y - t*sp) % H; xx = x + 14*math.sin(t*0.7+ph)
        lb = b[int(yy) % H, int(xx) % W] if 0 <= xx < W else 0
        a = int(min(255, (40 + 200*lb) * (0.5+0.5*math.sin(t*3+ph))*power))
        if a > 8: d.ellipse((xx-r, yy-r, xx+r, yy+r), fill=(255, 236, 190, a))
    return im

# ---------- campo em perspectiva com câmera ----------
def coeffs(src, dst):
    # PIL quer o mapa destino->origem
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u*x, -u*y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v*x, -v*y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def cam_quad(t, intro=0.0):
    # câmera: leve inclinação (TV), respira devagar; intro = 0..1 entrada (vem de mais inclinado)
    tilt = 0.10 + 0.03*math.sin(t*0.45) + 0.20*(1-ease(intro))
    push = 0.9 + 0.02*math.sin(t*0.3)
    sway = 14*math.sin(t*0.37)
    top_in = W*tilt; top_drop = 70*tilt/0.1 + 40*(1-ease(intro))
    s = push
    cx, cy = W/2 + sway, H/2 - 10
    def P(x, y): return (cx + (x - W/2)*s, cy + (y - H/2)*s)
    tl = P(top_in*0.5, top_drop); tr = P(W - top_in*0.5, top_drop)
    bl = P(-top_in*0.25, H + 30); br = P(W + top_in*0.25, H + 30)
    return [tl, tr, br, bl]

def project(H_inv_dst2src, pt):
    pass

def homog(src, dst):
    c = coeffs(dst, src)  # src->dst mapping coefficients
    M = np.array([[c[0], c[1], c[2]], [c[3], c[4], c[5]], [c[6], c[7], 1]])
    return M

def stripes_layer(t):
    # faixas de grama "correndo" devagar (câmera andando)
    y = YY[:, :1]
    v = 0.5+0.5*np.sin((y + t*40)/96*math.pi)
    a = (v**3*26).astype(np.uint8)
    col = np.zeros((H, W, 4), np.uint8); col[..., 0] = 200; col[..., 1] = 255; col[..., 2] = 200
    col[..., 3] = np.broadcast_to(a, (H, W))
    im = Image.fromarray(col, 'RGBA')
    im.putalpha(ImageChops.multiply(im.getchannel('A'), GRASS_MASK)); return im

def sheen(t):
    # faixa de brilho varrendo as linhas do campo
    ph = (t % 4.0)/4.0
    c = -600 + ph*(W+H+1200)
    v = np.exp(-((XX*0.6 + YY*0.8 - c)/90)**2)
    a = (v*60).astype(np.uint8)
    im = Image.new('RGBA', (W, H), (255, 240, 200, 0)); im.putalpha(Image.fromarray(a))
    lines = g2.getchannel('A').resize((W, H), Image.BILINEAR) if not hasattr(sheen, 'm') else sheen.m
    sheen.m = lines
    im.putalpha(ImageChops.multiply(im.getchannel('A'), ImageChops.add(lines, lines))); return im

def field_frame(t, intro):
    f = FIELD.copy()
    f.alpha_composite(stripes_layer(t)); f.alpha_composite(sheen(t))
    dst = cam_quad(t, intro)
    src = [(0, 0), (W, 0), (W, H), (0, H)]
    c = coeffs(src, dst)
    out = f.transform((W, H), Image.PERSPECTIVE, tuple(c), Image.BILINEAR)
    M = homog(src, dst)
    return out, M

def proj(M, x, y):
    v = M @ np.array([x, y, 1.0]); return v[0]/v[2], v[1]/v[2]

def depth_scale(M, x, y):
    a = proj(M, x-50, y); b = proj(M, x+50, y); return (b[0]-a[0])/100

# ---------- texto ----------
def text_img(txt, fpath, size, fill, w=None, glow=None, track=0):
    f = font(fpath, size, w)
    bb = f.getbbox(txt)
    tw = bb[2]-bb[0] + track*len(txt) + 40; th = bb[3]-bb[1] + 40
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track:
        x = 20
        for ch in txt:
            d.text((x, 20-bb[1]), ch, font=f, fill=fill); x += f.getlength(ch) + track
    else:
        d.text((20-bb[0], 20-bb[1]), txt, font=f, fill=fill)
    if glow:
        g = Image.new('RGBA', im.size, glow + (0,)); g.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(10)))
        g2_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); g2_.alpha_composite(g); g2_.alpha_composite(g); g2_.alpha_composite(im); return g2_
    return im

TXT = {}
def T(key, *a, **k):
    if key not in TXT: TXT[key] = text_img(*a, **k)
    return TXT[key]

def band(y0, y1, a):
    v = np.clip(np.minimum((YY[:, :1]-y0+120)/120, (y1+120-YY[:, :1])/120), 0, 1)*a
    al = np.broadcast_to((v*255).astype(np.uint8), (H, W)).copy()
    im = Image.new('RGBA', (W, H), (4, 4, 6, 0)); im.putalpha(Image.fromarray(al)); return im

def spot(cx, cy, rx, ry, col, a):
    m = np.exp(-(((XX-cx)/rx)**2 + ((YY-cy)/ry)**2))*a
    im = Image.new('RGBA', (W, H), col + (0,)); im.putalpha(Image.fromarray((np.clip(m, 0, 1)*255).astype(np.uint8))); return im

# ---------- linha do tempo ----------
CARD_T = 2.5   # ciclo por jogador (v1 ~1,0 s + 1,5 s)
ENTER, FLY = 0.38, 0.42
TEAM_INTRO = 1.0
def team_len(): return TEAM_INTRO + 11*CARD_T + 3.2 + 2.6
INTRO = 6.0
FF = 4.5
FIN = 5.5

def frame_intro(t):
    im = background(t, 'abertura', power=ease(t/1.2))
    # campo ao fundo, bem escuro
    f, M = field_frame(t, 0.0); im.alpha_composite(alpha_mul(f, 0.28))
    paste(im, LOGO, W/2, 80, ease((t-0.2)/0.6))
    # troféu sobe
    ty = 1300 - 560*ease(t/1.6); a = ease(t/1.0)
    s = 1.0 - 0.38*eio((t-1.5)/0.8)
    ty2 = ty - 260*eio((t-1.5)/0.8)
    im.alpha_composite(spot(W/2, ty2, 380, 460, GOLD, 0.22*a))
    paste(im, TROFEU, W/2, ty2, a, s)
    # ESCALAÇÃO da Final
    if t > 1.6:
        k = (t-1.6)/0.35; sc = 1.25 - 0.25*ease(k)
        paste(im, L1, W/2, 990, ease(k), sc)
    # escudos chocam
    if t > 3.2:
        k = ease((t-3.2)/0.55)
        paste(im, ESC['maquina'], -260 + (W/2-170+260)*k, 1420, 1, 0.9)
        paste(im, ESC['mdb'], W+260 - (W+260-(W/2+170))*k, 1420, 1, 0.9)
        if 3.75 < t < 4.15:
            fl = 1 - (t-3.75)/0.4; im.alpha_composite(spot(W/2, 1420, 260, 260, (255, 245, 220), 0.9*fl))
        paste(im, L3, W/2, 1660, ease((t-3.9)/0.4))
    # saída
    if t > INTRO-0.35:
        im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*ease((t-(INTRO-0.35))/0.35)))))
    paste(im, FC27, W-110, H-55, 0.9)
    return im

def frame_team(t, team, final_hold=True):
    form, names = LINEUP[team]; slots = coords[form]
    col = TEAM[team]
    intro = ease(t/TEAM_INTRO)
    im = background(t + (0 if team == 'maquina' else 40), team)
    i_now = int((t - TEAM_INTRO)//CARD_T) if t >= TEAM_INTRO else -1
    focus = 0 <= i_now < 11
    k_in = (t - TEAM_INTRO - i_now*CARD_T) if focus else 0
    # campo
    f, M = field_frame(t, intro)
    dim = 1.0
    if focus: dim = 0.55
    if 0 <= (t - TEAM_INTRO - 11*CARD_T) < 3.2: dim = 0.55
    im.alpha_composite(alpha_mul(f, ease(t/0.5)*dim + (1-ease(t/0.5))*0))
    # cabeçalho
    hy = 175 - 40*(1-intro)
    paste(im, LOGO, W/2, 62, intro)
    paste(im, HEAD[team], W/2, hy + 70, intro)
    paste(im, SELO, W/2, hy + 205, ease((t-0.5)/0.4))
    # cartas já no campo
    placed = []
    for i, n in enumerate(names):
        t_land = TEAM_INTRO + i*CARD_T + CARD_T
        if t >= t_land - 0.001:
            x2, y2 = slots[i][1]; x, y = proj(M, x2/2, y2/2); s = depth_scale(M, x2/2, y2/2)
            land = clamp01((t - t_land)/0.25)
            placed.append((y, x, s, n, land))
    placed.sort()
    for (y, x, s, n, land) in placed:
        sc = s*(1 + 0.12*(1-ease(land)))
        im.alpha_composite(spot(x, y, 90*s, 120*s, col, 0.25*(1-land)+0.08)) if land < 1 else None
        da = 0.35 if (focus or 0 <= (t - TEAM_INTRO - 11*CARD_T) < 3.2) else 1
        paste(im, CARDS[(team, n, 'small')], x, y, da, sc)
        nm = T(('nm', n), n, FM, 17, (255, 255, 255), 800, (0, 0, 0))
        paste(im, nm, x, y + 112*sc, 0.95*da, max(0.8, sc))
    # carta em foco
    if focus:
        n = names[i_now]; pos = slots[i_now][0]
        big = CARDS[(team, n, 'big')]
        x2, y2 = slots[i_now][1]; tx, ty = proj(M, x2/2, y2/2); ts = depth_scale(M, x2/2, y2/2)*150/500
        cy0 = 760
        if k_in < ENTER:
            e = back(k_in/ENTER, 1.2); x = W/2; y = cy0 + 900*(1-ease(k_in/ENTER)); sc = 0.7 + 0.3*e; a = ease(k_in/ENTER*1.4)
            rot = 8*(1-ease(k_in/ENTER))
        elif k_in < CARD_T - FLY:
            h = (k_in-ENTER)/(CARD_T-ENTER-FLY); x = W/2; y = cy0 - 10*h; sc = 1.0 + 0.035*h; a = 1; rot = 0
        else:
            e = eio((k_in-(CARD_T-FLY))/FLY); x = W/2 + (tx-W/2)*e; y = (cy0-10) + (ty-(cy0-10))*e - 120*math.sin(e*math.pi)
            sc = 1.035 + (ts-1.035)*e; a = 1; rot = 0
        hold = k_in < CARD_T - FLY
        if hold:
            ga = ease(k_in/ENTER)*(0.85+0.15*math.sin(t*5))
            im.alpha_composite(spot(W/2, cy0, 430, 520, col, 0.45*ga))
            im.alpha_composite(spot(W/2, cy0-60, 300, 380, GOLD, 0.30*ga))
        c = big.rotate(rot, Image.BICUBIC, expand=True) if rot > 0.2 else big
        paste(im, c, x, y, a, sc)
        if hold and k_in > ENTER*0.6:
            ta = ease((k_in-ENTER*0.6)/0.3)*(1-ease((k_in-(CARD_T-FLY-0.2))/0.2))
            im.alpha_composite(band(1130, 1400, 0.72*ta))
            pl = T(('pos', pos), POSN[pos], FC, 64, GOLD_L, None, (0, 0, 0))
            nm = T(('big', n), n, FA, 118 if len(n) <= 11 else (100 if len(n) <= 13 else 88), (255, 255, 255), None, (0, 0, 0))
            bw = int(nm.width*0.5)
            bar = Image.new('RGBA', (max(bw, 2), 8), col + (255,))
            num = T(('n', team, i_now), f'{i_now+1:02d} / 11', FM, 26, (255, 232, 170), 700, None, 6)
            paste(im, pl, W/2, 1170 + 20*(1-ta), ta)
            paste(im, nm, W/2, 1265 + 30*(1-ta), ta)
            paste(im, bar, W/2, 1345, ta, 0.4 + 0.6*ease((k_in-ENTER*0.6)/0.5))
            paste(im, num, W/2, 1385, ta*0.9)
    # manager
    tm = t - TEAM_INTRO - 11*CARD_T
    if 0 <= tm < 3.2:
        a = ease(tm/0.4)*(1-ease((tm-2.8)/0.4))
        im.alpha_composite(spot(W/2, 900, 420, 520, GOLD, 0.35*a))
        paste(im, MANAGER[team], W/2, 800 + 60*(1-ease(tm/0.4)), a, 1.12 + 0.04*tm/3.2)
        im.alpha_composite(band(1180, 1360, 0.7*a))
        paste(im, T(('mg',), 'MANAGER', FM, 34, GOLD_L, 800, None, 14), W/2, 1210, a)
        paste(im, T(('mgn', team), MANAGER_NAME[team], FA, 104, (255, 255, 255), None, (0, 0, 0)), W/2, 1305, a)
    if tm >= 3.2 and team == 'mdb':
        paste(im, SELO5, W/2, 1688, ease((tm-3.3)/0.4), 0.75)
    if t > team_len()-0.35:
        im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*ease((t-(team_len()-0.35))/0.35)))))
    if t < 0.35:
        im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*(1-ease(t/0.35))))))
    paste(im, FC27, W-110, H-55, 0.9)
    return im

def frame_ff(t):
    im = background(t+80, 'abertura')
    paste(im, LOGO, W/2, 62, 1)
    paste(im, L2, W/2, 330, ease(t/0.4), 1.15-0.15*ease(t/0.4))
    for side, team, sx in [(-1, 'maquina', W*0.27), (1, 'mdb', W*0.73)]:
        k = ease((t-0.3)/0.5)
        x = sx + side*500*(1-k)
        im.alpha_composite(spot(x, 900, 260, 320, TEAM[team], 0.40*k))
        paste(im, ESC[team], x, 820, k, 0.95 + 0.03*math.sin(t*2))
        form = LINEUP[team][0]
        paste(im, T(('ffn', team), 'MÁQUINA ESPORTS' if team == 'maquina' else 'MDB TEAM ES', FA, 62, (255, 255, 255)), x, 1105, k)
        paste(im, T(('fff', team), 'FORMAÇÃO ' + form, FM, 28, GOLD_L, 700, None, 6), x, 1170, k)
    k = ease((t-0.9)/0.4)
    paste(im, T(('x',), '×', FA, 150, GOLD_L, None, (120, 80, 20)), W/2, 830, k, 1.3-0.3*k)
    kq = ease((t-1.4)/0.5)
    im.alpha_composite(spot(W/2, 1560, 300, 260, GOLD, 0.22*kq))
    paste(im, TROFEU, W/2, 1540 + 40*(1-kq), kq, 0.6)
    paste(im, T(('q',), 'Quem leva o título?', FC, 86, GOLD_L, None, (110, 70, 15)), W/2, 1320, kq)
    if t > FF-0.35: im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*ease((t-(FF-0.35))/0.35)))))
    if t < 0.3: im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*(1-ease(t/0.3))))))
    paste(im, FC27, W-110, H-55, 0.9)
    return im

def frame_fin(t, total_fade=True):
    im = background(t+120, 'abertura')
    paste(im, LOGO, W/2, 80, 1)
    a = ease(t/0.5)
    im.alpha_composite(spot(W/2, 470, 360, 420, GOLD, 0.25*a))
    paste(im, TROFEU, W/2, 470 + 30*(1-a), a, 0.6)
    k = ease((t-0.3)/0.5)
    paste(im, ESC['maquina'], W/2-300 - 200*(1-k), 870, k, 0.55)
    paste(im, ESC['mdb'], W/2+300 + 200*(1-k), 870, k, 0.55)
    paste(im, T(('fx',), '×', FA, 90, GOLD_L), W/2, 870, k)
    k2 = ease((t-0.7)/0.5)
    paste(im, T(('d1',), 'QUINTA 10/12', FA, 108, (255, 255, 255)), W/2, 1120 + 20*(1-k2), k2)
    paste(im, T(('d2',), 'JOGO 1 · 22H10     JOGO 2 · 22H40', FA, 64, GOLD_L, None, (110, 70, 15)), W/2, 1235 + 20*(1-k2), k2)
    k3 = ease((t-1.1)/0.5)
    paste(im, T(('d3',), 'ao vivo na Ulisses TV', FC, 70, GOLD_L), W/2, 1335, k3)
    paste(im, T(('d4',), 'NARRAÇÃO  @narradorjose_augusto', FM, 30, (255, 255, 255), 700, None, 2), W/2, 1410, k3)
    k4 = ease((t-1.6)/0.5)
    paste(im, T(('d5',), 'VEM PRA GLOBAL', FA, 92, (255, 255, 255), None, (150, 100, 30)), W/2, 1540, k4, 1.1-0.1*k4)
    paste(im, T(('d6',), 'REALIZAÇÃO GLOBAL PRO ESPORTS  ·  APOIO ULISSES TV', FM, 22, (220, 210, 190), 700, None, 3), W/2, 1660, k4)
    if total_fade and t > FIN-0.5: im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*ease((t-(FIN-0.5))/0.5)))))
    if t < 0.3: im.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255*(1-ease(t/0.3))))))
    paste(im, FC27, W-110, H-55, 0.9)
    return im

def timeline(kind):
    TL = TEAM = team_len()
    if kind == 'completo':
        return [(frame_intro, INTRO, ()), (frame_team, TL, ('maquina',)), (frame_team, TL, ('mdb',)), (frame_ff, FF, ()), (frame_fin, FIN, ())]
    intro_short = 3.0
    return [(lambda t: frame_intro(min(t+1.6, 2.95) if t < 1.4 else t+1.6), 4.4, ()), (frame_team, TL, (kind,)), (frame_fin, FIN, ())]

def frame_at(kind, t):
    acc = 0
    for fn, d, args in timeline(kind):
        if t < acc + d: return fn(t-acc, *args)
        acc += d
    fn, d, args = timeline(kind)[-1]; return fn(d-0.001, *args)

def total(kind): return sum(d for _, d, _ in timeline(kind))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        kind, t, out = sys.argv[2], float(sys.argv[3]), sys.argv[4]
        frame_at(kind, t).convert('RGB').save(out)
    else:
        kind, out = sys.argv[2], sys.argv[3]
        n = int(round(total(kind)*FPS))
        f0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        f1 = int(sys.argv[5]) if len(sys.argv) > 5 else n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                              out], stdin=subprocess.PIPE)
        for i in range(f0, f1):
            p.stdin.write(frame_at(kind, i/FPS).convert('RGB').tobytes())
            if i % 300 == 0: print(kind, i, n, flush=True)
        p.stdin.close(); p.wait()
