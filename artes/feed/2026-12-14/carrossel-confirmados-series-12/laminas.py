# Carrossel CONFIRMADOS DA GLOBAL SERIES - FC 27 · 5 lâminas 2160x2700 (1080x1350 a 2x)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W, H = 2160, 2700
S = '/tmp/claude-0/-home-claude/8a41227a-c0e9-5549-8f20-6f57877114d3/scratchpad/cs/'
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
IXB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
IB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
ISB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
IM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
PF = S + 'fonts/pf.woff'
GOLD = (246, 200, 80, 255); WHITE = (255, 255, 255, 255); SOFT = (214, 204, 240, 255)

def F(p, s): return ImageFont.truetype(p, s)
def load(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getbbox())
def fit(im, w=None, h=None, box=None):
    if box:
        k = min(box[0] / im.width, box[1] / im.height)
        return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    if w: return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

TOP = fit(load(S + 'work/05-topo-global-ulisses-4k.png'), w=700)
FC = fit(load(S + 'work/selo-fc27.png'), w=270)
TROF = load(S + 'logos/trophy.webp')
TEAMS = [('DEATH ES', 'death-es', 'A'), ('ELEVEN STARS FP', 'eleven-stars-fp', 'B'), ('KV ES', 'kv-es', 'C'),
         ('KV VARZELONA', 'kv-varzelona', 'C'), ('MAQUINA ESPORTS', 'maquina-esports', 'A'), ('MORRO ALTO FC', 'morro-alto-fc', 'B'),
         ('MVL ES', 'mvl-es', 'A'), ('NEXUS SAF', 'nexus-saf', 'B'), ('ONZE21', 'onze21', 'C'), ('SKULLPTOR', 'skullptor', 'B'),
         ('SPARTACUS ES', 'spartacus-es', 'C'), ('VASCO ESPORTS', 'vasco-esports', 'A')]
LOGO = {k: load(S + f'logos/{k}.png') for _, k, _g in TEAMS}

def header(bg):
    # Global | Ulisses TV centralizado no topo; FC27 oficial no canto superior direito
    bg.alpha_composite(TOP, (W // 2 - TOP.width // 2, 130))
    bg.alpha_composite(FC, (W - 130 - FC.width, 130 + TOP.height // 2 - FC.height // 2))

def glow_layer(bg, draw_fn, color, r):
    m = Image.new('L', bg.size, 0); draw_fn(ImageDraw.Draw(m))
    g = Image.new('RGBA', bg.size, (0, 0, 0, 0)); g.paste(color, (0, 0), m)
    bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))

def text(bg, xy, s, font, fill, anchor='la', shadow=200, gr=20, spacing=0):
    if spacing:
        return spaced(bg, xy, s, font, fill, anchor, spacing, shadow, gr)
    if shadow:
        glow_layer(bg, lambda d: d.text(xy, s, font=font, fill=255, anchor=anchor), (0, 0, 0, shadow), gr)
    ImageDraw.Draw(bg).text(xy, s, font=font, fill=fill, anchor=anchor)

def spaced(bg, xy, s, font, fill, anchor, sp, shadow, gr):
    d = ImageDraw.Draw(bg)
    ws = [d.textlength(c, font=font) for c in s]; tw = sum(ws) + sp * (len(s) - 1)
    x, y = xy
    if anchor[0] == 'm': x -= tw / 2
    elif anchor[0] == 'r': x -= tw
    va = 'l' + anchor[1]
    def dr(dd, f):
        cx = x
        for c, w_ in zip(s, ws):
            dd.text((cx, y), c, font=font, fill=f, anchor=va); cx += w_ + sp
    if shadow: glow_layer(bg, lambda dd: dr(dd, 255), (0, 0, 0, shadow), gr)
    dr(d, fill)
    return tw

def gold_fill(bg, s, font, xy, anchor, top=(255, 238, 160), bot=(236, 160, 30), glow=(255, 170, 50, 90)):
    m = Image.new('L', bg.size, 0); dm = ImageDraw.Draw(m); dm.text(xy, s, font=font, fill=255, anchor=anchor)
    bb = m.getbbox()
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 220), (0, 0), m)
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    if glow:
        gl = Image.new('RGBA', bg.size, (0, 0, 0, 0)); gl.paste(glow, (0, 0), m)
        bg.alpha_composite(gl.filter(ImageFilter.GaussianBlur(36)))
    g = np.zeros((bg.height, bg.width, 4), np.uint8)
    y0, y1 = bb[1], bb[3]
    tt = np.clip((np.arange(bg.height) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    col = np.array(top) * (1 - tt) + np.array(bot) * tt
    g[..., :3] = col[:, None, :].astype(np.uint8)
    g[..., 3] = np.asarray(m)
    bg.alpha_composite(Image.fromarray(g))
    return bb

def shadow_paste(bg, im, xy, a=170, r=28, dy=14):
    pad = r * 3
    sh = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    sh.paste((0, 0, 0, a), (pad, pad), im.split()[3])
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r)), (xy[0] - pad, xy[1] - pad + dy))
    bg.alpha_composite(im, xy)

