import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

BASE = os.path.dirname(os.path.abspath(__file__))
F = BASE + '/fonts/'
K = BASE + '/sv/kit/2026-12-10/para-o-vini/'
L = BASE + '/logos/'
OUT = BASE + '/out/'
os.makedirs(OUT, exist_ok=True)
S = 2
W, H = 1080 * S, 1920 * S

INK = (20, 16, 26)
PURPLE = (74, 28, 140)
GOLD = (176, 132, 52)
GOLD_L = (233, 196, 106)
PAPER = (243, 238, 226)
GREY = (92, 86, 98)


def font(name, size, var=None):
    f = ImageFont.truetype(F + name, int(size * S))
    if var:
        f.set_variation_by_name(var)
    return f

def blackletter(sz): return font('UnifrakturMaguntia-Book.ttf', sz)
def head(sz, v='Black'): return font('PlayfairDisplay[wght].ttf', sz, v)
def headi(sz, v='Bold'):
    m = {'Regular': 'Italic', 'Bold': 'Bold Italic', 'SemiBold': 'SemiBold Italic', 'Medium': 'Medium Italic'}
    return font('PlayfairDisplay-Italic[wght].ttf', sz, m.get(v, v))
def cond(sz, v='Bold'): return font('Oswald[wght].ttf', sz, v)
def body(sz, v='Regular'): return font('LibreCaslonText[wght].ttf', sz, v)


def p(v):
    return int(v * S)


def tw(d, t, f):
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0]


def ctext(d, cx, y, t, f, fill, track=0):
    if track:
        widths = [tw(d, ch, f) for ch in t]
        total = sum(widths) + p(track) * (len(t) - 1)
        x = cx - total / 2
        for ch, w_ in zip(t, widths):
            d.text((x, y), ch, font=f, fill=fill)
            x += w_ + p(track)
    else:
        b = d.textbbox((0, 0), t, font=f)
        d.text((cx - (b[2] - b[0]) / 2 - b[0], y), t, font=f, fill=fill)


def wrap(d, t, f, maxw):
    words, lines, cur = t.split(), [], ''
    for w_ in words:
        test = (cur + ' ' + w_).strip()
        if tw(d, test, f) <= maxw:
            cur = test
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, t, f, fill, maxw, lh, justify=False):
    lines = wrap(d, t, f, maxw)
    for i, ln in enumerate(lines):
        words = ln.split()
        if justify and i < len(lines) - 1 and len(words) > 1:
            gap = (maxw - sum(tw(d, w_, f) for w_ in words)) / (len(words) - 1)
            xx = x
            for w_ in words:
                d.text((xx, y), w_, font=f, fill=fill)
                xx += tw(d, w_, f) + gap
        else:
            d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def fit(img, h=None, w=None):
    im = img.copy()
    if h:
        im = im.resize((int(im.width * h / im.height), int(h)), Image.LANCZOS)
    elif w:
        im = im.resize((int(w), int(im.height * w / im.width)), Image.LANCZOS)
    return im


def trim(im):
    bb = im.getchannel('A').getbbox()
    return im.crop(bb) if bb else im


# ---------- assets ----------
LOGO_G = trim(Image.open(L + 'global_pro_es.png').convert('RGBA'))
LOGO_U = trim(Image.open(L + 'public_images_ulisses_tv_logo.png').convert('RGBA'))
LOGO_FC = trim(Image.open(L + 'public_images_matchday_fc27.png').convert('RGBA'))
TROF = trim(Image.open(K + 'escalacao-final/escudos/trofeu-division-pro-glow.png').convert('RGBA'))
ESC = {k: trim(Image.open(K + f'caminho-final/escudos/escudo-{k}-original-512.png').convert('RGBA'))
       for k in ['maquina', 'mdb', 'bronx', 'gremio', 'vikings']}
CARD_MAQ = trim(Image.open(K + 'escalacao-final/cards/maquina/LORDCHRIS_-.png').convert('RGBA'))
CARD_MDB = trim(Image.open(K + 'escalacao-final/cards/mdb/MDB_jonatas.png').convert('RGBA'))


