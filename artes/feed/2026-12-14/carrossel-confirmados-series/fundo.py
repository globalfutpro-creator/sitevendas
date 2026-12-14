# Fundo panorâmico "ÓRBITA" · Global Series confirmados · 5 lâminas 2160x2700 emendadas
import numpy as np
from PIL import Image
W, H, N = 2160, 2700, 5
TW = W * N
rng = np.random.default_rng(7)

# tinta de cada lâmina (centro em x global)
TINTS = [  # (x_center, rgb, força)
    (1080,  (120, 40, 235), 1.0),   # L1 violeta
    (3240,  (205, 40, 190), 0.85),  # L2 magenta
    (5400,  (70, 80, 240), 0.9),    # L3 índigo/azul
    (7560,  (235, 55, 130), 0.75),  # L4 rubi
    (9720,  (165, 50, 230), 0.95),  # L5 violeta-magenta
]
BLOBS = [  # nebulosas (x, y, raio, rgb, força)
    (700, 700, 1300, (150, 60, 255), 0.55), (1900, 1700, 1100, (230, 60, 200), 0.30),
    (3000, 900, 1200, (240, 60, 200), 0.45), (4200, 1900, 1100, (90, 90, 255), 0.35),
    (5600, 600, 1300, (80, 110, 255), 0.45), (6700, 1600, 1000, (190, 60, 230), 0.30),
    (7600, 900, 1200, (255, 70, 150), 0.35), (8600, 1800, 1100, (200, 60, 220), 0.35),
    (9900, 800, 1300, (170, 70, 255), 0.50),
]
RINGS = [  # elipses de órbita (cx, cy, a, b, rgb, largura, força)
    (5400, 2050, 6900, 980, (255, 205, 110), 5.0, 1.0),
    (5400, 2180, 5600, 700, (190, 120, 255), 4.0, 0.8),
    (5400, 1900, 8200, 1350, (255, 120, 220), 3.0, 0.45),
]

def slide(i):
    x = np.arange(W, dtype=np.float32) + i * W
    y = np.arange(H, dtype=np.float32)
    X, Y = np.meshgrid(x, y)
    t = Y / H
    img = np.zeros((H, W, 3), np.float32)
    top = np.array([6, 3, 20], np.float32); bot = np.array([16, 9, 44], np.float32)
    img += top * (1 - t[..., None]) + bot * t[..., None]
    # tinta por lâmina (suave, emendando)
    for cx, rgb, k in TINTS:
        w = np.exp(-((X - cx) / 1500) ** 2) * k
        img += np.array(rgb, np.float32)[None, None] * (0.10 + 0.10 * t[..., None]) * w[..., None]
    for bx, by, r, rgb, k in BLOBS:
        d2 = ((X - bx) ** 2 + (Y - by) ** 2) / r ** 2
        img += np.array(rgb, np.float32) * (np.exp(-d2 * 1.6) * k * 0.45)[..., None]
    # anéis de órbita
    for cx, cy, a, b, rgb, lw, k in RINGS:
        r = np.sqrt(((X - cx) / a) ** 2 + ((Y - cy) / b) ** 2)
        d = np.abs(r - 1) * b
        core = np.exp(-(d / lw) ** 2)
        glow = np.exp(-(d / (lw * 9)) ** 2) * 0.35 + np.exp(-(d / (lw * 40)) ** 2) * 0.10
        # brilho varia ao longo do anel (mais forte na frente/embaixo)
        front = np.clip((Y - cy) / b * 0.6 + 0.6, 0.25, 1.0)
        img += np.array(rgb, np.float32) * ((core * 0.95 + glow) * k * front)[..., None]
    # piso LED em perspectiva (parte de baixo)
    vy, vx = 1950.0, 5400.0
    m = Y > vy + 120
    depth = np.where(m, (Y - vy), 1)
    u = (X - vx) / depth * 260  # linhas convergentes
    lines_v = np.exp(-((u - np.round(u / 160) * 160) / 2.2) ** 2)
    z = 1 / depth * 2.6e5
    lines_h = np.exp(-((z - np.round(z / 120) * 120) / (1.6 + 0.0 * z)) ** 2)
    fade = np.clip((Y - vy - 120) / 500, 0, 1) * np.clip(1 - (Y - 2350) / 700, 0.25, 1)
    grid = (np.maximum(lines_v, lines_h) * fade * m)
    img += np.array([150, 110, 255], np.float32) * (grid * 0.22)[..., None]
    # poeira fina (estrelas minúsculas, discretas)
    n = 260
    sx = rng.uniform(0, W, n).astype(int); sy = rng.uniform(0, 1900, n).astype(int)
    sv = rng.uniform(40, 140, n)
    for a_, b_, v in zip(sx, sy, sv):
        img[b_, a_] += v
    # vinheta suave em cima e embaixo
    vig = 1 - 0.35 * np.clip((0.12 - t) / 0.12, 0, 1) - 0.25 * np.clip((t - 0.9) / 0.1, 0, 1)
    img *= vig[..., None]
    img += rng.normal(0, 1.6, img.shape).astype(np.float32)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    for i in range(N):
        slide(i).save(f'fundo-l{i+1}.png')
        print('ok', i + 1)
