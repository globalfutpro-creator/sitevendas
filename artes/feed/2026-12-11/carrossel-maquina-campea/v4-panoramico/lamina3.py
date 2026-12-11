# Lâmina 3 · cerimônia SEM bonecos: arco CAMPEÃ + troféu no pedestal (estilo cerimônia do EA FC)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
exec(open('laminas.py').read().split('# ================= LÂMINA 2')[0])
bg = Image.open('fundo-l3.png').convert('RGBA')
cx, cy, rxo, ryo, rxi, ryi = 1080, 1620, 1010, 1260, 800, 1020
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
eo = ((xx - cx) / rxo) ** 2 + ((yy - cy) / ryo) ** 2
ei = ((xx - cx) / rxi) ** 2 + ((yy - cy) / ryi) ** 2
band = ((eo <= 1) & (ei >= 1) & (yy < 1760)).astype(np.float32)
t = np.clip((np.sqrt(eo) - np.sqrt(ei) * 0 ), 0, 1)
# vermelho com volume (mais claro no meio da faixa) e borda dourada
mid = np.abs(np.sqrt(eo) - (1 + rxi / rxo) / 2) / ((1 - rxi / rxo) / 2)
shade = np.clip(1 - mid ** 2 * 0.45, 0, 1)
col = np.zeros((H, W, 4), np.float32)
col[..., 0] = (0.86 * shade + 0.06) * 255; col[..., 1] = (0.10 * shade) * 255; col[..., 2] = (0.16 * shade) * 255
col[..., 3] = band * 255
edge = (((np.abs(np.sqrt(eo) - 1) < 0.006) | (np.abs(np.sqrt(ei) - 1) < 0.007)) & (yy < 1760)).astype(np.float32)
arch = Image.fromarray(col.astype(np.uint8), 'RGBA')
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 170), (0, 0), arch.split()[3])
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
bg.alpha_composite(arch)
eg = np.zeros((H, W, 4), np.uint8); eg[..., :3] = (244, 197, 66); eg[..., 3] = (edge * 255).astype(np.uint8)
egi = Image.fromarray(eg, 'RGBA'); bg.alpha_composite(egi.filter(ImageFilter.GaussianBlur(6))); bg.alpha_composite(egi)
# texto CAMPEÃ seguindo a curva do arco
f = ImageFont.truetype(ANTON, 205)
word = 'CAMPEÃ'
rxm, rym = (rxo + rxi) / 2, (ryo + ryi) / 2
widths = [ImageDraw.Draw(bg).textlength(c, font=f) for c in word]
track = 16; total = sum(widths) + track * (len(word) - 1)
# comprimento de arco aproximado perto do topo
s = -total / 2
for c, w in zip(word, widths):
    sc = s + w / 2
    th = sc / rxm  # ângulo aproximado
    px = cx + rxm * math.sin(th); py = cy - rym * math.cos(th)
    ang = -math.degrees(math.atan2(rym * math.sin(th) * (rxm / rym), rxm * math.cos(th)))
    tile = Image.new('RGBA', (420, 420), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((210, 210), c, font=f, fill=(255, 255, 255, 255), anchor='mm')
    tile = tile.rotate(ang * 0.9, resample=Image.BICUBIC)
    shd = Image.new('RGBA', tile.size, (0, 0, 0, 0)); shd.paste((60, 0, 8, 200), (0, 0), tile.split()[3])
    bg.alpha_composite(shd.filter(ImageFilter.GaussianBlur(8)), (int(px - 210 + 4), int(py - 210 + 8)))
    bg.alpha_composite(tile, (int(px - 210), int(py - 210)))
    s += w + track
# textos nas pernas do arco
fl = ImageFont.truetype(ANTON, 74)
for side in (-1, 1):
    tile = Image.new('RGBA', (900, 160), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((450, 80), 'DIVISION PRO · 2026', font=fl, fill=(255, 236, 170, 255), anchor='mm')
    tile = tile.rotate(side * -72, expand=True, resample=Image.BICUBIC)
    x = cx + side * rxm * 0.965; y = 1180
    bg.alpha_composite(tile, (int(x - tile.width / 2), int(y - tile.height / 2)))
# pedestal vermelho
pw, ptop = 760, 1700
d = ImageDraw.Draw(bg)
ps = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ps).rectangle([cx - pw // 2 - 20, ptop, cx + pw // 2 + 20, H], fill=(0, 0, 0, 200))
bg.alpha_composite(ps.filter(ImageFilter.GaussianBlur(40)))
front = np.zeros((H - ptop - 60, pw, 4), np.uint8)
gx = np.linspace(-1, 1, pw)[None, :]; gy = np.linspace(0, 1, H - ptop - 60)[:, None]
lum = (1 - 0.35 * gx ** 2) * (1 - 0.45 * gy)
front[..., 0] = (205 * lum + 20).clip(0, 255); front[..., 1] = (18 * lum).clip(0, 255); front[..., 2] = (36 * lum).clip(0, 255); front[..., 3] = 255
bg.alpha_composite(Image.fromarray(front, 'RGBA'), (cx - pw // 2, ptop + 60))
d.polygon([(cx - pw // 2, ptop + 60), (cx + pw // 2, ptop + 60), (cx + pw // 2 - 50, ptop), (cx - pw // 2 + 50, ptop)], fill=(238, 60, 72, 255))
d.line([(cx - pw // 2, ptop + 60), (cx + pw // 2, ptop + 60)], fill=(244, 197, 66, 255), width=5)
# troféu em cima do pedestal
tr = fit(TROF, h=1120); shadow_paste(bg, tr, (cx - tr.width // 2, ptop + 165 - tr.height))
text(bg, (cx, ptop + 260), 'MÁQUINA', ImageFont.truetype(ANTON, 150), WHITE, 'mm', glow=(60, 0, 8, 200))
text(bg, (cx, ptop + 410), 'ESPORTS', ImageFont.truetype(ANTON, 150), WHITE, 'mm', glow=(60, 0, 8, 200))
text(bg, (cx, ptop + 560), 'CAMPEÃ · GRANDE FINAL 10/12', ImageFont.truetype(IXB, 44), (255, 226, 150, 255), 'mm', glow=None)
header(bg)
save(bg, '03-cerimonia-maquina-campea')
print('ok')