def background(seed, hue_shift=0):
    random.seed(seed)
    bg = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(bg)
    top = (32 + hue_shift, 12, 62)
    bot = (8, 5, 18)
    for y in range(H):
        t = y / H
        c = tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    bg = bg.convert('RGBA')
    # grid
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    step = p(60)
    for x in range(0, W, step):
        gd.line([(x, 0), (x, H)], fill=(170, 140, 255, 16), width=S)
    for y in range(0, H, step):
        gd.line([(0, y), (W, y)], fill=(170, 140, 255, 16), width=S)
    bg.alpha_composite(g)
    # gold + magenta ring glow behind paper
    ring = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    cx, cy, r = W // 2, p(560), p(470)
    rd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(233, 196, 106, 150), width=p(10))
    r2 = r + p(34)
    rd.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], outline=(214, 40, 220, 120), width=p(6))
    glow = ring.filter(ImageFilter.GaussianBlur(p(26)))
    bg.alpha_composite(glow)
    bg.alpha_composite(ring.filter(ImageFilter.GaussianBlur(p(3))))
    return bg


def header(img):
    d = ImageDraw.Draw(img)
    g = fit(LOGO_G, h=p(64))
    u = fit(LOGO_U, h=p(96))
    gap = p(36)
    total = g.width + gap * 2 + p(3) + u.width
    x0 = (W - total) // 2
    cy = p(100)
    img.alpha_composite(g, (x0, cy - g.height // 2))
    lx = x0 + g.width + gap
    d.rectangle([lx, cy - p(42), lx + p(3) - 1, cy + p(42)], fill=GOLD_L)
    img.alpha_composite(u, (lx + p(3) + gap, cy - u.height // 2))
    fc = fit(LOGO_FC, h=p(26))
    img.alpha_composite(fc, (W - p(60) - fc.width, p(1640)))


PX0, PY0, PX1, PY1 = p(64), p(196), W - p(64), p(1612)


def paper():
    w, h = PX1 - PX0, PY1 - PY0
    pp = Image.new('RGBA', (w, h), PAPER + (255,))
    # grain
    noise = Image.effect_noise((w // 2, h // 2), 18).resize((w, h)).convert('L')
    tint = Image.new('RGBA', (w, h), (120, 100, 70, 0))
    tint.putalpha(noise.point(lambda v: max(0, v - 118) // 3))
    pp.alpha_composite(tint)
    # soft vignette on paper edges
    vig = Image.new('L', (w, h), 0)
    vd = ImageDraw.Draw(vig)
    vd.rectangle([p(30), p(30), w - p(30), h - p(30)], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(p(40)))
    edge = Image.new('RGBA', (w, h), (190, 175, 145, 0))
    edge.putalpha(ImageChops.invert(vig).point(lambda v: v // 3))
    pp.alpha_composite(edge)
    # horizontal fold
    fd = ImageDraw.Draw(pp)
    fy = h // 2 + p(40)
    fd.line([(0, fy), (w, fy)], fill=(200, 190, 170, 120), width=S)
    fd.line([(0, fy + S), (w, fy + S)], fill=(255, 255, 250, 140), width=S)
    return pp


def place_paper(img, pp):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rectangle([PX0 + p(6), PY0 + p(18), PX1 + p(6), PY1 + p(26)], fill=(0, 0, 0, 190))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(p(22))))
    img.alpha_composite(pp, (PX0, PY0))


def masthead(d, w, kicker_right):
    cx = w // 2
    ctext(d, cx, p(30), 'O JORNAL DA GLOBAL PRO ESPORTS', cond(17, 'Medium'), GREY, track=4)
    ctext(d, cx, p(52), 'Arquibancada Global', blackletter(86), INK)
    y = p(162)
    d.line([(p(36), y), (w - p(36), y)], fill=INK, width=p(3))
    d.line([(p(36), y + p(7)), (w - p(36), y + p(7))], fill=INK, width=S)
    f = cond(17, 'Medium')
    d.text((p(40), y + p(16)), 'QUINTA-FEIRA, 10 DE DEZEMBRO DE 2026', font=f, fill=INK)
    t = 'CADERNO DIVISION PRO'
    ctext(d, cx, y + p(16), t, f, PURPLE)
    d.text((w - p(40) - tw(d, kicker_right, f), y + p(16)), kicker_right, font=f, fill=INK)
    y2 = y + p(48)
    d.line([(p(36), y2), (w - p(36), y2)], fill=INK, width=S)
    return y2


def kicker(d, x, y, t, color=PURPLE):
    f = cond(22, 'SemiBold')
    wd = tw(d, t, f)
    d.rectangle([x, y, x + wd + p(28), y + p(40)], fill=color)
    d.text((x + p(14), y + p(3)), t, font=f, fill=(250, 246, 236))
    return y + p(40)


def photo_panel(w, h, seed=1):
    """dark purple 'printed photo' panel with halftone texture"""
    ph = Image.new('RGBA', (w, h))
    d = ImageDraw.Draw(ph)
    for y in range(h):
        t = y / h
        c = (int(46 * (1 - t) + 12 * t), int(18 * (1 - t) + 7 * t), int(84 * (1 - t) + 26 * t), 255)
        d.line([(0, y), (w, y)], fill=c)
    # center light
    lt = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lt)
    ld.ellipse([w * 0.2, -h * 0.2, w * 0.8, h * 0.9], fill=(150, 90, 230, 70))
    ph.alpha_composite(lt.filter(ImageFilter.GaussianBlur(p(60))))
    # halftone dots
    ht = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(ht)
    stp = p(9)
    for yy in range(0, h, stp):
        for xx in range((yy // stp % 2) * stp // 2, w, stp):
            hd.ellipse([xx, yy, xx + p(2), yy + p(2)], fill=(0, 0, 0, 55))
    ph.alpha_composite(ht)
    # thin grid (overlay, blended)
    go = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(go)
    for x in range(0, w, p(40)):
        gd.line([(x, 0), (x, h)], fill=(200, 170, 255, 18), width=S)
    for y in range(0, h, p(40)):
        gd.line([(0, y), (w, y)], fill=(200, 170, 255, 18), width=S)
    ph.alpha_composite(go)
    return ph


def hline(ph, x0, y0, x1, y1, color):
    o = Image.new('RGBA', ph.size, (0, 0, 0, 0))
    ImageDraw.Draw(o).line([(x0, y0), (x1, y1)], fill=color, width=S)
    ph.alpha_composite(o)


def ordinal(d, cx, y, num, f, fill, sup_f):
    nw = tw(d, num, f)
    sw = tw(d, 'o', sup_f)
    total = nw + p(4) + sw
    x = cx - total / 2
    b = d.textbbox((0, 0), num, font=f)
    d.text((x - b[0], y), num, font=f, fill=fill)
    top = y + b[1]
    sx = x + nw + p(4)
    sb = d.textbbox((0, 0), 'o', font=sup_f)
    d.text((sx - sb[0], top - sb[1]), 'o', font=sup_f, fill=fill)
    uy = top + (sb[3] - sb[1]) + p(5)
    d.rectangle([sx, uy, sx + sw, uy + p(5)], fill=fill)


def glow_paste(img, im, xy, color=(233, 196, 106), rad=22, alpha=120):
    g = Image.new('RGBA', im.size, color + (0,))
    g.putalpha(im.getchannel('A').point(lambda v: v * alpha // 255))
    pad = p(rad * 2)
    gg = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    gg.alpha_composite(g, (pad, pad))
    gg = gg.filter(ImageFilter.GaussianBlur(p(rad)))
    img.alpha_composite(gg, (xy[0] - pad, xy[1] - pad))
    img.alpha_composite(im, xy)


def photo_frame(pp, ph, x, y, caption):
    d = ImageDraw.Draw(pp)
    pp.alpha_composite(ph, (x, y))
    d.rectangle([x, y, x + ph.width - 1, y + ph.height - 1], outline=INK, width=S)
    d.text((x, y + ph.height + p(8)), caption, font=body(15, 'Regular'), fill=GREY)
    return y + ph.height + p(34)


def score_row(d, ph, cy, left, right, ls, rs, note, left_name, right_name, right_text=None):
    w = ph.width
    off = p(320)
    e1 = fit(ESC[left], h=p(140))
    glow_paste(ph, e1, (w // 2 - off - e1.width // 2, cy - p(30) - e1.height // 2), rad=16, alpha=90)
    fn = cond(20, 'Medium')
    ctext(d, w // 2 - off, cy + p(62), left_name, fn, (235, 228, 250), track=2)
    if right:
        e2 = fit(ESC[right], h=p(140))
        glow_paste(ph, e2, (w // 2 + off - e2.width // 2, cy - p(30) - e2.height // 2), rad=16, alpha=90)
        ctext(d, w // 2 + off, cy + p(62), right_name, fn, (235, 228, 250), track=2)
    if right_text:
        yy = cy - p(78)
        for t_, f_, c_ in right_text:
            ctext(d, w // 2 + off, yy, t_, f_, c_)
            yy += p(58)
    fs = cond(112, 'Bold')
    sc = f'{ls}  ×  {rs}' if rs is not None else ls
    ctext(d, w // 2, cy - p(100), sc, fs, (255, 255, 255))
    ctext(d, w // 2, cy + p(50), note, headi(26, 'SemiBold'), GOLD_L)


def columns(pp, d, y, cols, footer=True, reserve=0, fsz=23):
    w = pp.width - reserve
    m = p(40)
    gap = p(36)
    cw = (w - 2 * m - gap) // 2
    ytop = y
    yend = y
    for i, (title, text, card) in enumerate(cols):
        x = m + i * (cw + gap)
        d.text((x, y), title, font=cond(26, 'Bold'), fill=PURPLE)
        yy = y + p(42)
        tx_w = cw
        if card is not None:
            c = fit(card, h=p(190))
            pp.alpha_composite(c, (x + cw - c.width, yy + p(4)))
            tx_w = cw - c.width - p(16)
        yy = para(d, x, yy, text, body(fsz), INK, tx_w, p(fsz * 1.5))
        yend = max(yend, yy, (yy if card is None else y + p(42) + p(200)))
    d.line([(m + cw + gap // 2, ytop), (m + cw + gap // 2, yend)], fill=(150, 140, 130), width=S)
    return yend


def foot(pp, d):
    w, h = pp.size
    y = h - p(64)
    d.line([(p(36), y), (w - p(36), y)], fill=INK, width=S)
    ctext(d, w // 2, y + p(14), 'Leia na Arquibancada Global  ·  globalproesports.com', headi(21, 'SemiBold'), INK)


def headline(d, w, y, text, sz, lh):
    while max(tw(d, ln, head(sz)) for ln in text) > w - p(90):
        sz -= 2
        lh -= 2
    f = head(sz)
    for ln in text:
        ctext(d, w // 2, y, ln, f, INK)
        y += p(lh)
    return y


def frame(n, kick, kright, hl, hl_sz, hl_lh, sub, panel_fn, caption, cols, seed, hue):
    img = background(seed, hue)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    y = masthead(d, w, kright)
    y += p(26)
    kw = tw(d, kick, cond(22, 'SemiBold')) + p(28)
    kicker(d, (w - kw) // 2, y, kick)
    y += p(58)
    y = headline(d, w, y, hl, hl_sz, hl_lh)
    y += p(8)
    for ln in sub:
        ctext(d, w // 2, y, ln, headi(28, 'Regular'), (60, 52, 66))
        y += p(38)
    y += p(18)
    ph = panel_fn(w - p(80))
    y = photo_frame(pp, ph, p(40), y, caption)
    y += p(10)
    columns(pp, d, y, cols)
    foot(pp, d)
    place_paper(img, pp)
    header(img)
    img = img.convert('RGB')
    img.save(OUT + f'quadro-{n}.png', optimize=True)
    img.resize((1080, 1920), Image.LANCZOS).save(OUT + f'quadro-{n}-1080.png', optimize=True)
    return img


# ---------- panels ----------
def panel_ligas(w):
    ph = photo_panel(w, p(470))
    d = ImageDraw.Draw(ph)
    for side, key, pos, pts, vit, nm in [(-1, 'maquina', '4º', '42 PONTOS', '13 vitórias em 22 jogos', 'MÁQUINA ESPORTS'),
                                         (1, 'mdb', '6º', '33 PONTOS', '9 vitórias em 22 jogos', 'MDB TEAM ES')]:
        cx = w // 2 + side * w // 4
        e = fit(ESC[key], h=p(170))
        glow_paste(ph, e, (cx - e.width // 2, p(34)), rad=16, alpha=90)
        ordinal(d, cx, p(196), pos[0], cond(104, 'Bold'), (255, 255, 255), cond(44, 'Bold'))
        ctext(d, cx, p(352), pts, cond(28, 'SemiBold'), GOLD_L, track=3)
        ctext(d, cx, p(396), vit, headi(22, 'Regular'), (225, 215, 245))
    hline(ph, w // 2, p(40), w // 2, ph.height - p(40), (233, 196, 106, 120))
    return ph


def panel_quartas(w):
    ph = photo_panel(w, p(540))
    d = ImageDraw.Draw(ph)
    score_row(d, ph, p(140), 'maquina', 'bronx', '0', '0', 'nos pênaltis', 'MÁQUINA', 'THE BRONX')
    hline(ph, p(60), ph.height // 2, w - p(60), ph.height // 2, (233, 196, 106, 110))
    score_row(d, ph, p(410), 'mdb', 'gremio', '3', '1', 'no agregado', 'MDB TEAM', 'GRÊMIO')
    return ph


def panel_semis(w):
    ph = photo_panel(w, p(540))
    d = ImageDraw.Draw(ph)
    rt = [('IDA  3 × 0', cond(34, 'SemiBold'), (255, 255, 255)),
          ('VOLTA  3 × 0', cond(34, 'SemiBold'), (255, 255, 255))]
    score_row(d, ph, p(140), 'maquina', None, '6 × 0', None, 'no agregado', 'MÁQUINA', None, right_text=rt)
    hline(ph, p(60), ph.height // 2, w - p(60), ph.height // 2, (233, 196, 106, 110))
    score_row(d, ph, p(410), 'mdb', 'vikings', '2', '0', 'no agregado', 'MDB TEAM', 'VIKINGS')
    return ph


# ---------- frames ----------
frame(1, 'FASE DE LIGAS', 'MATÉRIA 1 DE 4',
      ['Máquina e MDB', 'garantem o mata-mata'], 74, 86,
      ['Máquina fecha a fase em 4º, com 42 pontos;', 'MDB fica com a 6ª vaga, com 33.'],
      panel_ligas, 'Classificação final da fase de ligas da Division Pro. Dados: globalproesports.com',
      [('MÁQUINA ESPORTS', 'Foram 13 vitórias em 22 jogos e a 4ª melhor campanha da fase. No comando, o manager LORDCHRIS_-.', CARD_MAQ),
       ('MDB TEAM ES', 'Com 9 vitórias em 22 jogos, o MDB somou 33 pontos e garantiu a 6ª posição. No comando, MDB_jonatas.', CARD_MDB)],
      seed=1, hue=0)

frame(2, 'QUARTAS DE FINAL', 'MATÉRIA 2 DE 4',
      ['Máquina passa nos pênaltis;', 'MDB supera o Grêmio'], 74, 86,
      ['Duelo com a The Bronx termina sem gols e vai', 'às penalidades. MDB vence por 3 × 1.'],
      panel_quartas, 'Placares das quartas de final, em dois jogos. Dados: globalproesports.com',
      [('MÁQUINA ESPORTS', 'Dois jogos sem gols contra a The Bronx e decisão nas penalidades. A Máquina levou a melhor e avançou à semifinal.', None),
       ('MDB TEAM ES', 'Três gols contra um sobre o Grêmio no placar agregado. Vaga confirmada e caminho aberto para a semifinal.', None)],
      seed=2, hue=4)

frame(3, 'SEMIFINAIS', 'MATÉRIA 3 DE 4',
      ['Está definida', 'a grande final'], 80, 92,
      ['Máquina soma 6 × 0 no agregado; MDB passa', 'pelo Vikings Team Es com 2 × 0.'],
      panel_semis, 'Placares das semifinais, em dois jogos. Dados: globalproesports.com',
      [('MÁQUINA ESPORTS', 'Dois jogos, seis gols de saldo e vaga carimbada na decisão da Division Pro.', None),
       ('MDB TEAM ES', 'Vitória por 2 × 0 sobre o Vikings Team Es no agregado e presença garantida na final.', None)],
      seed=3, hue=8)


# ---------- capa final ----------
def capa():
    img = background(4, 12)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    y = masthead(d, w, 'EDIÇÃO DA FINAL')
    y += p(26)
    k = 'EDIÇÃO ESPECIAL  ·  A FINAL'
    kw = tw(d, k, cond(22, 'SemiBold')) + p(28)
    kicker(d, (w - kw) // 2, y, k)
    y += p(56)
    hs = 112
    while tw(d, 'MÁQUINA × MDB', head(hs)) > w - p(90):
        hs -= 2
    ctext(d, w // 2, y, 'MÁQUINA × MDB', head(hs), INK)
    y += p(hs * 1.22)
    ctext(d, w // 2, y, 'Quem chega como favorito?', headi(46, 'Bold'), PURPLE)
    y += p(78)
    # panel with crests + trophy
    ph = photo_panel(w - p(80), p(520))
    pd = ImageDraw.Draw(ph)
    pw = ph.width
    t = fit(TROF, h=p(430))
    glow_paste(ph, t, (pw // 2 - t.width // 2, p(40)), rad=26, alpha=110)
    for side, key, nm in [(-1, 'maquina', 'MÁQUINA ESPORTS'), (1, 'mdb', 'MDB TEAM ES')]:
        e = fit(ESC[key], h=p(230))
        cx = pw // 2 + side * p(300)
        glow_paste(ph, e, (cx - e.width // 2, p(120)), rad=18, alpha=100)
        ctext(pd, cx, p(372), nm, cond(24, 'SemiBold'), (240, 232, 252), track=2)
    y = photo_frame(pp, ph, p(40), y, 'A taça da Division Pro espera o campeão. Final em dois jogos, nesta quinta.')
    # info bar
    y += p(4)
    d.rectangle([p(40), y, w - p(40), y + p(74)], fill=INK)
    ctext(d, w // 2, y + p(12), 'QUINTA, 10/12  ·  22H10 E 22H40  ·  AO VIVO NA ULISSES TV', cond(32, 'SemiBold'), (250, 246, 236))
    y += p(100)
    ycols = y
    yend = columns(pp, d, y, reserve=p(200), fsz=21, cols=[
        ('A CAMPANHA DA MÁQUINA', 'Fase de ligas em 4º, com 42 pontos. Nas quartas, 0 × 0 com a The Bronx e classificação nos pênaltis. Na semi, 6 × 0 no agregado.', None),
        ('A CAMPANHA DO MDB', 'Fase de ligas em 6º, com 33 pontos. Nas quartas, 3 × 1 sobre o Grêmio. Na semi, 2 × 0 sobre o Vikings Team Es.', None)])
    foot(pp, d)
    # stamp (carimbo)
    st = Image.new('RGBA', (p(260), p(260)), (0, 0, 0, 0))  # carimbo
    sd = ImageDraw.Draw(st)
    c = (150, 30, 140, 215)
    sd.ellipse([p(8), p(8), p(252), p(252)], outline=c, width=p(7))
    sd.ellipse([p(26), p(26), p(234), p(234)], outline=c, width=p(3))
    ctext(sd, p(130), p(62), 'DIVISION PRO', cond(22, 'SemiBold'), c, track=2)
    ctext(sd, p(130), p(92), 'FINAL', head(58), c)
    ctext(sd, p(130), p(172), '10 · 12 · 2026', cond(20, 'Medium'), c, track=1)
    rough = Image.effect_noise(st.size, 70).point(lambda v: 255 if v > 95 else 0)
    st.putalpha(ImageChops.multiply(st.getchannel('A'), rough))
    st = st.rotate(-14, resample=Image.BICUBIC, expand=True)
    st = st.resize((int(st.width * 0.52), int(st.height * 0.52)), Image.LANCZOS)
    pp.alpha_composite(st, (w - p(40) - st.width + p(10), ycols + (yend - ycols - st.height) // 2))
    place_paper(img, pp)
    header(img)
    img = img.convert('RGB')
    img.save(OUT + 'quadro-4.png', optimize=True)
    img.resize((1080, 1920), Image.LANCZOS).save(OUT + 'quadro-4-1080.png', optimize=True)


capa()
print('ok')