def trophy(bg, h, cx, top_y, halo=(150, 90, 255, 120)):
    t = fit(TROF, h=h)
    x = cx - t.width // 2
    # halo suave atrás (sem raios)
    hl = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse((cx - t.width * 0.62, top_y + h * 0.05, cx + t.width * 0.62, top_y + h * 0.62), fill=halo)
    bg.alpha_composite(hl.filter(ImageFilter.GaussianBlur(90)))
    # reflexo no piso
    ref = t.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, t.width, int(t.height * 0.28)))
    a = np.asarray(ref).copy().astype(np.float32)
    fade = np.linspace(0.22, 0, ref.height)[:, None]
    a[..., 3] *= fade
    bg.alpha_composite(Image.fromarray(a.astype(np.uint8)), (x, top_y + h + 6))
    shadow_paste(bg, t, (x, top_y), a=150, r=34)
    return t

def glass(bg, box, rad=46, fill=(255, 255, 255, 20), line=(255, 255, 255, 60), gold_top=False):
    x0, y0, x1, y1 = box
    # blur do fundo por trás (vidro)
    reg = bg.crop(box).filter(ImageFilter.GaussianBlur(24))
    m = Image.new('L', reg.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, reg.width - 1, reg.height - 1), rad, fill=255)
    bg.paste(reg, (x0, y0), m)
    ov = Image.new('RGBA', bg.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, rad, fill=fill, outline=line, width=3)
    if gold_top:
        d.rounded_rectangle((x0 + rad, y0 - 2, x1 - rad, y0 + 4), 3, fill=(246, 200, 80, 230))
    bg.alpha_composite(ov)

