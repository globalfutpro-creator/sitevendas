# Capa animada (loop 6 s, 30 fps, sem música): luz correndo na órbita + brilho passando no troféu
import numpy as np, subprocess, sys
from PIL import Image, ImageFilter
sys.path.insert(0, '.')
import os; os.chdir(os.path.dirname(os.path.abspath(__file__))); import laminas as L
out = sys.argv[1]
SC = 0.5  # 2160 -> 1080
static = np.asarray(L.capa().convert('RGB').resize((1080, 1350), Image.LANCZOS)).astype(np.float32)
raw = np.asarray(L.bg_of(1).convert('RGB').resize((1080, 1350), Image.LANCZOS)).astype(np.float32)
diff = np.abs(static - raw).max(axis=2)
fg = Image.fromarray((np.clip(diff / 28, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
behind = 1 - np.asarray(fg).astype(np.float32)[..., None] / 255

# máscara do troféu (mesma conta da capa: h=1260, cx=1660, topo=420)
t = L.fit(L.TROF, h=1260)
tm = np.zeros((2700, 2160), np.float32)
x0 = 1660 - t.width // 2
tm[420:420 + t.height, x0:x0 + t.width] = np.asarray(t.split()[3]).astype(np.float32) / 255
tm = np.asarray(Image.fromarray((tm * 255).astype(np.uint8)).resize((1080, 1350), Image.LANCZOS)).astype(np.float32)[..., None] / 255

H, W = 1350, 1080
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
GX, GY = X / SC, Y / SC  # coordenadas 2x (lâmina 1 começa em x=0 do panorama)
RINGS = [(5400, 2050, 6900, 980, np.array([255, 215, 130.]), -1), (5400, 2180, 5600, 700, np.array([200, 140, 255.]), -1)]
FR, DUR = 30, 6
N = FR * DUR

def comet(ring, phase):
    cx, cy, a, b, col, br = ring
    # ângulo do ponto no ramo superior percorrendo a lâmina 1 (x 0..2160) da esquerda p/ direita
    xs = -400 + phase * 3000
    u = np.clip((xs - cx) / a, -0.999, 0.999)
    ys = cy + br * b * np.sqrt(1 - u * u)
    d2 = ((GX - xs) / 260) ** 2 + ((GY - ys) / 60) ** 2
    # rastro: só atrás do ponto (à esquerda)
    tail = np.exp(-np.clip((xs - GX), 0, None) / 700) * (GX <= xs)
    r = np.sqrt(((GX - cx) / a) ** 2 + ((GY - cy) / b) ** 2)
    dist = np.abs(r - 1) * b
    line = np.exp(-(dist / 10) ** 2) * tail * (np.abs(GX - xs) < 1400)
    return (np.exp(-d2) * 1.0 + line * 0.9)[..., None] * col

p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FR), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{out}/01-capa-confirmados-series-animada.mp4'], stdin=subprocess.PIPE)
frames = []
for i in range(N):
    ph = i / N
    add = comet(RINGS[0], ph) + comet(RINGS[1], (ph + 0.5) % 1) * 0.8
    f = static + add * behind * 0.85
    # brilho diagonal no troféu (2,0 s a 3,2 s)
    tt = (ph * DUR - 2.0) / 1.2
    if 0 <= tt <= 1:
        band = (X - 700) + (Y - 210) * 0.55
        pos = -150 + tt * 900
        g = np.exp(-((band - pos) / 40) ** 2)[..., None]
        f = f + g * tm * np.array([255, 240, 200.]) * 0.55
    f = np.clip(f, 0, 255).astype(np.uint8)
    p.stdin.write(f.tobytes())
    if i == 45: Image.fromarray(f).save('anim-frame.jpg')
p.stdin.close(); p.wait()
print('ok')
