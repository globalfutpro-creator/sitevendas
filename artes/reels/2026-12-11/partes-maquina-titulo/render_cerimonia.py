#!/usr/bin/env python3
# Cerimônia Máquina campeã v2 (olhar da Lia): telão some a partir de 2,6 s + selo FC27 no canto.
import sys, subprocess, math, random
import numpy as np, cv2
from PIL import Image, ImageFilter

K = '/home/claude/sitevendas/kit/2026-12-11/para-o-vini/cerimonia-maquina/'
LOGO = '/home/claude/global-marketing-ericsson/squads/global-pro-content/pipeline/data/assets/logos/ea-sports-fc27.png'
OUT = sys.argv[1]
SEL_OUT = sys.argv[2]
W, H, FPS, DUR = 2160, 3840, 30, 8.0
N = int(FPS * DUR)

def L(n): return Image.open(K + n).convert('RGBA')
C01 = L('C01-fundo-estadio-palco.png')
# fundo sem telão: inpaint da área do telão (x 340-1820, y 1150-1530)
a = np.array(C01.convert('RGB'))[:, :, ::-1].copy()
m = np.zeros(a.shape[:2], np.uint8); m[1150:1535, 340:1822] = 255
inp = cv2.inpaint(a, m, 25, cv2.INPAINT_TELEA)
inp_img = Image.fromarray(inp[:, :, ::-1]).convert('RGBA')
# suaviza a área preenchida com desfoque forte para não ficar mancha
blur = inp_img.filter(ImageFilter.GaussianBlur(40))
fm = Image.fromarray(m).filter(ImageFilter.GaussianBlur(30))
C01_sem = Image.composite(blur, inp_img, fm)
C01_sem.convert('RGB').save(SEL_OUT.replace('selo', 'c01-sem-telao').replace('.png', '.jpg'), quality=90)

C02A, C02B = L('C02-grupo-costas-A-olhando.png'), L('C02-grupo-costas-B-bracos-para-cima.png')
C03A, C03B = L('C03-capitao-A-trofeu-no-peito.png'), L('C03-capitao-B-trofeu-levantado.png')
F0, F1, F2 = L('C04-fogos-inicio.png'), L('C04-fogos-estouro.png'), L('C04-fogos-cheio.png')
C05 = L('C05-faiscas-douradas-vermelhas.png')
C06 = L('C06-lettering-campea.png')

# selo FC27: só o que é claro (letras brancas/verdes + círculo EA), fundo escuro some
lg = np.array(Image.open(LOGO).convert('RGBA')).astype(np.float32)
lum = lg[:, :, :3].max(axis=2)
al = np.clip((lum - 110) / 70, 0, 1)
yy, xx = np.mgrid[0:lg.shape[0], 0:lg.shape[1]]
circ = ((xx - 188) ** 2 + (yy - 198) ** 2) <= 183 ** 2
al[circ] = 1.0
al = al * (lg[:, :, 3] / 255.0 > 0.02) + circ * 1.0
al = np.clip(al, 0, 1)
lg[:, :, 3] = al * 255
selo = Image.fromarray(lg.astype(np.uint8), 'RGBA')
sw = 380; sh = round(selo.height * sw / selo.width)
selo = selo.resize((sw, sh), Image.LANCZOS)
# sombra leve para ler sobre qualquer fundo
sh_img = Image.new('RGBA', (sw + 60, sh + 60), (0, 0, 0, 0))
shadow = Image.new('RGBA', selo.size, (0, 0, 0, 170)); shadow.putalpha(selo.getchannel('A').point(lambda v: v * 0.7))
sh_img.alpha_composite(shadow, (30, 34)); sh_img = sh_img.filter(ImageFilter.GaussianBlur(10))
sh_img.alpha_composite(selo, (30, 30))
sh_img.save(SEL_OUT)
SELO = sh_img
SELO_POS = (W - SELO.width - 60, 150)  # canto superior direito, longe da borda e dos logos

def ease(t): return t * t * (3 - 2 * t)
def op(img, k):
    if k >= 0.999: return img
    im = img.copy(); im.putalpha(img.getchannel('A').point(lambda v: int(v * k))); return im
def scale_center(img, s, cx=W / 2, cy=H / 2):
    if abs(s - 1) < 1e-4: return img
    nw, nh = round(W * s), round(H * s)
    big = img.resize((nw, nh), Image.BICUBIC)
    x0, y0 = round(cx * s - cx), round(cy * s - cy)
    if s >= 1: return big.crop((x0, y0, x0 + W, y0 + H))
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0)); canvas.alpha_composite(big, (-x0, -y0)); return canvas

random.seed(7)
shake = {f: (random.randint(-28, 28), random.randint(-28, 28)) for f in range(N)}
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest',
                       '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                       '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for f in range(N):
    t = f / FPS
    fr = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    # fundo: telão some com fade 0,3 s a partir de 2,6 s
    if t < 2.6: bg = C01
    elif t < 2.9:
        k = ease((t - 2.6) / 0.3); bg = Image.blend(C01, C01_sem, k)
    else: bg = C01_sem
    fr.alpha_composite(bg)
    # fogos
    if t < 2.0:
        fr.alpha_composite(op(F0, 0.55 + 0.45 * ease(min(t / 1.2, 1)) * (0.85 + 0.15 * math.sin(t * 9))))
    elif t < 2.3:
        fr.alpha_composite(F1)
    elif t < 2.6:
        k = ease((t - 2.3) / 0.3); fr.alpha_composite(op(F1, 1 - k)); fr.alpha_composite(op(F2, k))
    else:
        fr.alpha_composite(op(F2, 0.88 + 0.12 * math.sin(t * 7)))
    # faíscas subindo (loop vertical)
    dy = int((t * 140) % H)
    sp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sp.alpha_composite(C05, (0, -dy)); sp.alpha_composite(C05, (0, H - dy))
    fr.alpha_composite(op(sp, 0.9))
    # grupo + capitão
    if t < 2.0: fr.alpha_composite(C02A); fr.alpha_composite(C03A)
    else: fr.alpha_composite(C02B); fr.alpha_composite(C03B)
    # câmera: abre devagar até 2 s, depois push-in lento
    s = 1.08 - 0.08 * ease(min(t / 2.0, 1)) if t < 2.0 else 1.0 + 0.035 * ease(min((t - 2.0) / 6.0, 1))
    fr = scale_center(fr, s, cy=H * 0.55)
    # tremida curta no estouro
    if 2.0 <= t < 2.35:
        d = 1 - (t - 2.0) / 0.35; ox, oy = shake[f]
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 255)); sh.alpha_composite(scale_center(fr, 1.03), (int(ox * d), int(oy * d))); fr = sh
    # lettering com pop
    if t >= 2.6:
        u = (t - 2.6) / 0.22
        sc = 1.35 - 0.43 * u if u < 1 else (0.92 + 0.08 * ease(min((t - 2.82) / 0.12, 1)))
        fr.alpha_composite(op(scale_center(C06, sc, cy=715), min(1, (t - 2.6) / 0.08)))
    # selo FC27 (cerimônia inteira)
    fr.alpha_composite(SELO, SELO_POS)
    # flash branco no corte
    if 1.967 <= t < 2.1:
        k = 1.0 if t < 2.034 else 1 - (t - 2.034) / 0.066
        fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), max(0, min(1, k)) * 0.92)
    ff.stdin.write(fr.convert('RGB').tobytes())
    if f % 30 == 0: print('frame', f, flush=True)
ff.stdin.close(); ff.wait(); print('ok', OUT)
