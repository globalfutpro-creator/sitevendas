from ext import *
W, H = 3840, 2160
bg = fundo(W, H); d = ImageDraw.Draw(bg)
rrect(d, (40, 40, W - 40, H - 40), 40, outline=(255, 255, 255, 40), width=3)
L = 150
topo = fit(TOPO, (720, 200)); bg.alpha_composite(topo, (L, 140))
pw = pill(bg, L + 640, 470, '     AO VIVO  ·  SEG 14/12  ·  22H10', F(BXB, 70), WHITE, (220, 30, 52, 255), padx=70, h=140)
d.ellipse((L + 640 - pw / 2 + 70, 470 - 16, L + 640 - pw / 2 + 102, 470 + 16), fill=WHITE)
text(bg, (L, 700), 'Semi-Pro', F(BCX, 118), SILV2, 'ls', shadow=140)
text(bg, (L + tw('Semi-Pro ', F(BCX, 118)), 700), '+ Global Series', F(BCX, 118), GOLD2, 'ls', shadow=140)
gold_text(bg, (L - 10, 1180), 'MATCH', F(BCB, 500), 'ls')
gold_text(bg, (L - 10, 1680), 'DAY', F(BCB, 500), 'ls')
mw = tw('MATCH', F(BCB, 500))
# dois troféus, cada campeonato com o seu (prata Semi-Pro + ouro Global Series)
ts = fit(TROF_S, (280, 560)); tg = fit(TROF, (330, 760))
x0 = int(1900 - ts.width - tg.width + 40)
logo_glow(bg, ts, (x0, 1700 - ts.height), col=(150, 220, 255, 110), r=55)
logo_glow(bg, tg, (x0 + ts.width - 40, 1700 - tg.height), col=(255, 190, 80, 110), r=60)
text(bg, (L, 1860), '4 JOGOS  ·  2 CAMPEONATOS  ·  11V11', F(BB, 64), SOFT, 'ls', sp=8, shadow=120)
d.line((L, 1905, L + 1580, 1905), fill=(255, 255, 255, 50), width=3)
text(bg, (L, 2010), 'NARRAÇÃO', F(BB, 52), (120, 220, 255, 255), 'ls', sp=8, shadow=0)
text(bg, (L + 360, 2010), 'JOSÉ AUGUSTO', F(BCB, 92), WHITE, 'ls', shadow=120)
fc = fit(FC, (420, 140)); bg.alpha_composite(fc, (L + 1580 - fc.width, 2015 - fc.height + 10))

X0, X1 = 1960, W - 130
def secao(y0, jogos, c):
    C = CAMP[c]; h = 900
    ov = Image.new('RGBA', bg.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    rrect(od, (X0, y0, X1, y0 + h), 46, fill=(10, 14, 44, 205), outline=C['borda'], width=6)
    od.line((X0 + 60, y0 + h // 2 + 10, X1 - 60, y0 + h // 2 + 10), fill=(255, 255, 255, 45), width=3)
    bg.alpha_composite(ov)
    # cabeçalho: mini troféu + nome do campeonato
    hw = pill(bg, X0 + 360, y0, '      ' + C['nome'], F(BXB, 50), NAVY, C['cor'], padx=50, h=104, sp=5)
    mt = fit(C['trof'], (64, 84)); bg.alpha_composite(mt, (int(X0 + 360 - hw / 2 + 44), y0 - mt.height // 2))
    pill(bg, X1 - 300, y0, C['fase'], F(BB, 40), C['cor2'], (10, 14, 44, 255), padx=40, h=84, sp=3, outline=C['borda'])
    cx = (X0 + X1) // 2
    for k, j in enumerate(jogos):
        ry = y0 + 70 + k * 440
        S = 260; ly = ry + 10
        for key, lx in [(j['la'], X0 + 170), (j['lb'], X1 - 170 - S)]:
            e = fit(LOGO[key], (S, S)); logo_glow(bg, e, (lx + (S - e.width) // 2, ly + (S - e.height) // 2), col=(255, 255, 255, 50))
        pill(bg, cx, ly + S // 2 - 30, j['h'], F(BCB, 160), NAVY, C['cor'], padx=70, h=200)
        text(bg, (cx, ly + S - 8), j['tag'], F(BB, 36), C['cor2'], 'ms', sp=5, shadow=120)
        ny = ly + S + 112
        def nf(s_):
            z = 100
            while tw(s_, F(BCB, z)) > 560: z -= 2
            return F(BCB, z)
        text(bg, (X0 + 170 + S // 2, ny), j['a'], nf(j['a']), WHITE, 'ms', shadow=160)
        text(bg, (X1 - 170 - S // 2, ny), j['b'], nf(j['b']), WHITE, 'ms', shadow=160)
        text(bg, (cx, ny - 20), '×', F(BCB, 110), C['cor'], 'ms', shadow=120)
secao(150, SEMI, 'semi')
secao(1170, JOGOS, 'gs')
out = D + 'out/'; import os; os.makedirs(out, exist_ok=True)
bg = bg.convert('RGB')
bg.save(out + 'thumb-youtube-1412-4K-3840x2160.png')
bg.save(out + 'thumb-youtube-1412-4K-3840x2160.jpg', quality=93)
bg.resize((1280, 720), Image.LANCZOS).save(out + 'thumb-youtube-1412-1280x720.jpg', quality=92)
