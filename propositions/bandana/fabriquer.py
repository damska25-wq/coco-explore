# Bandana triangle pour labrador : 65 cm de long x 35 cm de haut (+ 1 cm de fond perdu), 150 dpi.
# Sort bandana-coco-explore-impression.png (fond perdu compris), bandana-reperes.png, apercu-bandana.jpg.
from PIL import Image, ImageDraw, ImageFont
import math, random

DPI = 150
cm = lambda x: round(x / 2.54 * DPI)
W, H, B = cm(65), cm(35), cm(1)          # triangle fini + fond perdu
VERT, VERT2, SABLE, TERRA, OCRE = '#223A2E', '#2C4A3B', '#ECE1CB', '#BE5B3B', '#C99A4A'
FR = '../cartes-visite/fonts/Fraunces-600.ttf'
KA = '../cartes-visite/fonts/Karla.ttf'

img = Image.new('RGBA', (W + 2 * B, H + 2 * B), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
# triangle avec fond perdu (pointe en bas)
tri = [(0, 0), (W + 2 * B, 0), ((W + 2 * B) / 2, H + 2 * B)]
d.polygon(tri, fill=VERT)

def paw(draw, cx, cy, s, col, ang=0):
    """Patte du logo (sans le carré), taille s = largeur approx."""
    k = s / 24
    pts = [(12, 16.5, 5.2, 4.2), (5.5, 9.5, 2, 2.6), (10, 6.5, 2, 2.6), (14, 6.5, 2, 2.6), (18.5, 9.5, 2, 2.6)]
    ca, sa = math.cos(ang), math.sin(ang)
    for x, y, rx, ry in pts:
        dx, dy = (x - 12) * k, (y - 12) * k
        px, py = cx + dx * ca - dy * sa, cy + dx * sa + dy * ca
        draw.ellipse((px - rx * k, py - ry * k, px + rx * k, py + ry * k), fill=col)

# semis de petites pattes, plus claires, qui évitent la zone du logo
random.seed(7)
logo_c = ((W + 2 * B) / 2, (H + 2 * B) * 0.54)
for gy in range(cm(2.5), H, cm(5)):
    for gx in range(cm(2), W + 2 * B, cm(5.5)):
        x = gx + (cm(2.7) if (gy // cm(5)) % 2 else 0) + random.randint(-cm(.6), cm(.6))
        y = gy + random.randint(-cm(.6), cm(.6))
        # rester dans le triangle, à distance du bord et du logo
        half = (W + 2 * B) / 2 * (1 - y / (H + 2 * B))
        if abs(x - (W + 2 * B) / 2) > half - cm(3) or y < cm(2):
            continue
        if math.hypot(x - logo_c[0], y - logo_c[1]) < cm(9.5):
            continue
        paw(d, x, y, cm(2.2), VERT2, random.uniform(-.5, .5))

# logo : carré sable + patte terracotta, puis « Coco Explore »
s = cm(7)
cx, cy = logo_c[0], logo_c[1] - cm(2.6)
d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), radius=s / 4, fill=SABLE)
paw(d, cx, cy, s * 0.92, TERRA)
f1 = ImageFont.truetype(FR, cm(2.3))
t = 'Coco Explore'
tw = d.textlength(t, font=f1)
d.text((cx - tw / 2, cy + s / 2 + cm(.9)), t, font=f1, fill='#F8F3E7')
f2 = ImageFont.truetype(KA, cm(1.15))
u = 'cocoexplore.com'
uw = d.textlength(u, font=f2)
d.text((cx - uw / 2, cy + s / 2 + cm(3.7)), u, font=f2, fill=OCRE)

img.save('bandana-coco-explore-impression.png', dpi=(DPI, DPI))

# repères : ligne de coupe (triangle fini) en rouge
r = img.copy(); dr = ImageDraw.Draw(r)
dr.line([(B, B), (W + B, B), ((W + 2 * B) / 2, H + B), (B, B)], fill='red', width=4)
r.save('bandana-reperes.png', dpi=(DPI, DPI))

# aperçu
p = Image.new('RGB', (img.width + 200, img.height + 200), '#DDD8CC')
p.paste(img, (100, 100), img)
p.thumbnail((1600, 1600)); p.save('apercu-bandana.jpg', quality=88)
print(img.size)
