import sys; sys.path.insert(0, '/tmp/claude-0/-home-claude/5cc14160-6855-535c-b1a1-44441fb9d471/scratchpad/md')
from base import *
W, H = 3840, 2160
bg = fundo(W, H)
d = ImageDraw.Draw(bg)
# moldura fina
rrect(d, (40, 40, W - 40, H - 40), 40, outline=(255, 255, 255, 40), width=3)

# ---------- coluna esquerda ----------
L = 150
topo = fit(TOPO, (720, 200)); bg.alpha_composite(topo, (L, 140))
pw = pill(bg, L + 640, 470, '     AO VIVO  ·  SEG 14/12  ·  23H10', F(BXB, 70), WHITE, (220, 30, 52, 255), padx=70, h=140)
d.ellipse((L + 640 - pw / 2 + 70, 470 - 16, L + 640 - pw / 2 + 102, 470 + 16), fill=WHITE)
text(bg, (L, 700), 'Global Series · Fase de grupos', F(BCX, 118), GOLD2, 'ls', shadow=140)
gold_text(bg, (L - 10, 1180), 'MATCH', F(BCB, 500), 'ls')
gold_text(bg, (L - 10, 1680), 'DAY', F(BCB, 500), 'ls')
# troféu Global Series ao lado do título
tr = fit(TROF, (470, 860))
mw = tw('MATCH', F(BCB, 500))
logo_glow(bg, tr, (int(L + mw + 30), 800), col=(255, 190, 80, 110), r=60)
text(bg, (L, 1860), '2 JOGOS  ·  FASE DE GRUPOS  ·  11V11', F(BB, 64), SOFT, 'ls', sp=8, shadow=120)
d.line((L, 1905, L + 1580, 1905), fill=(255, 255, 255, 50), width=3)
text(bg, (L, 2010), 'NARRAÇÃO', F(BB, 52), (120, 220, 255, 255), 'ls', sp=8, shadow=0)
text(bg, (L + 360, 2010), 'JOSÉ AUGUSTO', F(BCB, 92), WHITE, 'ls', shadow=120)
fc = fit(FC, (420, 140)); bg.alpha_composite(fc, (L + 1580 - fc.width, 2015 - fc.height + 10))

# ---------- cards à direita ----------
X0, X1 = 1960, W - 130
def card(y0, j, hi):
    h = 760
    ov = Image.new('RGBA', bg.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    rrect(od, (X0, y0, X1, y0 + h), 46, fill=(10, 14, 44, 205), outline=(244, 196, 78, 230) if hi else (150, 130, 255, 200), width=6)
    bg.alpha_composite(ov)
    cx = (X0 + X1) // 2
    pill(bg, X0 + 170, y0, j['grupo'], F(BXB, 48), NAVY, GOLD if hi else (170, 150, 255, 255), padx=44, h=96, sp=4)
    pill(bg, X1 - 330, y0, j['tag'], F(BB, 42), GOLD2, (10, 14, 44, 255), padx=40, h=86, sp=3, outline=(244, 196, 78, 200))
    # escudos (mesmo tamanho) + nomes
    S = 330; ly = y0 + 120
    la = fit(LOGO[j['la']], (S, S)); lb = fit(LOGO[j['lb']], (S, S))
    logo_glow(bg, la, (X0 + 165 + (S - la.width) // 2, ly + (S - la.height) // 2), col=(255, 255, 255, 50))
    logo_glow(bg, lb, (X1 - 165 - S + (S - lb.width) // 2, ly + (S - lb.height) // 2), col=(255, 255, 255, 50))
    # horário
    pill(bg, cx, ly + S // 2, j['h'], F(BCB, 190), NAVY, GOLD if hi else (205, 190, 255, 255), padx=80, h=230)
    ny = ly + S + 120
    def nf(s_):
        z = 118
        while tw(s_, F(BCB, z)) > 500: z -= 2
        return F(BCB, z)
    text(bg, (X0 + 165 + S // 2, ny), j['a'], nf(j['a']), WHITE, 'ms', shadow=160)
    text(bg, (X1 - 165 - S // 2, ny), j['b'], nf(j['b']), WHITE, 'ms', shadow=160)
    text(bg, (cx, ny), '×', F(BCB, 110), GOLD, 'ms', shadow=120)
    text(bg, (cx, y0 + h - 50), 'GLOBAL SERIES · FC 27 · PRO CLUBS 11V11', F(BB, 46), SOFT, 'ms', sp=6, shadow=0)
card(260, JOGOS[0], True)
card(1200, JOGOS[1], False)

out = D + 'out/'; import os; os.makedirs(out, exist_ok=True)
bg = bg.convert('RGB')
bg.save(out + 'thumb-youtube-1412-4K-3840x2160.png')
bg.save(out + 'thumb-youtube-1412-4K-3840x2160.jpg', quality=93)
bg.resize((1280, 720), Image.LANCZOS).save(out + 'thumb-youtube-1412-1280x720.jpg', quality=92)
