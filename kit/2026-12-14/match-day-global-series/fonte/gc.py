import sys; sys.path.insert(0, '/tmp/claude-0/-home-claude/5cc14160-6855-535c-b1a1-44441fb9d471/scratchpad/md')
from base import *
W, H = 3840, 2160
PANEL = (12, 18, 56, 255); PANEL2 = (22, 30, 84, 255)

def grad_rect(bg, box, c1, c2, r=0):
    x0, y0, x1, y1 = map(int, box)
    w, h = x1 - x0, y1 - y0
    k = np.linspace(0, 1, w)[None, :, None]
    arr = (np.array(c1)[None, None, :] * (1 - k) + np.array(c2)[None, None, :] * k).repeat(h, 0).astype(np.uint8)
    im = Image.fromarray(arr, 'RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    bg.paste(im, (x0, y0), m)

def gc(j, n):
    bg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bg)
    # ---- caixa topo direito: Global | Ulisses + AO VIVO + PRO CLUBS 11V11 ----
    bx0, by0, bx1, by1 = 2740, 30, 3790, 262
    grad_rect(bg, (bx0, by0, bx1, by1), (12, 18, 56, 240), (34, 26, 92, 240), 10)
    d.rounded_rectangle((bx0, by0, bx1, by1), 10, outline=GOLD, width=5)
    sx = bx0 + 380
    d.line((sx, by0 + 3, sx, by1 - 3), fill=GOLD, width=4)
    tp = fit(TOPO, (330, 110)); bg.alpha_composite(tp, (bx0 + (380 - tp.width) // 2, (by0 + by1) // 2 - tp.height // 2))
    # AO VIVO
    f = F(BXB, 36); pw = tw('AO VIVO', f, 4) + 90
    d.rounded_rectangle((sx + 40, by0 + 32, sx + 40 + pw, by0 + 92), 12, fill=(225, 30, 52, 255))
    d.ellipse((sx + 62, by0 + 52, sx + 82, by0 + 72), fill=WHITE)
    spaced(bg, (sx + 92, by0 + 62), 'AO VIVO', f, WHITE, 'lm', 4)
    spaced(bg, (sx + 64 + pw, by0 + 62), 'PRO CLUBS · 11V11', F(BXB, 30), GOLD, 'lm', 3)
    gold_text(bg, (sx + 40, by0 + 172), 'GLOBAL SERIES', F(BCB, 96), 'ls', glow_c=None)
    spaced(bg, ((sx + bx1) // 2, by1 - 30), 'GLOBALPROESPORTS.COM', F(BB, 30), SOFT, 'mm', 9)
    # ---- placas inferiores (até a borda, escudo do lado de dentro) ----
    py0, py1 = 1876, 2088
    PW = 1130
    for side in (0, 1):
        team = j['a'] if side == 0 else j['b']; lg = LOGO[j['la'] if side == 0 else j['lb']]
        if side == 0:
            blk = (0, py0, 200, py1); main = (200, py0, PW - 230, py1); lgb = (PW - 230, py0, PW, py1)
        else:
            blk = (W - 200, py0, W, py1); main = (W - PW + 230, py0, W - 200, py1); lgb = (W - PW, py0, W - PW + 230, py1)
        grad_rect(bg, blk, (236, 178, 60, 255), (255, 224, 140, 255) if side == 0 else (236, 178, 60, 255))
        grad_rect(bg, main, PANEL if side == 0 else PANEL2, PANEL2 if side == 0 else PANEL)
        grad_rect(bg, lgb, (30, 38, 100, 255), (30, 38, 100, 255))
        # bloco do grupo
        bcx = (blk[0] + blk[2]) // 2
        ImageDraw.Draw(bg).text((bcx, py0 + 108), j['grupo'][-1], font=F(BCB, 150), fill=NAVY, anchor='ms')
        spaced(bg, (bcx, py0 + 165), 'GRUPO', F(BXB, 34), NAVY, 'mm', 6)
        # textos
        mcx = (main[0] + main[2]) // 2
        spaced(bg, (mcx, py0 + 52), 'GLOBAL SERIES · ' + j['grupo'], F(BXB, 36), GOLD, 'mm', 8)
        z = 128
        while tw(team, F(BCB, z)) > (main[2] - main[0]) - 80: z -= 2
        text(bg, (mcx, py0 + 178), team, F(BCB, z), WHITE, 'ms', shadow=120, gr=10)
        # escudo
        e = fit(lg, (176, 176)); ecx, ecy = (lgb[0] + lgb[2]) // 2, (py0 + py1) // 2
        bg.alpha_composite(e, (ecx - e.width // 2, ecy - e.height // 2))
        # contorno
        ImageDraw.Draw(bg).rectangle((blk[0] if side == 0 else lgb[0], py0, lgb[2] if side == 0 else blk[2], py1), outline=GOLD, width=4)
    # ---- faixa fina de ponta a ponta ----
    grad_rect(bg, (0, py1, W, H), (60, 36, 150, 255), (40, 24, 110, 255))
    d = ImageDraw.Draw(bg); d.line((0, py1, W, py1), fill=GOLD, width=3)
    fy = (py1 + H) // 2 + 2; f = F(BXB, 34)
    parts = [('AO VIVO', (255, 70, 90, 255)), ('GLOBAL PRO ESPORTS × ', WHITE), ('ULISSES TV', GOLD), ('   ·   ', SOFT),
             (f"{j['h']} · {j['fa']} × {j['fb']} · GLOBAL SERIES · {j['grupo']}", WHITE), ('   ·   ', SOFT), ('GLOBALPROESPORTS.COM', WHITE)]
    tot = sum(tw(s, f, 6) for s, _ in parts) + 30 * (len(parts) - 1)
    x = W / 2 - tot / 2 + 20
    d.ellipse((x - 40, fy - 10, x - 20, fy + 10), fill=(255, 70, 90, 255))
    for s, c in parts:
        spaced(bg, (x, fy), s, f, c, 'lm', 6); x += tw(s, f, 6) + 30
    name = f"GC-{n}-{j['h']}-{j['a'].replace(' ', '-')}-x-{j['b'].replace(' ', '-')}.png"
    bg.save(D + 'out/' + name); return name

if __name__ == '__main__':
    for i, j in enumerate(JOGOS, 1): print(gc(j, i))