def pill(bg, cx, cy, s, font, fg=(28, 14, 52, 255), bgc=None, padx=46, h=None):
    d = ImageDraw.Draw(bg); tw = d.textlength(s, font=font)
    h = h or int(font.size * 1.9)
    box = (cx - tw / 2 - padx, cy - h / 2, cx + tw / 2 + padx, cy + h / 2)
    g = Image.new('RGBA', bg.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.rounded_rectangle(box, h // 2, fill=(255, 190, 60, 120))
    bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    # degradê dourado
    mm = Image.new('L', bg.size, 0); ImageDraw.Draw(mm).rounded_rectangle(box, h // 2, fill=255)
    arr = np.zeros((bg.height, bg.width, 4), np.uint8)
    y0, y1 = int(box[1]), int(box[3])
    tt = np.clip((np.arange(bg.height) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    col = np.array([255, 232, 150]) * (1 - tt) + np.array([232, 162, 36]) * tt
    arr[..., :3] = col[:, None, :].astype(np.uint8); arr[..., 3] = np.asarray(mm)
    bg.alpha_composite(Image.fromarray(arr))
    ImageDraw.Draw(bg).text((cx, cy), s, font=font, fill=fg, anchor='mm')

def crest_card(bg, box, name, key, logo_box, grp=None):
    glass(bg, box, rad=44, gold_top=True)
    x0, y0, x1, y1 = box; cx = (x0 + x1) // 2
    lg = fit(LOGO[key], box=logo_box)
    # todos os escudos no MESMO quadro (centro óptico igual)
    area_cy = y0 + 60 + logo_box[1] // 2 + 20
    shadow_paste(bg, lg, (cx - lg.width // 2, area_cy - lg.height // 2), a=170, r=22)
    f = F(IXB, 52 if len(name) <= 13 else 46)
    text(bg, (cx, y1 - 112), name, f, WHITE, 'mm', shadow=150, gr=12)
    if grp: spaced(bg, (cx, y1 - 50), 'GRUPO ' + grp, F(IXB, 34), GOLD, 'mm', 10, 0, 0)

def footer_line(bg, y, s, font=None, fill=SOFT):
    text(bg, (W // 2, y), s, font or F(ISB, 44), fill, 'mm', shadow=150, gr=12)

def save(bg, name, out):
    rgb = bg.convert('RGB')
    rgb.save(f'{out}/{name}-2160x2700.jpg', quality=94)
    rgb.resize((1080, 1350), Image.LANCZOS).save(f'{out}/{name}-1080x1350.jpg', quality=93)

def bg_of(i): return Image.open(S + f'work/fundo-l{i}.png').convert('RGBA')

# ---------------- LÂMINA 1 · CAPA ----------------
def capa(bg=None, draw_trophy=True):
    bg = bg or bg_of(1); header(bg)
    # coluna de texto à esquerda, troféu à direita (troféu ao lado do título)
    x = 150
    spaced(bg, (x, 560), 'GLOBAL SERIES · FC 27', F(IXB, 50), GOLD, 'ls', 14, 160, 12)
    text(bg, (x - 6, 600), 'JÁ ESTÃO', F(ANTON, 300), WHITE, 'la', shadow=220, gr=30)
    text(bg, (x - 6, 930), 'DENTRO.', F(ANTON, 300), WHITE, 'la', shadow=220, gr=30)
    gold_fill(bg, 'Os confirmados', F(PF, 100), (x, 1405), 'ls')
    gold_fill(bg, 'da Global Series', F(PF, 100), (x, 1530), 'ls')
    if draw_trophy:
        trophy(bg, 1260, 1660, 420)
    # faixa de escudos (todos do mesmo tamanho), centrada
    n = len(TEAMS); cell = 140; gap = 12; tw = n * cell + (n - 1) * gap
    x0 = (W - tw) // 2; y = 1880
    glass(bg, (x0 - 40, y - 40, x0 + tw + 40, y + cell + 40), rad=50)
    for k, (_, key, _g) in enumerate(TEAMS):
        lg = fit(LOGO[key], box=(cell - 20, cell - 20))
        cx = x0 + k * (cell + gap) + cell // 2
        shadow_paste(bg, lg, (cx - lg.width // 2, y + cell // 2 - lg.height // 2), a=150, r=14, dy=8)
    text(bg, (W // 2, 2240), 'QUEM LEVA A TAÇA? COMENTA O SEU PALPITE', F(IXB, 54), WHITE, 'mm', shadow=170, gr=14)
    pill(bg, W // 2, 2400, 'ARRASTA E CONHEÇA AS EQUIPES  ›', F(IXB, 44))
    return bg

# ---------------- LÂMINAS 2 e 3 · ESCUDOS ----------------
def grade(idx, teams, title, sub):
    bg = bg_of(idx); header(bg)
    # título com troféu ao lado
    t = fit(TROF, h=380)
    f = F(ANTON, 190); d = ImageDraw.Draw(bg)
    tw = d.textlength(title, font=f); total = tw + 50 + t.width
    x0 = (W - total) / 2
    text(bg, (x0, 560), title, f, WHITE, 'lm', shadow=220, gr=28)
    shadow_paste(bg, t, (int(x0 + tw + 50), 560 - t.height // 2 - 10), a=150, r=24)
    gold_fill(bg, sub, F(PF, 86), (W // 2, 820), 'mm')
    cw, ch, gx, gy = 560, 700, 60, 60
    rows = [teams[:3], teams[3:]]
    y = 1000
    for row in rows:
        rw = len(row) * cw + (len(row) - 1) * gx
        x = (W - rw) // 2
        for name, key, grp in row:
            crest_card(bg, (x, y, x + cw, y + ch), name, key, (400, 400), grp)
            x += cw + gx
        y += ch + gy
    return bg

# ---------------- LÂMINA 4 · PREMIAÇÃO ----------------
def premiacao():
    bg = bg_of(4); header(bg)
    spaced(bg, (W // 2, 480), 'GLOBAL SERIES · FC 27', F(IXB, 50), GOLD, 'ms', 14, 160, 12)
    text(bg, (W // 2, 670), 'PREMIAÇÃO', F(ANTON, 230), WHITE, 'mm', shadow=220, gr=28)
    # troféu ao lado do valor
    t = trophy(bg, 980, 560, 860, halo=(255, 80, 160, 110))
    gold_fill(bg, 'R$ 545,22', F(ANTON, 300), (1450, 1260), 'mm')
    text(bg, (1450, 1470), 'em dinheiro + planos', F(PF, 70), SOFT, 'mm', shadow=150, gr=12)
    # bloco de premiação
    box = (150, 1960, W - 150, 2330)
    glass(bg, box, rad=46, gold_top=True)
    cols = [('CAMPEÃO', 'R$ 381,65', '+ Coach Pro · 1 mês'), ('VICE', 'R$ 163,57', '+ Plano Pro · 1 mês'),
            ('DESTAQUE', 'Plano Pro', '1 mês')]
    cw = (box[2] - box[0]) / 3
    for k, (a, b, c) in enumerate(cols):
        cx = box[0] + cw * k + cw / 2
        spaced(bg, (cx, 2040), a, F(IXB, 40), GOLD, 'mm', 8, 0, 0)
        text(bg, (cx, 2140), b, F(ANTON, 96), WHITE, 'mm', shadow=120, gr=10)
        text(bg, (cx, 2250), c, F(ISB, 38), SOFT, 'mm', shadow=0)
        if k: ImageDraw.Draw(bg).line((box[0] + cw * k, 2010, box[0] + cw * k, 2290), fill=(255, 255, 255, 50), width=3)
    footer_line(bg, 2420, 'Premiação: 65% das inscrições das 12 equipes confirmadas. Planos ativos na conta, sem troca por dinheiro.', F(IM, 34))
    footer_line(bg, 2470, 'Pix ao manager em até 7 dias após a final · consulte o regulamento', F(IM, 34))
    return bg

# ---------------- LÂMINA 5 · FECHO / CTA ----------------
def fecho():
    bg = bg_of(5); header(bg)
    trophy(bg, 1080, W // 2 - 0, 380, halo=(170, 90, 255, 130))
    text(bg, (W // 2, 1690), 'A BOLA ROLA HOJE', F(ANTON, 190), WHITE, 'mm', shadow=230, gr=30)
    gold_fill(bg, '12 equipes, 3 grupos, uma taça.', F(PF, 100), (W // 2, 1880), 'mm')
    # info em 3 blocos alinhados
    box = (150, 1990, W - 150, 2250)
    glass(bg, box, rad=46)
    cols = [('INÍCIO', 'SEG · 14/12'), ('HORÁRIOS', '23H10 E 23H40'), ('JOGOS', 'SEG · TER · QUI')]
    cw = (box[2] - box[0]) / 3
    for k, (a, b) in enumerate(cols):
        cx = box[0] + cw * k + cw / 2
        spaced(bg, (cx, 2070), a, F(IXB, 38), GOLD, 'mm', 8, 0, 0)
        text(bg, (cx, 2165), b, F(ANTON, 84), WHITE, 'mm', shadow=120, gr=10)
        if k: ImageDraw.Draw(bg).line((box[0] + cw * k, 2030, box[0] + cw * k, 2210), fill=(255, 255, 255, 50), width=3)
    pill(bg, W // 2, 2380, 'AO VIVO NA @ULISSESCOSTATV · 23H10', F(IXB, 46))
    return bg

if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    save(capa(), '01-capa-confirmados-series', out)
    save(grade(2, TEAMS[:6], 'CONFIRMADOS', 'Global Series · FC 27'), '02-confirmados-parte-1', out)
    save(grade(3, TEAMS[6:], 'CONFIRMADOS', 'Garantiram a vaga na Series'), '03-confirmados-parte-2', out)
    save(premiacao(), '04-premiacao-series', out)
    save(fecho(), '05-estreia-series', out)
    print('ok')
