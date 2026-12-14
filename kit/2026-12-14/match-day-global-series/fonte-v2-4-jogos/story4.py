from ext import *
W, H = 2160, 3840   # 1080x1920 a 2x · meio livre y 1760-2040 · nada abaixo de y 3400
s = fundo(W, H, t=0.21, seed=1)
tp = fit(TOPO, (760, 210)); s.alpha_composite(tp, (W // 2 - tp.width // 2, 150))
fc = fit(FC, (300, 100)); s.alpha_composite(fc, (W - 120 - fc.width, 150 + tp.height // 2 - fc.height // 2))
pw = pill(s, W // 2, 500, '     AO VIVO  ·  SEG 14/12  ·  A PARTIR DAS 22H10', F(BXB, 56), WHITE, (220, 30, 52, 255), padx=64, h=118)
ImageDraw.Draw(s).ellipse((W // 2 - pw / 2 + 64, 486, W // 2 - pw / 2 + 92, 514), fill=WHITE)
gold_text(s, (W // 2, 800), 'HOJE TEM MATCH DAY', F(BCB, 220), 'ms')
def nf(t, z, mw):
    while tw(t, F(BCB, z)) > mw: z -= 4
    return F(BCB, z)
def bloco(y0, jogos, c):
    C = CAMP[c]; h = 790
    ov = Image.new('RGBA', s.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((110, y0, W - 110, y0 + h), 44, fill=(10, 14, 44, 210), outline=C['borda'], width=6)
    od.line((170, y0 + h // 2 + 30, W - 170, y0 + h // 2 + 30), fill=(255, 255, 255, 45), width=3)
    s.alpha_composite(ov)
    hw = pill(s, W // 2, y0, '      ' + C['nome'] + '  ·  ' + C['fase'], F(BXB, 46), NAVY, C['cor'], padx=54, h=100, sp=5)
    mt = fit(C['trof'], (62, 82)); s.alpha_composite(mt, (int(W // 2 - hw / 2 + 46), y0 - mt.height // 2))
    for k, j in enumerate(jogos):
        ry = y0 + 90 + k * 360; S = 220
        for key, cx in [(j['la'], 400), (j['lb'], W - 400)]:
            e = fit(LOGO[key], (S, S)); logo_glow(s, e, (cx - e.width // 2, ry + (S - e.height) // 2), col=(255, 255, 255, 50))
        pill(s, W // 2, ry + 90, j['h'], F(BCB, 140), NAVY, C['cor'], padx=64, h=176)
        text(s, (W // 2, ry + 240), j['tag'], F(BB, 34), C['cor2'], 'ms', sp=5, shadow=120)
        text(s, (400, ry + 300), j['a'], nf(j['a'], 84, 500), WHITE, 'ms', shadow=160)
        text(s, (W - 400, ry + 300), j['b'], nf(j['b'], 84, 500), WHITE, 'ms', shadow=160)
bloco(960, SEMI, 'semi')
# meio livre 1760-2040 (bloco 1 termina em 1750)
bloco(2100, JOGOS, 'gs')
text(s, (W // 2, 3020), 'AO VIVO NO CANAL ULISSES TV', F(BXB, 70), WHITE, 'ms', sp=8, shadow=160)
text(s, (W // 2, 3150), 'NARRAÇÃO JOSÉ AUGUSTO  ·  FC 27 PRO CLUBS 11V11', F(BB, 50), SOFT, 'ms', sp=6, shadow=150)
nm = 'story-0-grade-match-day-4-jogos'
s = s.convert('RGB'); s.save(D + 'out/' + nm + '-2160x3840.jpg', quality=94); s.resize((1080, 1920), Image.LANCZOS).save(D + 'out/' + nm + '-1080x1920.jpg', quality=93)
