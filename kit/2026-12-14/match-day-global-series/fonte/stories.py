import sys; sys.path.insert(0, '/tmp/claude-0/-home-claude/5cc14160-6855-535c-b1a1-44441fb9d471/scratchpad/md')
from base import *
W, H = 2160, 3840   # story 1080x1920 a 2x · meio livre y 1760-2040 · nada abaixo de y 3400

def base_story(seed):
    bg = fundo(W, H, t=seed * 0.21, seed=seed)
    tp = fit(TOPO, (760, 210)); bg.alpha_composite(tp, (W // 2 - tp.width // 2, 150))
    fc = fit(FC, (300, 100)); bg.alpha_composite(fc, (W - 120 - fc.width, 150 + tp.height // 2 - fc.height // 2))
    return bg

def nf(s, z, maxw, path=BCB):
    while tw(s, F(path, z)) > maxw: z -= 4
    return F(path, z)

def row(bg, y, j):
    d = ImageDraw.Draw(bg)
    ov = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((140, y, W - 140, y + 520), 44, fill=(10, 14, 44, 210), outline=(244, 196, 78, 220), width=6)
    bg.alpha_composite(ov)
    pill(bg, W // 2, y, 'GLOBAL SERIES · ' + j['grupo'], F(BXB, 46), NAVY, GOLD, padx=50, h=96, sp=6)
    for key, nm, cx in [(j['la'], j['a'], 470), (j['lb'], j['b'], W - 470)]:
        e = fit(LOGO[key], (260, 260)); logo_glow(bg, e, (cx - e.width // 2, y + 90 + (260 - e.height) // 2), col=(255, 255, 255, 50))
        text(bg, (cx, y + 455), nm, nf(nm, 96, 560), WHITE, 'ms', shadow=150)
    pill(bg, W // 2, y + 240, j['h'], F(BCB, 150), NAVY, GOLD, padx=70, h=190)

# ---------- Story 1 · aviso: hoje tem Global Series ----------
s1 = base_story(1)
pw = pill(s1, W // 2, 520, '     AO VIVO  ·  SEG 14/12  ·  23H10', F(BXB, 64), WHITE, (220, 30, 52, 255), padx=70, h=130)
ImageDraw.Draw(s1).ellipse((W // 2 - pw / 2 + 70, 505, W // 2 - pw / 2 + 100, 535), fill=WHITE)
gold_text(s1, (W // 2, 1000), 'HOJE TEM', F(BCB, 380), 'ms')
text(s1, (W // 2, 1250), 'GLOBAL SERIES', F(BCB, 250), WHITE, 'ms', shadow=200, gr=24)
tr = fit(TROF, (300, 420)); logo_glow(s1, tr, (W // 2 - tr.width // 2, 1300), col=(255, 190, 80, 120), r=50)
# meio livre 1760-2040
row(s1, 2120, JOGOS[0])
row(s1, 2760, JOGOS[1])
text(s1, (W // 2, 3360), 'NARRAÇÃO JOSÉ AUGUSTO  ·  CANAL ULISSES TV', F(BB, 54), SOFT, 'ms', sp=6, shadow=150)

# ---------- Stories 2 e 3 · confronto ----------
def confronto(j, n, seed):
    s = base_story(seed)
    pill(s, W // 2, 520, ('1º JOGO' if n == 1 else '2º JOGO') + '  ·  GLOBAL SERIES  ·  ' + j['grupo'], F(BXB, 56), NAVY, GOLD, padx=64, h=120, sp=6)
    for key, cx in [(j['la'], 560), (j['lb'], W - 560)]:
        e = fit(LOGO[key], (700, 700)); logo_glow(s, e, (cx - e.width // 2, 680 + (700 - e.height) // 2), col=(255, 210, 120, 80), r=50)
    gold_text(s, (W // 2, 1110), '×', F(BCB, 260), 'ms')
    text(s, (560, 1560), j['a'], nf(j['a'], 150, 900), WHITE, 'ms', shadow=190, gr=22)
    text(s, (W - 560, 1560), j['b'], nf(j['b'], 150, 900), WHITE, 'ms', shadow=190, gr=22)
    text(s, (W // 2, 1680), j['tag'], F(BB, 56), GOLD2, 'ms', sp=8, shadow=140)
    # meio livre 1760-2040
    tr = fit(TROF, (330, 520)); logo_glow(s, tr, (W // 2 - tr.width // 2, 2110), col=(255, 190, 80, 120), r=50)
    pill(s, W // 2, 2860, 'HOJE  ·  ' + j['h'], F(BCB, 220), NAVY, GOLD, padx=110, h=280)
    text(s, (W // 2, 3160), 'AO VIVO NO CANAL ULISSES TV', F(BXB, 70), WHITE, 'ms', sp=8, shadow=160)
    text(s, (W // 2, 3300), 'NARRAÇÃO JOSÉ AUGUSTO  ·  FC 27 PRO CLUBS 11V11', F(BB, 50), SOFT, 'ms', sp=6, shadow=150)
    return s

out = D + 'out/'
for nm, im in [('story-1-hoje-tem-global-series', s1), ('story-2-confronto-death-x-vasco', confronto(JOGOS[0], 1, 2)),
               ('story-3-confronto-nexus-x-eleven', confronto(JOGOS[1], 2, 3))]:
    im = im.convert('RGB'); im.save(out + nm + '-2160x3840.jpg', quality=94); im.resize((1080, 1920), Image.LANCZOS).save(out + nm + '-1080x1920.jpg', quality=93)
    print(nm)
