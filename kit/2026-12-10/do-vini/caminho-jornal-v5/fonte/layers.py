"""Camadas do Caminho ate a final (estilo jornal), a partir do gerar-quadros.py da Lia.
Saida: layers/<pagina>/<camada>.png em 1080x1920 (paper-space vira full-frame)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from PIL import Image, ImageDraw, ImageFilter, ImageChops

LY = BASE + '/layers/'


def blank():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def save(page, name, im):
    os.makedirs(LY + page, exist_ok=True)
    im.resize((1080, 1920), Image.LANCZOS).save(LY + f'{page}/{name}.png')


def paper_layer(pp):
    """papel + sombra, em full-frame"""
    img = blank()
    place_paper(img, pp)
    return img


def on_paper(draw_fn):
    """cria camada transparente no tamanho do papel, desenha e devolve full-frame"""
    w, h = PX1 - PX0, PY1 - PY0
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    draw_fn(lay, d)
    full = blank()
    full.alpha_composite(lay, (PX0, PY0))
    return full


def common(page, seed, hue):
    save(page, 'bg', background(seed, hue))


def header_layer():
    img = blank()
    header(img, top=True, fc_on=False)
    save('_comum', 'header', img)
    img = blank()
    header(img, top=False, fc_on=True)
    save('_comum', 'fc', img)
    sh = blank()
    ImageDraw.Draw(sh).rectangle([0, 0, W, p(150)], fill=(10, 4, 22, 150))
    save('_comum', 'topshade', sh.filter(ImageFilter.GaussianBlur(p(40))))


def materia(page, kick, kright, hl, hl_sz, hl_lh, sub, panel_fn, caption, cols, seed, hue):
    common(page, seed, hue)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    masthead(d, w, kright)
    foot(pp, d)
    save(page, 'paper', paper_layer(pp))
    # posicoes (mesma conta do frame() da Lia)
    tmp = Image.new('RGBA', pp.size)
    td = ImageDraw.Draw(tmp)
    y = masthead(td, w, kright) + p(26)
    kw = tw(td, kick, cond(22, 'SemiBold')) + p(28)
    ky = y
    save(page, 'kicker', on_paper(lambda L, D: kicker(D, (w - kw) // 2, ky, kick)))
    y += p(58)
    hy = y
    # cada linha da manchete separada
    sz, lh = hl_sz, hl_lh
    while max(tw(td, ln, head(sz)) for ln in hl) > w - p(90):
        sz -= 2; lh -= 2
    for i, ln in enumerate(hl):
        yy = hy + i * p(lh)
        save(page, f'hl{i}', on_paper(lambda L, D, yy=yy, ln=ln: ctext(D, w // 2, yy, ln, head(sz), INK)))
    y = hy + len(hl) * p(lh) + p(8)
    sy = y

    def subf(L, D):
        yy = sy
        for ln in sub:
            ctext(D, w // 2, yy, ln, headi(28, 'Regular'), (60, 52, 66)); yy += p(38)
    save(page, 'sub', on_paper(subf))
    y = sy + len(sub) * p(38) + p(18)
    py = y
    pw_ = w - p(80)
    bg_panel = panel_fn(pw_, content=False)
    content = panel_fn(pw_, content=True)

    def pbg(L, D):
        photo_frame(L, bg_panel, p(40), py, caption)
    save(page, 'panel', on_paper(pbg))
    save(page, 'panelc', on_paper(lambda L, D: L.alpha_composite(content, (p(40), py))))
    # retangulo do painel em coordenadas 1080
    with open(LY + f'{page}/panel.txt', 'w') as f:
        f.write(f'{(PX0 + p(40)) / S} {(PY0 + py) / S} {(PX0 + p(40) + pw_) / S} {(PY0 + py + bg_panel.height) / S}')
    y = py + bg_panel.height + p(34) + p(10)
    cy = y
    save(page, 'cols', on_paper(lambda L, D: columns(L, D, cy, cols)))


# ---------- paineis separados em fundo / conteudo ----------
def split_panel(draw_content, h):
    def fn(w, content):
        if not content:
            return photo_panel(w, h)
        ph = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(ph)
        draw_content(ph, d, w)
        return ph
    return fn


def c_ligas(ph, d, w):
    for side, key, pos, pts, vit in [(-1, 'maquina', '4', '42 PONTOS', '13 vitórias em 22 jogos'),
                                     (1, 'mdb', '6', '33 PONTOS', '9 vitórias em 22 jogos')]:
        cx = w // 2 + side * w // 4
        e = fit(ESC[key], h=p(150))
        glow_paste(ph, e, (cx - e.width // 2, p(24)), rad=16, alpha=90)
        ordinal(d, cx, p(176), pos, cond(104, 'Bold'), (255, 255, 255), cond(44, 'Bold'))
        ctext(d, cx, p(322), pts, cond(28, 'SemiBold'), GOLD_L, track=3)
        ctext(d, cx, p(362), vit, headi(22, 'Regular'), (225, 215, 245))
    hline(ph, w // 2, p(40), w // 2, ph.height - p(40), (233, 196, 106, 120))


def c_quartas(ph, d, w):
    score_row(d, ph, p(140), 'maquina', 'bronx', '0', '0', 'empate · vaga nos pênaltis', 'MÁQUINA', 'THE BRONX')
    hline(ph, p(60), ph.height // 2, w - p(60), ph.height // 2, (233, 196, 106, 110))
    score_row(d, ph, p(410), 'mdb', 'gremio', '3', '1', 'no agregado', 'MDB TEAM', 'GRÊMIO')


def c_semis(ph, d, w):
    rt = [('IDA  3 × 0', cond(34, 'SemiBold'), (255, 255, 255)),
          ('VOLTA  3 × 0', cond(34, 'SemiBold'), (255, 255, 255))]
    score_row(d, ph, p(140), 'maquina', None, '6 × 0', None, 'no agregado', 'MÁQUINA', None, right_text=rt)
    hline(ph, p(60), ph.height // 2, w - p(60), ph.height // 2, (233, 196, 106, 110))
    score_row(d, ph, p(410), 'mdb', 'vikings', '2', '0', 'no agregado', 'MDB TEAM', 'VIKINGS')


header_layer()
materia('m1', 'FASE DE LIGAS', 'MATÉRIA 1 DE 4',
        ['Máquina e MDB', 'garantem o mata-mata'], 74, 86,
        ['Máquina fecha a fase em 4º, com 42 pontos;', 'MDB fica com a 6ª vaga, com 33.'],
        split_panel(c_ligas, p(410)), 'Classificação final da fase de ligas da Division Pro. Dados: globalproesports.com',
        [('MÁQUINA ESPORTS', 'Foram 13 vitórias em 22 jogos e a 4ª melhor campanha da fase. No comando, o manager LORDCHRIS_-.', CARD_MAQ),
         ('MDB TEAM ES', 'Com 9 vitórias em 22 jogos, o MDB somou 33 pontos e garantiu a 6ª posição. No comando, MDB_jonatas.', CARD_MDB)],
        seed=1, hue=0)
materia('m2', 'QUARTAS DE FINAL', 'MATÉRIA 2 DE 4',
        ['Máquina passa nos pênaltis;', 'MDB supera o Grêmio'], 74, 86,
        ['Duelo com a The Bronx termina sem gols e vai', 'às penalidades. MDB vence por 3 × 1.'],
        split_panel(c_quartas, p(540)), 'Placares das quartas de final, em dois jogos. Dados: globalproesports.com',
        [('MÁQUINA ESPORTS', 'Dois jogos sem gols contra a The Bronx e decisão nas penalidades. A Máquina levou a melhor e avançou à semifinal.', None),
         ('MDB TEAM ES', 'Três gols contra um sobre o Grêmio no placar agregado. Vaga confirmada e caminho aberto para a semifinal.', None)],
        seed=2, hue=4)
materia('m3', 'SEMIFINAIS', 'MATÉRIA 3 DE 4',
        ['Está definida', 'a grande final'], 80, 92,
        ['Máquina soma 6 × 0 no agregado; MDB passa', 'pelo Vikings Team Es com 2 × 0.'],
        split_panel(c_semis, p(540)), 'Placares das semifinais, em dois jogos. Dados: globalproesports.com',
        [('MÁQUINA ESPORTS', 'Dois jogos, seis gols de saldo e vaga carimbada na decisão da Division Pro.', None),
         ('MDB TEAM ES', 'Vitória por 2 × 0 sobre o Vikings Team Es no agregado e presença garantida na final.', None)],
        seed=3, hue=8)


# ---------- capa ----------
def capa_layers():
    page = 'm4'
    common(page, 4, 12)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    y = masthead(d, w, 'EDIÇÃO DA FINAL')
    foot(pp, d)
    save(page, 'paper', paper_layer(pp))
    y += p(26)
    k = 'EDIÇÃO ESPECIAL  ·  A FINAL'
    kw = tw(d, k, cond(22, 'SemiBold')) + p(28)
    ky = y
    save(page, 'kicker', on_paper(lambda L, D: kicker(D, (w - kw) // 2, ky, k)))
    y += p(56)
    hs = 112
    while tw(d, 'MÁQUINA × MDB', head(hs)) > w - p(90):
        hs -= 2
    hy = y
    save(page, 'hl0', on_paper(lambda L, D: ctext(D, w // 2, hy, 'MÁQUINA × MDB', head(hs), INK)))
    y += p(hs * 1.22)
    sy = y
    save(page, 'sub', on_paper(lambda L, D: ctext(D, w // 2, sy, 'Quem chega como favorito?', headi(46, 'Bold'), PURPLE)))
    y += p(78)
    py = y
    ph = photo_panel(w - p(80), p(520))
    save(page, 'panel', on_paper(lambda L, D: photo_frame(L, ph, p(40), py, 'A taça da Division Pro espera o campeão. Final em dois jogos, hoje.')))
    pw = ph.width
    # conteudo: trofeu e escudos separados
    tro = Image.new('RGBA', ph.size, (0, 0, 0, 0))
    t = fit(TROF, h=p(430))
    glow_paste(tro, t, (pw // 2 - t.width // 2, p(40)), rad=26, alpha=110)
    save(page, 'trofeu', on_paper(lambda L, D: L.alpha_composite(tro, (p(40), py))))
    for side, key, nm in [(-1, 'maquina', 'MÁQUINA ESPORTS'), (1, 'mdb', 'MDB TEAM ES')]:
        es = Image.new('RGBA', ph.size, (0, 0, 0, 0))
        ed = ImageDraw.Draw(es)
        e = fit(ESC[key], h=p(180))
        cx = pw // 2 + side * p(300)
        glow_paste(es, e, (cx - e.width // 2, p(26)), rad=18, alpha=100)
        ctext(ed, cx, p(220), nm, cond(24, 'SemiBold'), (240, 232, 252), track=2)
        save(page, f'esc_{key}', on_paper(lambda L, D, es=es: L.alpha_composite(es, (p(40), py))))
    with open(LY + f'{page}/panel.txt', 'w') as f:
        f.write(f'{(PX0 + p(40)) / S} {(PY0 + py) / S} {(PX0 + p(40) + pw) / S} {(PY0 + py + ph.height) / S}')
    y = py + ph.height + p(34)
    y += p(4)
    by = y

    def bar(L, D):
        D.rectangle([p(40), by, w - p(40), by + p(74)], fill=INK)
        ctext(D, w // 2, by + p(12), 'FINAL É HOJE  ·  22H10 E 22H40  ·  AO VIVO NA ULISSES TV', cond(32, 'SemiBold'), (250, 246, 236))
    save(page, 'bar', on_paper(bar))
    y += p(100)
    ycols = y
    holder = {}

    def cols(L, D):
        holder['yend'] = columns(L, D, ycols, reserve=p(200), fsz=21, cols=[
            ('A CAMPANHA DA MÁQUINA', 'Fase de ligas em 4º, com 42 pontos. Nas quartas, 0 × 0 com a The Bronx e classificação nos pênaltis. Na semi, 6 × 0 no agregado.', None),
            ('A CAMPANHA DO MDB', 'Fase de ligas em 6º, com 33 pontos. Nas quartas, 3 × 1 sobre o Grêmio. Na semi, 2 × 0 sobre o Vikings Team Es.', None)])
    save(page, 'cols', on_paper(cols))
    yend = holder['yend']
    SZ = 232
    st = Image.new('RGBA', (p(SZ), p(SZ)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    c = (122, 18, 52, 217)  # vinho 85%
    sd.ellipse([p(6), p(6), p(SZ - 6), p(SZ - 6)], outline=c, width=p(8))
    sd.ellipse([p(22), p(22), p(SZ - 22), p(SZ - 22)], outline=c, width=p(3))
    ctext(sd, p(SZ / 2), p(52), 'DIVISION PRO', cond(22, 'SemiBold'), c, track=2)
    ctext(sd, p(SZ / 2), p(82), 'FINAL', head(62), c)
    ctext(sd, p(SZ / 2), p(170), 'É HOJE', cond(24, 'SemiBold'), c, track=3)
    rough = Image.effect_noise(st.size, 60).point(lambda v: 255 if v > 80 else 0)
    st.putalpha(ImageChops.multiply(st.getchannel('A'), rough))
    st = st.rotate(12, resample=Image.BICUBIC, expand=True)  # -12 graus (sentido horario)
    sx = p(40) + pw - st.width + p(6)
    sy2 = py + ph.height - st.height + p(14)
    save(page, 'stamp', on_paper(lambda L, D: L.alpha_composite(st, (sx, sy2))))
    with open(LY + f'{page}/stamp.txt', 'w') as f:
        f.write(f'{(PX0 + sx + st.width / 2) / S} {(PY0 + sy2 + st.height / 2) / S}')


capa_layers()


# ---------- abertura: edicao extra ----------
def abertura():
    page = 'm0'
    common(page, 7, 16)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    y = masthead(d, w, 'EDIÇÃO EXTRA')
    foot(pp, d)
    save(page, 'paper', paper_layer(pp))
    y += p(40)
    k = 'EDIÇÃO EXTRA  ·  DIVISION PRO'
    kw = tw(d, k, cond(26, 'SemiBold')) + p(28)
    ky = y

    def kk(L, D):
        f = cond(26, 'SemiBold')
        D.rectangle([(w - kw) // 2, ky, (w + kw) // 2, ky + p(46)], fill=PURPLE)
        D.text(((w - kw) // 2 + p(14), ky + p(3)), k, font=f, fill=(250, 246, 236))
    save(page, 'kicker', on_paper(kk))
    y += p(90)
    lines = ['O CAMINHO', 'ATÉ A FINAL']
    hs = 128
    while max(tw(d, ln, head(hs)) for ln in lines) > w - p(90):
        hs -= 2
    for i, ln in enumerate(lines):
        yy = y + i * p(hs * 1.08)
        save(page, f'hl{i}', on_paper(lambda L, D, yy=yy, ln=ln: ctext(D, w // 2, yy, ln, head(hs), INK)))
    y += len(lines) * p(hs * 1.08) + p(14)
    sy = y
    save(page, 'sub', on_paper(lambda L, D: ctext(D, w // 2, sy, 'Fase de ligas, quartas e semifinais em 4 páginas', headi(32, 'Regular'), (60, 52, 66))))
    y += p(70)
    py = y
    ph = photo_panel(w - p(80), p(620))
    save(page, 'panel', on_paper(lambda L, D: photo_frame(L, ph, p(40), py, 'Máquina Esports e MDB Team ES decidem a Division Pro hoje.')))
    pw = ph.width
    for side, key, nm in [(-1, 'maquina', 'MÁQUINA ESPORTS'), (1, 'mdb', 'MDB TEAM ES')]:
        es = Image.new('RGBA', ph.size, (0, 0, 0, 0))
        ed = ImageDraw.Draw(es)
        e = fit(ESC[key], h=p(300))
        cx = pw // 2 + side * p(230)
        glow_paste(es, e, (cx - e.width // 2, p(110)), rad=20, alpha=110)
        ctext(ed, cx, p(450), nm, cond(28, 'SemiBold'), (240, 232, 252), track=2)
        save(page, f'esc_{key}', on_paper(lambda L, D, es=es: L.alpha_composite(es, (p(40), py))))
    vs = Image.new('RGBA', ph.size, (0, 0, 0, 0))
    ctext(ImageDraw.Draw(vs), pw // 2, p(210), '×', head(120), GOLD_L)
    save(page, 'vs', on_paper(lambda L, D: L.alpha_composite(vs, (p(40), py))))
    with open(LY + f'{page}/panel.txt', 'w') as f:
        f.write(f'{(PX0 + p(40)) / S} {(PY0 + py) / S} {(PX0 + p(40) + pw) / S} {(PY0 + py + ph.height) / S}')


abertura()


# ---------- fecho ----------
def fecho():
    page = 'm5'
    common(page, 9, 6)
    img = blank()
    d = ImageDraw.Draw(img)
    ctext(d, W // 2, p(700), 'Participe da maior comunidade', headi(54, 'SemiBold'), (240, 232, 252))
    ctext(d, W // 2, p(770), 'de Clubs do Brasil', headi(54, 'SemiBold'), (240, 232, 252))
    save(page, 'txt1', img)
    img = blank()
    d = ImageDraw.Draw(img)
    ctext(d, W // 2, p(870), 'VEM PRA GLOBAL', cond(120, 'Bold'), GOLD_L, track=4)
    save(page, 'txt2', img)
    m = blank()
    ImageDraw.Draw(m).rounded_rectangle([p(40), p(820), W - p(40), p(1060)], radius=p(60), fill=(8, 4, 18, 102))
    save(page, 'mask', m.filter(ImageFilter.GaussianBlur(p(30))))
    img = blank()
    d = ImageDraw.Draw(img)
    g = fit(LOGO_G, h=p(110))
    u = fit(LOGO_U, h=p(150))
    f = cond(26, 'Medium')
    gx = W // 2 - p(250) - g.width // 2
    ux = W // 2 + p(250) - u.width // 2
    ctext(d, W // 2 - p(250), p(1130), 'REALIZAÇÃO', f, (200, 190, 220), track=4)
    ctext(d, W // 2 + p(250), p(1130), 'APOIO', f, (200, 190, 220), track=4)
    img.alpha_composite(g, (gx, p(1260) - g.height // 2))
    img.alpha_composite(u, (ux, p(1260) - u.height // 2))
    d.rectangle([W // 2 - p(1), p(1150), W // 2 + p(1), p(1340)], fill=GOLD_L)
    ctext(d, W // 2, p(1430), 'globalproesports.com', headi(34, 'SemiBold'), (240, 232, 252))
    save(page, 'logos', img)



# ---------- fecho novo (Cal7 02:19): jornal girando + VEM PRA GLOBAL ----------
def fecho_jornal():
    page = 'm6'
    common(page, 11, 10)
    pp = paper()
    d = ImageDraw.Draw(pp)
    w = pp.width
    y = masthead(d, w, 'EDIÇÃO EXTRA')
    foot(pp, d)
    y += p(30)
    k = 'EDIÇÃO EXTRA  ·  CONVOCAÇÃO'
    kw = tw(d, k, cond(26, 'SemiBold')) + p(28)
    d.rectangle([(w - kw) // 2, y, (w + kw) // 2, y + p(46)], fill=PURPLE)
    d.text(((w - kw) // 2 + p(14), y + p(3)), k, font=cond(26, 'SemiBold'), fill=(250, 246, 236))
    y += p(80)
    hs = 170
    while tw(d, 'VEM PRA', head(hs)) > w - p(90):
        hs -= 2
    ctext(d, w // 2, y, 'VEM PRA', head(hs), INK)
    y += p(hs * 1.05)
    ctext(d, w // 2, y, 'GLOBAL', head(hs), PURPLE)
    y += p(hs * 1.12)
    ctext(d, w // 2, y, 'Participe da maior comunidade', headi(40, 'SemiBold'), (60, 52, 66))
    ctext(d, w // 2, y + p(52), 'de Clubs do Brasil', headi(40, 'SemiBold'), (60, 52, 66))
    y += p(130)
    ph = photo_panel(w - p(80), p(410))
    pd = ImageDraw.Draw(ph)
    pw = ph.width
    g = fit(LOGO_G, h=p(100))
    u = fit(LOGO_U, h=p(150))
    f = cond(24, 'Medium')
    ctext(pd, p(180), p(70), 'REALIZAÇÃO', f, (220, 210, 240), track=4)
    ctext(pd, p(470), p(70), 'APOIO', f, (220, 210, 240), track=4)
    ph.alpha_composite(g, (p(180) - g.width // 2, p(225) - g.height // 2))
    ph.alpha_composite(u, (p(470) - u.width // 2, p(225) - u.height // 2))
    pd.rectangle([p(324), p(60), p(326), p(370)], fill=GOLD_L)
    pd.rectangle([p(604), p(60), p(605), p(370)], fill=(233, 196, 106, 90))
    py = y
    photo_frame(pp, ph, p(40), py, 'Inscrições abertas em globalproesports.com')
    save(page, 'full', paper_layer(pp))
    # carimbo
    SZ = 250
    st = Image.new('RGBA', (p(SZ), p(SZ)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    c = (233, 196, 106, 235)
    sd.ellipse([p(6), p(6), p(SZ - 6), p(SZ - 6)], outline=c, width=p(8))
    sd.ellipse([p(22), p(22), p(SZ - 22), p(SZ - 22)], outline=c, width=p(3))
    ctext(sd, p(SZ / 2), p(56), 'A FINAL', cond(26, 'SemiBold'), c, track=3)
    ctext(sd, p(SZ / 2), p(86), 'É HOJE', head(54), c)
    ctext(sd, p(SZ / 2), p(166), '22H10  ·  22H40', cond(22, 'SemiBold'), c, track=1)
    rough = Image.effect_noise(st.size, 60).point(lambda v: 255 if v > 80 else 0)
    st.putalpha(ImageChops.multiply(st.getchannel('A'), rough))
    st = st.rotate(12, resample=Image.BICUBIC, expand=True)
    sx, sy = p(40) + p(740) - st.width // 2, py + p(205) - st.height // 2
    save(page, 'stamp', on_paper(lambda L, D: L.alpha_composite(st, (sx, sy))))
    with open(LY + f'{page}/stamp.txt', 'w') as fo:
        fo.write(f'{(PX0 + sx + st.width / 2) / S} {(PY0 + sy + st.height / 2) / S}')


fecho_jornal()


# ---------- assinatura final (Cal7): ARQUIBANCADA GLOBAL + Realizacao | Apoio ----------
def assinatura():
    page = 'm7'
    img = blank(); d = ImageDraw.Draw(img)
    ctext(d, W // 2, p(690), 'O JORNAL DA GLOBAL PRO ESPORTS', cond(30, 'Medium'), (220, 208, 240), track=8)
    save(page, 'kick', img)
    img = blank(); d = ImageDraw.Draw(img)
    sz = 150
    while tw(d, 'Arquibancada Global', blackletter(sz)) > W - p(90):
        sz -= 2
    ctext(d, W // 2, p(760), 'Arquibancada Global', blackletter(sz), (246, 240, 226))
    save(page, 'title', img)
    img = blank(); d = ImageDraw.Draw(img)
    d.rectangle([p(90), p(990), W - p(90), p(994)], fill=GOLD_L)
    d.rectangle([p(90), p(1004), W - p(90), p(1005)], fill=GOLD_L)
    save(page, 'rule', img)
    g = fit(LOGO_G, h=p(120)); u = fit(LOGO_U, h=p(180))
    f = cond(30, 'Medium')
    for key, cx, lab, lg in [('left', W // 2 - p(240), 'REALIZAÇÃO', g), ('right', W // 2 + p(240), 'APOIO', u)]:
        img = blank(); d = ImageDraw.Draw(img)
        ctext(d, cx, p(1090), lab, f, (200, 190, 220), track=6)
        img.alpha_composite(lg, (cx - lg.width // 2, p(1260) - lg.height // 2))
        save(page, key, img)
    img = blank(); d = ImageDraw.Draw(img)
    d.rectangle([W // 2 - p(1), p(1100), W // 2 + p(1), p(1360)], fill=GOLD_L)
    ctext(d, W // 2, p(1450), 'globalproesports.com', headi(36, 'SemiBold'), (240, 232, 252))
    save(page, 'div', img)


assinatura()
print('layers ok')
