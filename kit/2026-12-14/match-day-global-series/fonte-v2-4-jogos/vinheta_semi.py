import sys; sys.path.insert(0, '/tmp/claude-0/-home-claude/614b75e3-2324-54cc-9f37-2363c8a9e711/scratchpad/md')
from ext import *
import subprocess
W, H = 3840, 2160; FPS = 30; DUR = 5.0; N = int(FPS * DUR)

def layers(j):
    """camadas 4K transparentes: A = cabeçalho, L/R = escudo+nome de cada lado, C = centro (troféu + hora)"""
    A = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    tp = fit(TOPO, (760, 210)); A.alpha_composite(tp, (W // 2 - tp.width // 2, 110))
    fc = fit(FC, (380, 130)); A.alpha_composite(fc, (W - 150 - fc.width, 150))
    pill(A, W // 2, 470, 'DIVISION SEMI-PRO  ·  LIGA CLASSIFICATÓRIA', F(BXB, 64), NAVY, SILV, padx=70, h=130, sp=8)
    sides = []
    for k, (key, name, cx) in enumerate([(j['la'], j['a'], 900), (j['lb'], j['b'], W - 900)]):
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        e = fit(LOGO[key], (760, 760))
        logo_glow(L, e, (cx - e.width // 2, 1060 - e.height // 2), col=(150, 220, 255, 80), r=50)
        z = 170
        while tw(name, F(BCB, z)) > 1150: z -= 4
        text(L, (cx, 1680), name, F(BCB, z), WHITE, 'ms', shadow=190, gr=22)
        sides.append(L)
    C = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    tr = fit(TROF_S, (420, 640)); logo_glow(C, tr, (W // 2 - tr.width // 2, 680), col=(150, 220, 255, 120), r=50)
    pill(C, W // 2, 1480, j['h'], F(BCB, 230), NAVY, SILV, padx=100, h=280)
    text(C, (W // 2, 1820), 'AO VIVO  ·  SEG 14/12  ·  FC 27 PRO CLUBS 11V11', F(BB, 58), SOFT, 'ms', sp=8, shadow=150)
    B = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    spaced(B, (W // 2, 2010), 'GLOBALPROESPORTS.COM', F(BXB, 50), SILV, 'mm', 14, shadow=140)
    return A, sides, C, B

def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3

def place(frame, layer, dx=0, dy=0, a=1.0):
    if a <= 0: return
    l = layer
    if a < 1:
        l = layer.copy(); l.putalpha(layer.split()[3].point(lambda p: int(p * a)))
    frame.alpha_composite(l, (int(dx), int(dy))) if dx >= 0 and dy >= 0 else _shift(frame, l, dx, dy)

def _shift(frame, l, dx, dy):
    c = l.crop((max(0, -int(dx)), max(0, -int(dy)), W, H)); frame.alpha_composite(c, (max(0, int(dx)), max(0, int(dy))))

def render(j, n):
    A, (Ls, Rs), C, B = layers(j)
    name = f"VINHETA-SEMIPRO-{n}-{j['h']}-{j['a'].replace(' ', '-')}-x-{j['b'].replace(' ', '-')}.mp4"
    out = D + 'out/' + name
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(N):
        t = i / FPS
        bgs = fundo(1920, 1080, t=(t / DUR) % 1).resize((W, H), Image.BICUBIC)
        out_a = 1 - ease((t - (DUR - 0.45)) / 0.45)  # saída
        # entrada: cabeçalho cai, escudos deslizam dos lados, centro aparece
        place(bgs, A, 0, -120 * (1 - ease(t / 0.5)), ease(t / 0.5) * out_a)
        place(bgs, Ls, -900 * (1 - ease((t - 0.15) / 0.6)), 0, ease((t - 0.15) / 0.6) * out_a)
        place(bgs, Rs, 900 * (1 - ease((t - 0.15) / 0.6)), 0, ease((t - 0.15) / 0.6) * out_a)
        place(bgs, C, 0, 80 * (1 - ease((t - 0.45) / 0.5)), ease((t - 0.45) / 0.5) * out_a)
        place(bgs, B, 0, 0, ease((t - 0.8) / 0.5) * out_a)
        # brilho que varre o painel uma vez (1,4 s -> 2,2 s)
        p.stdin.write(bgs.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); return name

if __name__ == '__main__':
    js = [int(a) for a in sys.argv[1:]] or [1, 2]
    for k in js: print(render(SEMI[k - 1], k))
