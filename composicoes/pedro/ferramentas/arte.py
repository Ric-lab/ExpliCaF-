"""Rascunho ilustrado do Pedro: oito pranchas pintadas por código (sem rosto para Jesus)."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 864, 1536
OUT = sys.argv[1]
rng = np.random.default_rng(7)
random.seed(7)


def grad(top, bottom, mid=None, pos=0.5):
    y = np.linspace(0, 1, H)[:, None, None]
    top, bottom = np.array(top, float), np.array(bottom, float)
    if mid is None:
        c = top + (bottom - top) * y
    else:
        mid = np.array(mid, float)
        c = np.where(y < pos, top + (mid - top) * (y / pos), mid + (bottom - mid) * ((y - pos) / (1 - pos)))
    return np.broadcast_to(c, (H, W, 3)).copy()


def textura(a, forca=10):
    for s, f in ((4, 1.0), (16, 0.7), (64, 0.5)):
        n = rng.normal(0, 1, (H // s + 1, W // s + 1))
        n = np.array(Image.fromarray(((n + 3) * 40).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), float) / 40 - 3
        a += n[..., None] * forca * f
    return a


def pinceladas(img, cores, n=900, area=None, tam=(18, 60), alfa=40):
    camada = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    x0, y0, x1, y1 = area or (0, 0, W, H)
    for _ in range(n):
        x, y = random.uniform(x0, x1), random.uniform(y0, y1)
        l = random.uniform(*tam)
        c = random.choice(cores)
        d.ellipse([x - l, y - l * 0.18, x + l, y + l * 0.18], fill=(*c, alfa))
    return Image.alpha_composite(img, camada.filter(ImageFilter.GaussianBlur(1.6)))


def mar(img, nivel, cor, crista, agit=1.0, n=18):
    base_img = img
    img = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(n):
        y = nivel + i * (H - nivel) / n
        amp = (6 + i * 1.6) * agit
        pts = [(x, y + amp * math.sin(x / (40 + i * 4) + i * 1.7) + amp * 0.5 * math.sin(x / 13 + i)) for x in range(-10, W + 20, 8)]
        sombra = tuple(int(c * (0.75 + 0.25 * i / n)) for c in cor)
        d.polygon(pts + [(W + 20, H), (-10, H)], fill=(*sombra, 255))
        d.line(pts, fill=(*crista, 18 + 2 * i), width=3)
    img = img.filter(ImageFilter.GaussianBlur(2.2))
    img = pinceladas(img, [tuple(min(255, int(c * 1.5)) for c in cor), crista], 500, (0, nivel, W, H), (20, 70), 22)
    return Image.alpha_composite(base_img, img)


def lua(img, x, y, r):
    halo = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(halo)
    for k in range(10, 0, -1):
        d.ellipse([x - r * k * 0.6, y - r * k * 0.6, x + r * k * 0.6, y + r * k * 0.6], fill=(200, 215, 230, 7))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(236, 238, 226, 255))
    return Image.alpha_composite(img, halo.filter(ImageFilter.GaussianBlur(6)))


def barco(img, cx, cy, s, incl=0):
    camada = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    casco = [(cx - 190 * s, cy - 20 * s), (cx + 190 * s, cy - 34 * s), (cx + 140 * s, cy + 40 * s), (cx - 150 * s, cy + 44 * s)]
    d.polygon(casco, fill=(36, 26, 22, 255))
    d.line([(cx - 10 * s, cy - 26 * s), (cx + 6 * s, cy - 330 * s)], fill=(30, 22, 18, 255), width=max(3, int(8 * s)))
    d.polygon([(cx + 4 * s, cy - 320 * s), (cx + 150 * s, cy - 120 * s), (cx + 8 * s, cy - 60 * s)], fill=(120, 104, 84, 230))
    for k in range(5):
        px = cx - 120 * s + k * 50 * s
        d.ellipse([px - 11 * s, cy - 70 * s, px + 11 * s, cy - 48 * s], fill=(30, 24, 22, 255))
        d.polygon([(px - 16 * s, cy - 50 * s), (px + 16 * s, cy - 50 * s), (px + 12 * s, cy - 18 * s), (px - 12 * s, cy - 18 * s)], fill=(34, 27, 24, 255))
    return Image.alpha_composite(img, camada.rotate(incl, center=(cx, cy), resample=Image.BICUBIC))


def figura_luz(img, cx, cy, s):
    """Jesus: silhueta luminosa de manto, sem rosto nem traços."""
    halo = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(halo)
    for k in range(12, 0, -1):
        d.ellipse([cx - 40 * s * k * 0.5, cy - 200 * s - 40 * s * k * 0.5, cx + 40 * s * k * 0.5, cy + 40 * s * k * 0.4], fill=(255, 232, 180, 6))
    halo = halo.filter(ImageFilter.GaussianBlur(12))
    img = Image.alpha_composite(img, halo)
    corpo = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(corpo)
    d.polygon([(cx - 26 * s, cy - 230 * s), (cx + 26 * s, cy - 230 * s), (cx + 62 * s, cy), (cx - 62 * s, cy)], fill=(246, 236, 214, 235))
    d.ellipse([cx - 24 * s, cy - 290 * s, cx + 24 * s, cy - 236 * s], fill=(255, 244, 222, 220))
    return Image.alpha_composite(img, corpo.filter(ImageFilter.GaussianBlur(3.5 * s)))


def pedro(img, cx, cy, s, braco=0.0, afunda=0.0):
    camada = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    ocre, pele, sombra = (70, 46, 30, 255), (58, 40, 32, 255), (24, 18, 14, 255)
    cy = cy + afunda * 180 * s
    d.polygon([(cx - 34 * s, cy - 200 * s), (cx + 34 * s, cy - 200 * s), (cx + 58 * s, cy), (cx - 58 * s, cy)], fill=ocre)
    d.ellipse([cx - 26 * s, cy - 262 * s, cx + 26 * s, cy - 206 * s], fill=pele)
    d.chord([cx - 28 * s, cy - 268 * s, cx + 28 * s, cy - 226 * s], 180, 360, fill=sombra)
    ang = math.radians(-30 - braco * 80)
    bx, by = cx + 30 * s, cy - 180 * s
    d.line([(bx, by), (bx + 130 * s * math.cos(ang), by + 130 * s * math.sin(ang))], fill=ocre, width=int(26 * s))
    d.ellipse([bx + 130 * s * math.cos(ang) - 14 * s, by + 130 * s * math.sin(ang) - 14 * s,
               bx + 130 * s * math.cos(ang) + 14 * s, by + 130 * s * math.sin(ang) + 14 * s], fill=pele)
    borda = camada.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(4))
    r, g, b, a = borda.split()
    borda = Image.merge('RGBA', (r.point(lambda v: 225), g.point(lambda v: 160), b.point(lambda v: 90), a.point(lambda v: v * 0.55)))
    img = Image.alpha_composite(img, borda)
    return Image.alpha_composite(img, camada.filter(ImageFilter.GaussianBlur(1.2)))


def chuva(img, n=500, incl=-0.35, alfa=50):
    d = ImageDraw.Draw(img, 'RGBA')
    for _ in range(n):
        x, y = random.uniform(0, W), random.uniform(0, H)
        l = random.uniform(30, 70)
        d.line([(x, y), (x + incl * l, y + l)], fill=(200, 210, 225, alfa), width=1)
    return img


def base(top, bottom, mid=None, pos=0.5, forca=9):
    a = textura(grad(top, bottom, mid, pos), forca)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')


def vinheta(img, k=0.55):
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    m = (1 - k * np.clip(r - 0.35, 0, 1)).clip(0, 1)
    a = np.array(img.convert('RGB'), float) * m[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


noite = [(18, 32, 52), (28, 48, 70), (40, 62, 84)]
cenas = {}

# 1 · Pergunta: Pedro afundando até a cintura, mão para cima, mar escuro
im = base((10, 18, 32), (16, 34, 48), (26, 44, 66), 0.42)
im = lua(im, 620, 300, 46)
im = pinceladas(im, noite, 700, (0, 0, W, 760))
im = pedro(im, 430, 1080, 1.5, braco=1.0, afunda=0.55)
im = mar(im, 960, (22, 46, 62), (170, 200, 215), 1.6)
cenas['01'] = chuva(im, 300)

# 2 · Noite, barco contra o vento, luz distante sobre o mar
im = base((14, 22, 40), (20, 40, 56), (36, 56, 78), 0.4)
im = pinceladas(im, noite + [(60, 70, 90)], 900, (0, 0, W, 800), (30, 90))
im = figura_luz(im, 690, 820, 0.55)
im = barco(im, 330, 900, 1.25, incl=-7)
im = mar(im, 850, (20, 44, 60), (180, 205, 220), 1.4)
cenas['02'] = chuva(im, 600)

# 3 · Pedro na borda do barco, olhando a luz
im = base((14, 24, 42), (22, 42, 58), (40, 60, 82), 0.45)
im = pinceladas(im, noite, 700, (0, 0, W, 800))
im = figura_luz(im, 640, 900, 0.75)
im = barco(im, 260, 1060, 1.6, incl=-4)
im = pedro(im, 120, 990, 1.2, braco=0.3)
im = mar(im, 1020, (22, 46, 62), (180, 205, 220), 1.0)
cenas['03'] = chuva(im, 250)

# 4 · Pedro andando sobre a água, reflexo dourado
im = base((16, 28, 48), (30, 52, 70), (52, 74, 94), 0.5)
im = pinceladas(im, noite + [(90, 100, 110)], 700, (0, 0, W, 900))
im = figura_luz(im, 640, 930, 0.6)
im = mar(im, 940, (26, 52, 68), (210, 200, 170), 0.6)
im = pedro(im, 330, 1010, 1.3, braco=0.45)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(40):
    y = 1020 + k * 9
    d.line([(300 - k * 2, y), (360 + k * 2, y)], fill=(230, 180, 110, 40), width=3)
cenas['04'] = im

# 5 · Vento e medo: céu revolto, ondas altas
im = base((8, 14, 26), (18, 34, 46), (30, 40, 58), 0.35, 14)
im = pinceladas(im, [(40, 50, 66), (20, 28, 40), (70, 80, 96)], 1600, (0, 0, W, 900), (40, 120), 55)
im = pedro(im, 420, 1050, 1.45, braco=0.1, afunda=0.25)
im = mar(im, 900, (16, 38, 52), (200, 220, 230), 2.4)
cenas['05'] = chuva(im, 900, -0.6, 70)

# 6 · "Senhor, me salva!": close na mão de Pedro saindo da água
im = base((10, 18, 32), (14, 30, 44), (24, 40, 60), 0.4, 12)
im = pinceladas(im, noite, 800, (0, 0, W, 900), (40, 110))
d = ImageDraw.Draw(im, 'RGBA')
d.polygon([(380, 1536), (500, 1536), (470, 760), (410, 760)], fill=(70, 46, 30, 255))
d.ellipse([360, 640, 520, 800], fill=(96, 66, 48, 255))
for i, dx in enumerate((-56, -22, 14, 48)):
    d.line([(440 + dx * 0.4, 680), (440 + dx, 560 - (i % 2) * 20)], fill=(96, 66, 48, 255), width=26)
im = mar(im, 1060, (18, 40, 56), (200, 220, 230), 2.0)
cenas['06'] = chuva(im, 500, -0.5, 60)

# 7 · A mão que segura: luz desce de cima e prende a mão de Pedro
im = base((30, 40, 58), (16, 32, 46), (60, 66, 80), 0.3)
luz = Image.new('RGBA', im.size, (0, 0, 0, 0))
d = ImageDraw.Draw(luz)
for k in range(14, 0, -1):
    d.ellipse([432 - 40 * k, 420 - 34 * k, 432 + 40 * k, 420 + 34 * k], fill=(255, 226, 170, 9))
im = Image.alpha_composite(im, luz.filter(ImageFilter.GaussianBlur(20)))
d = ImageDraw.Draw(im, 'RGBA')
d.polygon([(560, 0), (700, 0), (500, 560), (430, 540)], fill=(240, 230, 208, 240))  # manga clara vinda do alto
d.ellipse([400, 500, 520, 610], fill=(214, 176, 140, 255))
d.polygon([(380, 1536), (500, 1536), (480, 700), (420, 700)], fill=(70, 46, 30, 255))
d.ellipse([390, 590, 510, 720], fill=(96, 66, 48, 255))
im = pinceladas(im, [(255, 230, 180)], 220, (300, 380, 600, 760), (10, 40), 30)
im = mar(im, 1080, (22, 46, 62), (220, 210, 180), 1.1)
cenas['07'] = im

# 8 · Resposta: mar calmo, amanhecer, barco ao longe
im = base((60, 70, 96), (34, 60, 74), (214, 160, 112), 0.55)
im = pinceladas(im, [(230, 170, 120), (180, 140, 130), (120, 110, 130)], 900, (0, 300, W, 900), (40, 120), 30)
d = ImageDraw.Draw(im, 'RGBA')
d.ellipse([360, 760, 504, 904], fill=(255, 214, 150, 200))
im = barco(im, 432, 900, 0.7)
im = mar(im, 880, (40, 66, 80), (250, 200, 150), 0.35)
cenas['08'] = im

for k, im in cenas.items():
    vinheta(im).save(f'{OUT}/{k}.png')
print('ok', len(cenas))
