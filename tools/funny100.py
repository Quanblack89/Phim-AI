"""100 phim hài: 10 bạn động vật x 10 tình huống hài. Nhân vật tự sáng tạo."""
import math, sys, json, os, unicodedata, re
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import kids, voice
import animals as A
from animals import eyes, mouth, star, heart, layer, rot, dk, lt, cc, lines_speed, note

# ---------------- new animals ----------------
def rabbit(d, x, y, t, s=1.0, eye="open", m="smile", col=(246, 246, 250)):
    d.ellipse((x - 50 * s, y - 110 * s, x + 50 * s, y), fill=cc(col), outline=(180, 180, 195, 255), width=3)
    d.ellipse((x - 30 * s, y - 85 * s, x + 30 * s, y - 6 * s), fill=(255, 232, 238, 255))
    for sx in (-28, 28): d.ellipse((x + sx * s - 24 * s, y - 16 * s, x + sx * s + 24 * s, y + 6 * s), fill=cc(col), outline=(180, 180, 195, 255), width=2)
    hy = y - 150 * s; wig = math.sin(t * 3) * 6 * s
    for side in (-1, 1):
        ex = x + side * 24 * s
        d.ellipse((ex - 17 * s + side * wig, hy - 155 * s, ex + 17 * s + side * wig, hy - 30 * s), fill=cc(col), outline=(180, 180, 195, 255), width=3)
        d.ellipse((ex - 8 * s + side * wig, hy - 140 * s, ex + 8 * s + side * wig, hy - 45 * s), fill=(250, 190, 205, 255))
    d.ellipse((x - 52 * s, hy - 50 * s, x + 52 * s, hy + 50 * s), fill=cc(col), outline=(180, 180, 195, 255), width=3)
    eyes(d, x, hy - 6 * s, s, 20, 11, eye, t=t)
    d.ellipse((x - 7 * s, hy + 8 * s, x + 7 * s, hy + 18 * s), fill=(240, 120, 150, 255))
    mouth(d, x, hy + 24 * s, s * 0.8, m)
    if m == "smile": d.rectangle((x - 6 * s, hy + 28 * s, x + 6 * s, hy + 40 * s), fill=(255, 255, 255, 255), outline=INK)
    for side in (-1, 1): d.ellipse((x + side * 34 * s - 9 * s, hy + 8 * s, x + side * 34 * s + 9 * s, hy + 18 * s), fill=(250, 170, 190, 200))

def bear(d, x, y, t, s=1.0, eye="open", m="smile", col=(160, 105, 60)):
    d.ellipse((x - 62 * s, y - 125 * s, x + 62 * s, y), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 38 * s, y - 95 * s, x + 38 * s, y - 8 * s), fill=lt(col, 0.5))
    for sx in (-32, 32): d.ellipse((x + sx * s - 24 * s, y - 20 * s, x + sx * s + 24 * s, y + 6 * s), fill=dk(col, 0.85), outline=dk(col), width=2)
    hy = y - 165 * s
    for side in (-1, 1):
        ex, ey = x + side * 44 * s, hy - 42 * s
        d.ellipse((ex - 22 * s, ey - 22 * s, ex + 22 * s, ey + 22 * s), fill=cc(col), outline=dk(col), width=3); d.ellipse((ex - 11 * s, ey - 11 * s, ex + 11 * s, ey + 11 * s), fill=lt(col, 0.5))
    d.ellipse((x - 60 * s, hy - 56 * s, x + 60 * s, hy + 56 * s), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 32 * s, hy + 2 * s, x + 32 * s, hy + 46 * s), fill=lt(col, 0.55))
    eyes(d, x, hy - 14 * s, s, 24, 11, eye, t=t)
    d.ellipse((x - 12 * s, hy + 6 * s, x + 12 * s, hy + 20 * s), fill=INK)
    mouth(d, x, hy + 30 * s, s * 0.8, m)

def pig(d, x, y, t, s=1.0, eye="open", m="smile", col=(248, 178, 188)):
    d.arc((x + 40 * s, y - 80 * s, x + 80 * s, y - 40 * s), 90, 400, fill=dk(col, 0.85), width=int(6 * s))
    d.ellipse((x - 58 * s, y - 115 * s, x + 58 * s, y), fill=cc(col), outline=dk(col, 0.75), width=3)
    for sx in (-30, 30): d.rounded_rectangle((x + sx * s - 16 * s, y - 22 * s, x + sx * s + 16 * s, y + 4 * s), int(6 * s), fill=dk(col, 0.8))
    hy = y - 152 * s
    for side in (-1, 1):
        d.polygon([(x + side * 20 * s, hy - 45 * s), (x + side * 60 * s, hy - 70 * s), (x + side * 52 * s, hy - 20 * s)], fill=dk(col, 0.88), outline=dk(col, 0.7))
    d.ellipse((x - 56 * s, hy - 52 * s, x + 56 * s, hy + 52 * s), fill=cc(col), outline=dk(col, 0.75), width=3)
    d.ellipse((x - 24 * s, hy + 0 * s, x + 24 * s, hy + 30 * s), fill=dk(col, 0.88), outline=dk(col, 0.7), width=2)
    for side in (-1, 1): d.ellipse((x + side * 9 * s - 4 * s, hy + 10 * s, x + side * 9 * s + 4 * s, hy + 20 * s), fill=dk(col, 0.5))
    eyes(d, x, hy - 18 * s, s, 24, 11, eye, t=t)
    mouth(d, x, hy + 38 * s, s * 0.7, m)

def duck(d, x, y, t, s=1.0, eye="open", m="smile", col=(250, 215, 70)):
    f = math.sin(t * 10) * 8 * s
    for side in (-1, 1): d.ellipse((x + side * 52 * s - 18 * s, y - 90 * s - f * side * 0.3, x + side * 52 * s + 18 * s, y - 40 * s), fill=dk(col, 0.9), outline=dk(col, 0.7))
    d.ellipse((x - 55 * s, y - 120 * s, x + 55 * s, y - 6 * s), fill=cc(col), outline=dk(col, 0.7), width=3)
    for sx in (-24, 24): d.ellipse((x + sx * s - 22 * s, y - 12 * s, x + sx * s + 22 * s, y + 6 * s), fill=(245, 140, 40, 255))
    hy = y - 150 * s
    d.ellipse((x - 48 * s, hy - 48 * s, x + 48 * s, hy + 48 * s), fill=cc(col), outline=dk(col, 0.7), width=3)
    for k in (-8, 0, 8): d.line((x + k * s, hy - 46 * s, x + k * 2 * s, hy - 64 * s), fill=dk(col, 0.7), width=int(4 * s))
    eyes(d, x, hy - 12 * s, s, 18, 11, eye, t=t)
    d.ellipse((x - 30 * s, hy + 6 * s, x + 30 * s, hy + 26 * s), fill=(245, 140, 40, 255), outline=(200, 100, 20, 255), width=2)
    if m in ("o", "wide"): d.ellipse((x - 22 * s, hy + 20 * s, x + 22 * s, hy + 36 * s), fill=(215, 110, 30, 255))

HEROES = {  # key: (full name, short name, voice pitch, color for cards)
    "cat": ("Mèo Mướp", "Mướp", 1.2), "dog": ("Chó Lu", "Lu", 0.92), "monkey": ("Khỉ Tít", "Tít", 1.16), "elephant": ("Voi Bông", "Bông", 0.7),
    "penguin": ("Cánh cụt Pin", "Pin", 1.26), "frog": ("Ếch Ộp", "Ộp", 0.84), "rabbit": ("Thỏ Nhí", "Nhí", 1.3), "bear": ("Gấu Mập", "Mập", 0.66),
    "pig": ("Heo Ủn", "Ủn", 0.96), "duck": ("Vịt Kíp", "Kíp", 1.22)}
KEYS = list(HEROES)
SPK_COL = {"cat": (230, 130, 30), "dog": (150, 95, 50), "monkey": (130, 80, 40), "elephant": (110, 115, 135), "penguin": (40, 60, 110), "frog": (50, 150, 60),
           "rabbit": (200, 90, 140), "bear": (120, 75, 40), "pig": (215, 100, 120), "duck": (200, 140, 20)}
for k, (full, short, p) in HEROES.items():
    kids.SPEAKERS[short] = SPK_COL[k] + (255,); voice.VOICES[short] = (p, 1.0 if p > 0.8 else 1.08)

TOP = {"cat": 215, "dog": 215, "monkey": 202, "elephant": 215, "penguin": 166, "frog": 175, "rabbit": 202, "bear": 222, "pig": 205, "duck": 200}
NOSE = {"cat": 145, "dog": 144, "monkey": 136, "elephant": 140, "penguin": 104, "frog": 100, "rabbit": 138, "bear": 152, "pig": 136, "duck": 134}
FACE = {k: v + 10 for k, v in NOSE.items()}

def hero(k, d, x, y, t, s=1.0, eye="open", m="smile"):
    if k == "cat": A.cat(d, x, y, t, s, eye, m)
    elif k == "dog": A.dog(d, x, y, t, s, eye, m)
    elif k == "monkey": A.monkey(d, x, y, t, s, eye, m, arm=0.35)
    elif k == "elephant": A.elephant(d, x, y, t, s * 0.82, trunk=0.25, eye=eye, m=m)
    elif k == "penguin": A.penguin(d, x, y, t, s, eye, m, flap=0.6)
    elif k == "frog": A.frog(d, x, y, t, s * 0.95, 0, eye, m)
    else: {"rabbit": rabbit, "bear": bear, "pig": pig, "duck": duck}[k](d, x, y, t, s, eye, m)

def hero_rot(img, k, x, y, t, ang, s=1.0, eye="open", m="smile", cy=None):
    lay = layer(); hero(k, ImageDraw.Draw(lay), x, y, t, s, eye, m)
    return rot(img, lay, ang, x, y - 100 * s if cy is None else cy)

# ---------------- props ----------------
def balloon(d, x, y, r, col, sx=None, sy=None):
    if sx is not None: d.line((x, y + r, sx, sy), fill=(90, 90, 100, 255), width=2)
    d.ellipse((x - r * 0.85, y - r, x + r * 0.85, y + r), fill=col + (255,), outline=dk(col), width=2)
    d.polygon([(x - 6, y + r + 8), (x + 6, y + r + 8), (x, y + r - 2)], fill=dk(col))
    d.ellipse((x - r * 0.5, y - r * 0.7, x - r * 0.2, y - r * 0.3), fill=(255, 255, 255, 150))
def leaf(d, x, y, s=1.0, col=(240, 180, 40)):
    d.polygon([(x - 22 * s, y), (x - 6 * s, y - 12 * s), (x + 22 * s, y), (x - 6 * s, y + 12 * s)], fill=col + (255,), outline=dk(col)); d.line((x - 22 * s, y, x + 22 * s, y), fill=dk(col), width=2)
def bubble(d, x, y, r=26):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 235, 255, 90), outline=(120, 180, 230, 255), width=3); d.arc((x - r * 0.6, y - r * 0.6, x + r * 0.2, y + r * 0.2), 180, 260, fill=(255, 255, 255, 255), width=4)
def target(d, kind, x, y, t, s=1.0):
    if kind == "butterfly": A.butterfly(d, x, y, t, s)
    elif kind == "balloon": balloon(d, x, y, 28 * s, (230, 60, 60), x + 4, y + 90 * s)
    elif kind == "leaf": leaf(d, x, y, 1.2 * s)
    else: bubble(d, x, y, 26 * s)
def bush(d, x, y, w=1.0):
    for dx, dy, r in ((-80, -40, 60), (0, -70, 75), (80, -40, 60), (-40, -10, 55), (40, -10, 55)):
        d.ellipse((x + dx * w - r * w, y + dy * w - r * w, x + dx * w + r * w, y + dy * w + r * w), fill=(70, 160, 70, 255), outline=(50, 120, 50, 255), width=2)
def leafpile(d, x, y):
    for k in range(40):
        a = k * 2.4; r = 20 + (k * 37 % 90)
        leaf(d, x + r * math.cos(a) * 1.3, y - abs(r * math.sin(a)) * 0.9, 1.0, [(240, 160, 40), (220, 110, 40), (200, 150, 60)][k % 3])
def mud(d, x, y): d.ellipse((x - 140, y - 30, x + 140, y + 25), fill=(120, 85, 50, 255)); d.ellipse((x - 100, y - 20, x + 60, y + 10), fill=(140, 100, 60, 255))
def mudspots(d, x, y):
    for dx, dy, r in ((-30, -60, 14), (20, -90, 10), (35, -40, 16), (-20, -150, 12), (25, -175, 9)): d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=(120, 85, 50, 255))
def hat(d, x, yt, s=1.0, col=(240, 90, 80)):
    d.ellipse((x - 54 * s, yt - 12 * s, x + 54 * s, yt + 8 * s), fill=(240, 210, 120, 255), outline=(170, 140, 60, 255), width=2)
    d.chord((x - 32 * s, yt - 48 * s, x + 32 * s, yt + 16 * s), 180, 360, fill=(240, 210, 120, 255), outline=(170, 140, 60, 255), width=2)
    d.rectangle((x - 32 * s, yt - 12 * s, x + 32 * s, yt - 4 * s), fill=col + (255,))
def party_hat(d, x, yt, col=(90, 160, 240)): d.polygon([(x - 26, yt), (x + 26, yt), (x, yt - 60)], fill=col + (255,), outline=dk(col)); star(d, x, yt - 62, 9)
def crate(d, x, y, w=110, h=90):
    d.rectangle((x - w / 2, y - h, x + w / 2, y), fill=(200, 150, 90, 255), outline=(130, 90, 50, 255), width=3)
    d.line((x - w / 2, y - h, x + w / 2, y), fill=(150, 105, 60, 255), width=4); d.line((x - w / 2, y - h / 2, x + w / 2, y - h / 2), fill=(150, 105, 60, 255), width=3)
def tree(d, x, y=500, top=150):
    d.rectangle((x - 30, top, x + 30, y), fill=(130, 90, 50, 255), outline=(90, 60, 30, 255), width=3)
    for dx, dy, r in ((-80, 20, 85), (80, 20, 85), (0, -40, 110), (0, 50, 90)): d.ellipse((x + dx - r, top + dy - r, x + dx + r, top + dy + r), fill=(80, 170, 80, 255))
def stone(d, x, y): d.chord((x - 26, y - 26, x + 26, y + 10), 180, 360, fill=(150, 145, 140, 255), outline=(100, 95, 90, 255), width=2)
def bucket(d, x, y, col=(80, 140, 220)): d.polygon([(x - 70, y - 120), (x + 70, y - 120), (x + 55, y), (x - 55, y)], fill=col + (255,), outline=dk(col), width=3); d.ellipse((x - 70, y - 132, x + 70, y - 108), fill=dk(col, 0.8))
def cake(d, x, y, s=1.0, col=(250, 170, 200)):
    d.rounded_rectangle((x - 50 * s, y - 34 * s, x + 50 * s, y), int(8 * s), fill=(250, 235, 210, 255), outline=(190, 160, 120, 255), width=2)
    d.rounded_rectangle((x - 50 * s, y - 44 * s, x + 50 * s, y - 26 * s), int(8 * s), fill=col + (255,))
    for k in range(5): d.ellipse((x - 44 * s + k * 22 * s - 6 * s, y - 30 * s, x - 44 * s + k * 22 * s + 6 * s, y - 18 * s), fill=col + (255,))
    d.ellipse((x - 8 * s, y - 60 * s, x + 8 * s, y - 44 * s), fill=(220, 30, 50, 255)); d.line((x, y - 60 * s, x + 6 * s, y - 72 * s), fill=(60, 140, 60, 255), width=2)
def wind(d, x, y, k, col=(200, 230, 255, 230)):
    for j in range(5): d.arc((x + j * 30 * k, y - 60 + j * 22, x + 160 * k + j * 30 * k, y + j * 22), 300, 60, fill=col, width=5)
def basket(d, x, y): d.chord((x - 70, y - 90, x + 70, y + 10), 0, 180, fill=(190, 140, 80, 255), outline=(130, 90, 50, 255), width=3); d.arc((x - 50, y - 120, x + 50, y - 20), 180, 360, fill=(130, 90, 50, 255), width=5)

def slip_item(d, kind, x, y, i=0):
    if kind == "peel": A.banana(d, x, y, 1.0, True, i)
    elif kind == "soap": d.rounded_rectangle((x - 22, y - 10, x + 22, y + 10), 7, fill=(250, 190, 210, 255), outline=(200, 130, 160, 255), width=2); bubble(d, x + 18, y - 18, 8)
    elif kind == "marble":
        for j in range(3): c = [(230, 60, 60), (60, 130, 230), (60, 180, 90)][(i + j) % 3]; d.ellipse((x - 26 + j * 18 - 8, y - 8, x - 26 + j * 18 + 8, y + 8), fill=c + (255,), outline=dk(c))
    else: d.chord((x - 30, y - 22, x + 30, y + 22), 0, 180, fill=(60, 150, 60, 255)); d.chord((x - 24, y - 16, x + 24, y + 16), 0, 180, fill=(240, 80, 80, 255))

def plants(d, kind, x0=760):
    for j in range(4):
        x = x0 + j * 110
        d.line((x, 500, x, 410), fill=(60, 140, 60, 255), width=6)
        for side in (-1, 1): d.ellipse((x + side * 22 - 16, 450 - 8, x + side * 22 + 16, 450 + 8), fill=(80, 170, 80, 255))
        if kind == "rose":
            for a in range(6): d.ellipse((x + 12 * math.cos(a) - 10, 400 + 12 * math.sin(a) - 10, x + 12 * math.cos(a) + 10, 400 + 12 * math.sin(a) + 10), fill=(230, 60, 80, 255))
        elif kind == "sun":
            for a in range(10): d.ellipse((x + 24 * math.cos(a * 0.63) - 10, 395 + 24 * math.sin(a * 0.63) - 10, x + 24 * math.cos(a * 0.63) + 10, 395 + 24 * math.sin(a * 0.63) + 10), fill=(250, 200, 40, 255))
            d.ellipse((x - 14, 381, x + 14, 409), fill=(130, 80, 30, 255))
        elif kind == "tomato":
            for dx, dy in ((-14, 420), (12, 400), (18, 440)): d.ellipse((x + dx - 11, dy - 11, x + dx + 11, dy + 11), fill=(230, 50, 40, 255))
        else:
            for dx in (-20, 0, 20): d.ellipse((x + dx - 14, 470, x + dx + 14, 500), fill=(110, 190, 80, 255), outline=(60, 130, 50, 255))
def sniff_obj(d, kind, x, y):
    if kind == "flower":
        d.line((x, y + 40, x, y), fill=(60, 140, 60, 255), width=4)
        for a in range(6): d.ellipse((x + 10 * math.cos(a) - 8, y + 10 * math.sin(a) - 8, x + 10 * math.cos(a) + 8, y + 10 * math.sin(a) + 8), fill=(240, 120, 180, 255))
    elif kind == "pepper": d.rounded_rectangle((x - 14, y - 10, x + 14, y + 36), 8, fill=(240, 240, 240, 255), outline=INK, width=2); d.rectangle((x - 14, y - 18, x + 14, y - 6), fill=(90, 90, 100, 255))
    elif kind == "dandelion":
        d.line((x, y + 50, x, y), fill=(60, 140, 60, 255), width=3)
        for a in range(14): d.line((x, y, x + 20 * math.cos(a * 0.45), y + 20 * math.sin(a * 0.45)), fill=(250, 250, 250, 255), width=2)
    else:
        for a in range(6): d.ellipse((x + 18 * math.cos(a) - 14, y + 12 * math.sin(a) - 14, x + 18 * math.cos(a) + 14, y + 12 * math.sin(a) + 14), fill=(190, 185, 180, 200))
def tree_target(d, kind, x, y, t):
    if kind == "apple": d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(220, 40, 40, 255)); d.line((x, y - 20, x + 4, y - 32), fill=(90, 60, 30, 255), width=3)
    elif kind == "mango": d.ellipse((x - 16, y - 24, x + 16, y + 24), fill=(250, 190, 40, 255), outline=(200, 140, 20, 255))
    elif kind == "kite":
        d.polygon([(x, y - 40), (x + 30, y), (x, y + 40), (x - 30, y)], fill=(240, 80, 80, 255), outline=dk((240, 80, 80))); d.line((x, y + 40, x + 20 * math.sin(t * 3), y + 110), fill=(90, 90, 100, 255), width=2)
    else: d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=(60, 140, 230, 255), outline=dk((60, 140, 230))); d.arc((x - 24, y - 10, x + 24, y + 10), 0, 180, fill=(255, 255, 255, 255), width=3)
def cream_face(d, x, y):
    for dx, dy, r in ((0, 0, 48), (-34, 14, 24), (32, 18, 22), (-10, -30, 26), (18, 30, 20)): d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=(255, 250, 245, 255))
    for dx, dy in ((-18, -4), (18, -4)): d.ellipse((x + dx - 9, y + dy - 9, x + dx + 9, y + dy + 9), fill=(255, 255, 255, 255), outline=INK, width=2); d.ellipse((x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4), fill=INK)
    d.ellipse((x - 8, y - 66, x + 8, y - 50), fill=(220, 30, 50, 255))

def bank(t):
    img = grad((160, 215, 250), (225, 242, 255)); d = ImageDraw.Draw(img); A.sun(d); A.cloud(d, 240 + t * 6, 90)
    d.polygon([(0, 230), (400, 200), (800, 240), (W, 210), (W, 362), (0, 362)], fill=(120, 195, 100, 255))
    d.rectangle((0, 362, W, H), fill=(80, 160, 210, 255))
    return img
def ripples(d, t):
    for k in range(12): x = (k * 120 + t * 30) % (W + 80) - 40; d.arc((x, 380 + (k % 4) * 40, x + 70, 396 + (k % 4) * 40), 200, 340, fill=(200, 235, 250, 255), width=3)
def reflect(img, lay, y0):
    fl = lay.transpose(Image.FLIP_TOP_BOTTOM); ref = layer(); ref.paste(fl, (0, int(2 * y0 - H)), fl)
    r, g, b, a = ref.split(); a = a.point(lambda v: int(v * 0.45)); ref = Image.merge("RGBA", (r, g, b, a))
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).rectangle((0, int(y0), W, H), fill=255)
    clip = layer(); clip.paste(ref, (0, 0), mask)
    return Image.alpha_composite(img, clip)

BG = {"garden": A.garden, "yard": A.yard, "jungle": A.jungle, "river": A.river, "ice": A.ice, "bank": bank}

# ---------------- gags ----------------
# Each gag: (title tpl, lesson, colors, bgs, variants[(word, kind, extra)], scenes(c) -> list of (dur, fn, subs))
def g_jump(c):
    H, F, o, kind, p, pk = c["H"], c["F"], c["o"], c["kind"], c["p"], c["pk"]
    bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); hero(H, d, 440, 500, t, eye="big"); a = t * 1.6
        target(d, kind, 720 + 130 * math.cos(a), 250 + 50 * math.sin(a * 2), t); return img
    def place(d, x, y):
        if pk == "pot": A.pot(d, x, 505)
        elif pk == "bush": bush(d, x, 500)
        elif pk == "pile": leafpile(d, x, 505)
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        if pk == "mud": mud(d, 900, 505)
        if u < 0.35: place(d, 900, 505); hero(H, d, 400, 500, t, eye="big"); target(d, kind, 720, 220, t)
        elif u < 0.6:
            k = (u - 0.35) / 0.25; x = 400 + k * 500; y = 500 - math.sin(k * math.pi) * 250
            img = hero_rot(img, H, x, y, t, -k * 35, eye="big", m="o"); d = ImageDraw.Draw(img); place(d, 900, 505); target(d, kind, 720 + k * 300, 220 - k * 110, t)
        else:
            if pk == "mud": hero(H, d, 900, 505, t, eye="dizzy", m="o"); mudspots(d, 900, 505)
            else: img = hero_rot(img, H, 900, 575, t, 14, eye="dizzy", m="o"); d = ImageDraw.Draw(img); place(d, 900, 505)
            for k in range(4): star(d, 900 + 90 * math.cos(t * 4 + k * 1.6), 290 + 20 * math.sin(t * 4 + k * 1.6))
            target(d, kind, 1120, 100 + 10 * math.sin(t * 3), t, 0.8)
        return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(H, d, 560, 500, t, eye="open" if u < 0.35 else "cross", m="o" if u > 0.35 else "smile")
        if pk == "mud": mudspots(d, 560, 500)
        else:
            for j in range(4): leaf(d, 530 + j * 20, 500 - TOP[H] + 4 + (j % 2) * 8, 0.7, [(70, 160, 70), (240, 160, 40)][pk == "pile"])
        if u < 0.35: tx, ty = 900 - u / 0.35 * 340, 180 + u / 0.35 * (320 - NOSE[H] - 180 + 500 - 320)
        else: tx, ty = 560, 500 - NOSE[H] - (20 if kind == "balloon" else 0)
        target(d, kind, tx, ty, t if u < 0.35 else t * 0.3, 0.75)
        hero(F, d, 980, 500, t, 0.85, eye="closed" if u > 0.3 else "open", m="wide" if u > 0.3 else "smile"); return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); hero(H, d, 560, 500, t, eye="closed")
        for k in range(3): a = t * 1.2 + k * 2.1; target(d, kind, 560 + 230 * math.cos(a), 250 + 60 * math.sin(a), t + k, 0.8)
        for k in range(3): heart(d, 480 + k * 80, 170 - (t * 30 + k * 25) % 80, 12)
        hero(F, d, 1000, 500, t, 0.85, eye="closed"); return img
    h, f, Fn = c["h"], c["f"], c["Fn"]
    return [(8, s1, [(0, f"{c['Hn']} đang chơi ngoài trời thì thấy {o} bay lơ lửng."), (0.6, f"{h}: {o.capitalize()} ơi, đợi tớ với!")]),
            (9, s2, [(0, f"{h} lấy đà, rồi nhảy phốc lên một cái."), (0.55, f"Ối! Hụt mất rồi. {h} rơi tõm vào {p}.")]),
            (9, s3, [(0, f"{Fn} đi ngang qua, cười khúc khích."), (0.35, f"{f}: {h} ơi, {o} đang đậu trên mũi cậu kìa!")]),
            (9, s4, [(0, f"{h} ngồi yên, thở thật nhẹ nhàng."), (0.45, f"{h}: Thì ra không cần vội. Bình tĩnh là được!")])]

def silhouette(img, k, x, y, t, s=1.0, ang=0, alpha=80):
    lay = layer(); hero(k, ImageDraw.Draw(lay), x, y, t, s, "open", "smile")
    if ang: lay = lay.rotate(ang, center=(x, y - 100), resample=Image.BICUBIC)
    a = lay.split()[3].point(lambda v: alpha if v > 0 else 0); sil = Image.new("RGBA", (W, H), (40, 45, 70, 0)); sil.putalpha(a)
    return Image.alpha_composite(img, sil)
def g_shadow(c):
    H, F = c["H"], c["F"]; bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); x = 280 + t / dur * 300; img = silhouette(img, H, x + 230, 480, t, 1.05); d = ImageDraw.Draw(img)
        hero(H, d, x, 500, t, eye="big" if t > dur * 0.5 else "open", m="o" if t > dur * 0.5 else "smile"); return img
    def s2(t, dur):
        img = bg(t); u = t / dur
        if u < 0.5: x = 640 + 260 * math.sin(t * 2.2); img = silhouette(img, H, x + 230, 480, t, 1.05); d = ImageDraw.Draw(img); hero(H, d, x, 500, t, eye="big", m="o"); lines_speed(d, x - 60 * math.copysign(1, math.cos(t * 2.2)), 400, 3, 90)
        else:
            a = (t * (500 + 900 * u)) % 360; img = silhouette(img, H, 870, 480, t, 1.05, -a); img = hero_rot(img, H, 640, 500, t, -a, eye="big")
            d = ImageDraw.Draw(img)
            for k in range(5): aa = t * 6 + k; d.arc((480, 230, 800, 550), math.degrees(aa), math.degrees(aa) + 40, fill=(255, 255, 255, 220), width=6)
        return img
    def s3(t, dur):
        img = bg(t); img = silhouette(img, H, 820, 520, t, 1.0, 85); img = hero_rot(img, H, 560, 520, t, 85, eye="dizzy", m="o"); d = ImageDraw.Draw(img)
        for k in range(4): star(d, 470 + 90 * math.cos(t * 4 + k * 1.6), 380 + 25 * math.sin(t * 4 + k * 1.6))
        hero(F, d, 1050, 500, t, 0.85, eye="open", m="smile"); return img
    def s4(t, dur):
        img = bg(t); b = abs(math.sin(t * 4)) * 25; a = math.sin(t * 4) * 12
        img = silhouette(img, H, 760, 480 - b, t, 1.05, a); img = hero_rot(img, H, 520, 500 - b, t, a, eye="closed")
        d = ImageDraw.Draw(img); hero(F, d, 1060, 500 - abs(math.sin(t * 4 + 1)) * 20, t, 0.85, eye="closed")
        for k in range(4): note(d, 400 + k * 150, 200 - (t * 40 + k * 35) % 110, 1.0); return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"Trời nắng to. {c['Hn']} thấy có ai đó cứ đi theo mình."), (0.55, f"{h}: Ai đấy? Sao cứ bắt chước tớ thế?")]),
            (9, s2, [(0, f"{h} chạy sang trái, rồi chạy sang phải. Cái bóng vẫn đuổi theo!"), (0.55, f"{h} quay vòng vòng để bắt, chóng mặt quá!")]),
            (9, s3, [(0, f"{f}: {h} ơi, đó là cái bóng của cậu mà!"), (0.5, f"{h}: Cái bóng á? Thế nó có ăn vụng bánh của tớ không?")]),
            (9, s4, [(0, f"{f}: Không đâu. Cái bóng chỉ thích nhảy theo cậu thôi."), (0.5, f"Thế là {h} và cái bóng cùng nhảy một điệu thật vui.")])]

ITEMS = [(250, 515), (330, 540), (420, 520), (510, 545), (590, 515)]
def g_slip(c):
    H, F, o, kind = c["H"], c["F"], c["o"], c["kind"]; bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; n = min(5, int(u * 6))
        for i in range(n): slip_item(d, kind, *ITEMS[i], i)
        hero(H, d, 780, 500, t, eye="closed", m="wide")
        k = (t * 1.6) % 1; slip_item(d, kind, 760 - k * 400, 330 - math.sin(k * math.pi) * 120 + k * 180, int(t)); return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img)
        for i in range(5): slip_item(d, kind, *ITEMS[i], i)
        hero(H, d, 760, 500, t, eye="closed", m="smile"); hero(F, d, 1080, 500, t, 0.82, eye="open", m="o"); return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        for i in range(5): slip_item(d, kind, *ITEMS[i], i)
        if u < 0.35: x, y, ang, e, m = 820 - u / 0.35 * 400, 500, 0, "open", "smile"
        elif u < 0.7: k = (u - 0.35) / 0.35; x, y, ang, e, m = 420 - k * 150, 500 - math.sin(k * math.pi) * 200, k * 270, "big", "o"
        else: x, y, ang, e, m = 270, 520, 90, "dizzy", "o"
        img = hero_rot(img, H, x, y, t, ang, eye=e, m=m); d = ImageDraw.Draw(img)
        if u < 0.35: lines_speed(d, x + 220, 420)
        if u >= 0.7:
            for k in range(4): star(d, 220 + 80 * math.cos(t * 4 + k * 1.6), 390 + 20 * math.sin(t * 4 + k * 1.6))
        hero(F, d, 1060, 500, t, 0.82, eye="big", m="o"); return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        for i in range(max(0, 5 - int(u * 6))): slip_item(d, kind, *ITEMS[i], i)
        basket(d, 680, 505); hero(H, d, 520, 500, t, eye="closed"); hero(F, d, 960, 500, t, 0.85, eye="closed"); return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Hn']} chơi xong, để {o} vương vãi khắp nơi."), (0.6, f"{h}: Lát nữa tớ dọn sau!")]),
            (9, s2, [(0, f"{f}: {h} ơi, cất {o} đi, kẻo trượt ngã đấy."), (0.55, f"{h}: Không sao đâu, tớ cẩn thận lắm!")]),
            (9, s3, [(0, f"Vừa nói xong, {h} chạy đi và giẫm ngay phải {o}."), (0.65, f"{h}: Ối ối ối! Ái da!")]),
            (9, s4, [(0, f"{h}: Từ giờ, chơi xong là tớ dọn luôn."), (0.55, f"{f}: Đúng rồi! Gọn gàng thì ai cũng an toàn.")])]

BCOL = {"đỏ": (230, 60, 60), "xanh": (60, 130, 230), "vàng": (250, 195, 40), "tím": (160, 90, 210)}
def g_balloon(c):
    H, F, o = c["H"], c["F"], c["o"]; col = BCOL[o]; bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; r = 20 + 60 * u + 4 * math.sin(t * 8)
        hero(H, d, 560, 500, t, eye="closed", m="o"); bx, by = 560 + 30 + r * 0.8, 500 - FACE[H] - r * 0.7
        balloon(d, bx, by, r, col); hero(F, d, 1020, 500, t, 0.82); return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; r = 80 + 60 * u; y = 500 - max(0, u - 0.3) * 200
        hero(H, d, 560, y, t, eye="big", m="o"); balloon(d, 560, y - TOP[H] - r - 20, r, col, 560, y - TOP[H] + 30)
        hero(F, d, 1020, 500, t, 0.82, eye="big", m="o"); return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; hx = 640 + 40 * math.sin(t * 2); hy = 300 - 40 * math.sin(t * 1.3)
        fx = 250 + min(1, u * 1.6) * 330
        hero(H, d, hx, hy, t, 0.6, eye="big", m="o"); balloon(d, hx, hy - TOP[H] * 0.6 - 100, 90, col, hx, hy - TOP[H] * 0.6 + 20)
        hero(F, d, fx, 500, t, 0.85, eye="open", m="o")
        if u > 0.55: d.line((hx, hy - 60, fx + 40, 500 - 120), fill=(90, 90, 100, 255), width=3)
        return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img)
        for k in range(6):
            bx = 420 + k * 90; by = 150 + 25 * math.sin(t * 2 + k)
            balloon(d, bx, by, 32, list(BCOL.values())[k % 4], 640 + (k - 3) * 8, 340)
        hero(H, d, 560, 500, t, eye="closed"); hero(F, d, 760, 500, t, 0.85, eye="closed")
        for k in range(3): heart(d, 900 + k * 60, 300 - (t * 30 + k * 30) % 90, 12)
        return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Hn']} thổi một quả bóng bay màu {o}."), (0.55, f"{h}: Phù, phù! To nữa, to nữa nào!")]),
            (9, s2, [(0, f"Quả bóng to dần, to dần, rồi nhấc bổng {h} lên!"), (0.6, f"{h}: Ơ kìa, tớ đang bay này!")]),
            (9, s3, [(0, f"{h} bay qua ngọn cây. {c['Fn']} chạy theo, nắm lấy sợi dây."), (0.6, f"{f}: Bám chắc vào, tớ kéo cậu xuống!")]),
            (9, s4, [(0, "Hai bạn xì bớt hơi, rồi chia ra thành nhiều quả bóng nhỏ."), (0.5, f"{h}: Bóng vừa vừa thôi, thế mới chơi cùng nhau được!")])]

def g_hose(c):
    H, F, o, kind = c["H"], c["F"], c["o"], c["kind"]; bg = BG[c["bg"]]
    def base(t):
        img = bg(t); d = ImageDraw.Draw(img); plants(d, kind)
        d.rectangle((90, 380, 130, 500), fill=(150, 150, 160, 255)); d.rectangle((110, 380, 170, 400), fill=(150, 150, 160, 255)); return img, d
    def hose(d, nx, ny): d.line([(170, 390), (230, 500), (350, 505), (nx - 40, ny + 30), (nx, ny)], fill=(60, 160, 70, 255), width=10, joint="curve")
    def s1(t, dur):
        img, d = base(t); hero(H, d, 420, 500, t); nx, ny = 500, 400; hose(d, nx, ny)
        hero(F, d, 1150, 500, t, 0.8); return img
    def s2(t, dur):
        img, d = base(t); u = t / dur; hero(H, d, 420, 500, t, eye="big", m="o"); a = math.sin(t * 5) * 1.1
        nx, ny = 500 + 40 * math.cos(a), 400 + 40 * math.sin(a); hose(d, nx, ny)
        if u < 0.45: A.spray(d, nx, ny, nx + 320 * math.cos(a), ny + 200 * math.sin(a), t, 20, 60)
        else: A.spray(d, nx, ny, 1150, 300, t); A.drench(d, 1150, 260, t)
        hero(F, d, 1150, 500, t, 0.8, eye="closed" if u > 0.45 else "open", m="o"); return img
    def s3(t, dur):
        img, d = base(t); hero(H, d, 420, 500, t, eye="closed", m="o"); nx, ny = 560, 330; hose(d, nx, ny)
        A.spray(d, nx, ny, 430, 500 - FACE[H], t, 20, 40); A.drench(d, 420, 500 - TOP[H] - 10, t); A.drench(d, 1150, 260, t)
        hero(F, d, 1150, 500, t, 0.8, eye="closed", m="wide"); return img
    def s4(t, dur):
        img, d = base(t); u = min(1, t / dur * 1.6)
        for i, cl in enumerate([(240, 70, 70), (250, 150, 40), (250, 220, 60), (90, 190, 90), (70, 140, 230), (150, 90, 210)]):
            r = 300 - i * 15; d.arc((900 - r, 420 - r, 900 + r, 420 + r), 180, 180 + 180 * u, fill=cl + (210,), width=14)
        plants(d, kind); hero(H, d, 420, 500, t, eye="closed"); nx, ny = 500, 400; hose(d, nx, ny); A.spray(d, nx, ny, 900, 400, t, 22, 140)
        hero(F, d, 620, 500, t, 0.8, eye="closed"); return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Hn']} muốn tưới {o} cho thật tươi tốt."), (0.6, f"{h}: Mở nước nào!")]),
            (9, s2, [(0, "Vòi nước giật mạnh, quay lung tung như một con rắn!"), (0.5, f"{f}: Ối, ướt hết tớ rồi!")]),
            (9, s3, [(0, f"{h} cố giữ vòi, nhưng nước lại phun ngược vào mặt mình."), (0.55, f"{h}: Phì phì! Giờ thì cả hai cùng ướt rồi.")]),
            (9, s4, [(0, f"{h} giữ vòi thật chắc. Nước tưới đều, cầu vồng hiện ra."), (0.5, f"{h}: Xin lỗi {f} nhé. Lần sau tớ mở nước nhỏ thôi.")])]

def g_sneeze(c):
    H, F, o, kind = c["H"], c["F"], c["o"], c["kind"]; bg = BG[c["bg"]]; hc = c["hatcol"]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(H, d, 520, 500, t, eye="closed" if u > 0.55 else "open", m="o" if u > 0.55 else "smile")
        sniff_obj(d, kind, 590, 500 - NOSE[H] - 10)
        hero(F, d, 960, 500, t, 0.85); hat(d, 960, 500 - TOP[F] * 0.85 + 6, 0.85, hc); return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(H, d, 520, 500, t, eye="closed", m="wide"); wind(d, 600, 500 - NOSE[H], min(1, u * 2.5))
        hero(F, d, 960, 500, t, 0.85, eye="big", m="o")
        k = min(1, u * 1.6); hx = 960 + k * 200; hy = 500 - TOP[F] * 0.85 + 6 - math.sin(k * math.pi) * 200 - k * 80
        hat(d, hx, hy, 0.85, hc)
        for j in range(6): leaf(d, 700 + (t * 300 + j * 90) % 600, 200 + j * 40 + 20 * math.sin(t * 5 + j), 0.8)
        return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(H, d, 560, 500, t, eye="big" if u < 0.5 else "closed", m="o" if u < 0.5 else "smile")
        k = min(1, u * 1.8); hat(d, 560, 60 + k * (500 - TOP[H] + 6 - 60), 1.0, hc)
        hero(F, d, 980, 500, t, 0.85, eye="closed", m="wide"); return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img)
        hero(H, d, 560, 500, t, eye="closed"); hero(F, d, 860, 500, t, 0.85, eye="closed"); hat(d, 860, 500 - TOP[F] * 0.85 + 6, 0.85, hc)
        for k in range(3): heart(d, 680 + k * 60, 250 - (t * 30 + k * 30) % 90, 12)
        return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Hn']} cúi xuống ngửi {o}."), (0.55, f"{h}: Ơ, mũi tớ ngứa quá. Hắt... hắt...")]),
            (9, s2, [(0, f"Hắt xì! Một cơn gió thổi bay chiếc mũ của {f}."), (0.6, f"{f}: Mũ của tớ!")]),
            (9, s3, [(0, f"{h} chạy theo chiếc mũ. Mũ rơi đúng lên đầu {h}."), (0.55, f"{f}: Ha ha, cậu đội mũ của tớ trông buồn cười quá!")]),
            (9, s4, [(0, f"{h} trả mũ cho bạn. Lần sau hắt xì, {h} lấy tay che miệng."), (0.55, f"{h}: Hắt xì thì nhớ che miệng nhé!")])]

def g_hide(c):
    H, F, p, pk = c["H"], c["F"], c["p"], c["pk"]; bg = BG[c["bg"]]
    def cover(d):
        if pk == "tree": tree(d, 640, 505, 200)
        elif pk == "bush": bush(d, 650, 505, 0.9)
        elif pk == "crate": crate(d, 640, 505, 120, 140)
        else: A.rock(d, 640, 505)
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(F, d, 240, 500, t, 0.85, eye="closed")
        for j in range(min(3, int(u * 4) + 1)): ctext(d, 240 + (j - 1) * 60, 140, str(j + 1), font(FB, 44), (230, 90, 40, 255))
        x = 420 + min(1, u * 1.5) * 280; hero(H, d, x, 500, t, eye="big", m="o")
        if u > 0.66: cover(d)
        return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); hero(F, d, 240, 500, t, 0.85, eye="closed"); hero(H, d, 700, 500, t, eye="closed"); cover(d)
        ctext(d, 820, 170, "Suỵt!", font(FB, 40), (90, 90, 140, 255)); return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; fx = 240 + min(1, u * 2) * 180
        hero(H, d, 700, 500, t, eye="big" if u > 0.4 else "closed", m="o" if u > 0.4 else "smile"); cover(d)
        hero(F, d, fx, 500, t, 0.85, eye="open", m="wide" if u > 0.4 else "smile")
        if u > 0.4: ctext(d, 760, 160, "!", font(FB, 80), (230, 60, 40, 255))
        return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); w = math.sin(t * 6) * 6
        img = hero_rot(img, H, 640, 470, t, w, eye="big", m="o"); d = ImageDraw.Draw(img); bucket(d, 640, 505)
        for k in range(3): d.line((560 - k * 20, 330 + k * 30, 520 - k * 20, 320 + k * 30), fill=INK, width=4)
        hero(F, d, 990, 500, t, 0.85, eye="closed", m="wide"); return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Fn']} nhắm mắt đếm: một, hai, ba."), (0.5, f"{c['Hn']} chạy đi trốn {p}.")]),
            (9, s2, [(0, f"{h} nghĩ: Chỗ này thì không ai thấy được đâu!"), (0.5, f"Nhưng mà, một nửa người {h} vẫn thò ra ngoài.")]),
            (9, s3, [(0, f"{f}: Tìm thấy {h} rồi!"), (0.5, f"{h}: Ơ, sao cậu tìm nhanh thế?")]),
            (9, s4, [(0, f"Lần này, {h} chui vào một cái xô nhỏ xíu để trốn."), (0.5, f"{h}: Ối, kẹt rồi! Cứu tớ với!")])]

def g_stack(c):
    H, F, o, kind = c["H"], c["F"], c["o"], c["kind"]; bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); tree(d, 930, 505, 150); tree_target(d, kind, 990, 250, t)
        hero(H, d, 820, 500 - abs(math.sin(t * 4)) * 60, t, eye="big", m="o"); return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; tree(d, 930, 505, 150); tree_target(d, kind, 990, 250, t)
        lay = layer(); dl = ImageDraw.Draw(lay); n = min(3, int(u * 5) + 1)
        for k in range(n): crate(dl, 760, 505 - k * 90)
        if u > 0.6: hero(H, dl, 760, 505 - 270, t, 0.8, eye="big", m="o"); img = rot(img, lay, math.sin(t * 7) * 7 * (u - 0.6) / 0.4, 760, 505)
        else: img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img); hero(H, d, 600, 500, t)
        return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); tree(d, 930, 505, 150); tree_target(d, kind, 990, 250, t)
        for k, (cx, a) in enumerate(((560, 20), (880, -30), (420, 60))):
            lay = layer(); crate(ImageDraw.Draw(lay), cx, 505); img = rot(img, lay, a, cx, 460)
        img = hero_rot(img, H, 700, 520, t, 90, eye="dizzy", m="o"); d = ImageDraw.Draw(img)
        lay = layer(); crate(ImageDraw.Draw(lay), 620, 470, 80, 60); img = rot(img, lay, 80, 620, 440); d = ImageDraw.Draw(img)
        for k in range(4): star(d, 640 + 80 * math.cos(t * 4 + k * 1.6), 380 + 20 * math.sin(t * 4 + k * 1.6))
        return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; tree(d, 930, 505, 150)
        hero(F, d, 900, 500, t, 0.85, eye="closed"); hy = 500 - TOP[F] * 0.85 + 30
        hero(H, d, 900, hy, t, 0.8, eye="closed" if u > 0.5 else "open")
        if u < 0.5: tree_target(d, kind, 990, 250, t)
        else: tree_target(d, kind, 960, hy - TOP[H] * 0.8 + 40, t); [heart(d, 700 + k * 50, 300 - (t * 30 + k * 30) % 90, 12) for k in range(3)]
        return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"Trên cây có {o}. {c['Hn']} nhảy mãi mà không với tới."), (0.6, f"{h}: Cao quá đi mất!")]),
            (9, s2, [(0, f"{h} chồng ba cái thùng lên nhau, rồi trèo lên trên."), (0.6, "Cái tháp thùng lắc lư, lắc lư...")]),
            (9, s3, [(0, f"Rầm! Cả tháp đổ, {h} ngã lăn ra đất."), (0.5, f"{h}: Ui da, tớ có thêm một cái mũ thùng rồi.")]),
            (9, s4, [(0, f"{f}: Để tớ cõng cậu lên nhé!"), (0.5, f"{h} đứng lên vai {f}, và lấy được {o}. Hai bạn cùng cười.")])]

CCOL = {"bánh dâu": (250, 160, 190), "bánh sô cô la": (130, 80, 50), "bánh chuối": (250, 210, 70), "bánh dưa hấu": (240, 90, 90)}
def g_cake(c):
    H, F, o = c["H"], c["F"], c["o"]; col = CCOL[o]; bg = BG[c["bg"]]
    def s1(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); x = 200 + t / dur * 380; y = 500 - abs(math.sin(t * 8)) * 12
        hero(H, d, x, y, t, eye="open"); cake(d, x, y - TOP[H] - 4, 1.0, col)
        hero(F, d, 1060, 500, t, 0.85); party_hat(d, 1060, 500 - TOP[F] * 0.85 + 8)
        for k in range(3): balloon(d, 1160 + k * 30, 200 + k * 30, 26, list(BCOL.values())[k], 1150, 420)
        return img
    def s2(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur; stone(d, 640, 505)
        if u < 0.35: x = 450 + u / 0.35 * 180; hero(H, d, x, 500, t); cake(d, x, 500 - TOP[H] - 4, 1.0, col)
        else:
            k = min(1, (u - 0.35) / 0.15); img = hero_rot(img, H, 680, 500, t, -k * 70, eye="big", m="o", cy=500); d = ImageDraw.Draw(img)
            kk = min(1, (u - 0.35) / 0.5); cake(d, 680 + kk * 60, 260 - math.sin(kk * math.pi / 2) * 190, 1.0, col)
        hero(F, d, 1060, 500, t, 0.85, eye="big", m="o"); party_hat(d, 1060, 500 - TOP[F] * 0.85 + 8); return img
    def s3(t, dur):
        img = bg(t); d = ImageDraw.Draw(img); u = t / dur
        hero(H, d, 640, 500, t, eye="big", m="o")
        if u > 0.2: cream_face(d, 640, 500 - FACE[H] + 10)
        else: cake(d, 640, 60 + u / 0.2 * (500 - FACE[H] - 60), 1.0, col)
        hero(F, d, 1000, 500, t, 0.85, eye="closed", m="wide"); party_hat(d, 1000, 500 - TOP[F] * 0.85 + 8); return img
    def s4(t, dur):
        img = bg(t); d = ImageDraw.Draw(img)
        hero(H, d, 480, 500, t, eye="closed"); hero(F, d, 860, 500, t, 0.85, eye="closed"); party_hat(d, 860, 500 - TOP[F] * 0.85 + 8)
        d.ellipse((580, 470, 760, 500), fill=(250, 250, 250, 255), outline=(200, 200, 200, 255)); cake(d, 670, 485, 0.9, col)
        for k in range(3): heart(d, 600 + k * 60, 250 - (t * 30 + k * 30) % 90, 12)
        for k in range(3): d.ellipse((470 + k * 25 - 7, 500 - FACE[H] - 20 + k * 12, 470 + k * 25 + 7, 500 - FACE[H] - 6 + k * 12), fill=(255, 250, 245, 255))
        return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"Hôm nay là sinh nhật {f}. {c['Hn']} mang đến một chiếc {o}."), (0.6, f"{h}: Phải chạy thật nhanh mới kịp!")]),
            (9, s2, [(0, f"{h} vấp phải hòn đá nhỏ. Chiếc bánh bay vèo lên trời!"), (0.6, f"{h}: Ối, bánh ơi!")]),
            (9, s3, [(0, f"Bộp! Bánh rơi trúng ngay mặt {h}."), (0.45, f"{f}: Ha ha, cậu thành bánh kem biết đi rồi!")]),
            (9, s4, [(0, f"{h}: Xin lỗi nhé, bánh hơi bị méo rồi."), (0.5, f"{f}: Không sao, vẫn ngon lắm! Cảm ơn {h} nhiều nhé.")])]

def g_mirror(c):
    H, F, o = c["H"], c["F"], c["o"]
    Y0 = 360
    def scene(t, x, s, e, m, fx=None, ang=0):
        img = bank(t); lay = layer(); dl = ImageDraw.Draw(lay)
        hero(H, dl, x, Y0, t, s, e, m)
        if ang: lay = lay.rotate(ang, center=(x, Y0 - 80), resample=Image.BICUBIC)
        if fx: hero(F, dl, fx, Y0, t, 0.65, "closed", "smile")
        img = Image.alpha_composite(img, lay); img = reflect(img, lay, Y0); d = ImageDraw.Draw(img); ripples(d, t); return img, d
    def s1(t, dur): img, d = scene(t, 560, 0.75, "open", "smile"); return img
    def s2(t, dur):
        u = t / dur; img, d = scene(t, 560, 0.75, "big", "wide" if (t * 2) % 1 < 0.5 else "o")
        if u > 0.5: ctext(d, 700, 120, "?!", font(FB, 60), (230, 70, 40, 255))
        return img
    def s3(t, dur):
        u = t / dur
        if u < 0.4: k = u / 0.4; img, d = scene(t, 560 + k * 80, 0.75, "big", "o");
        else:
            img = bank(t); d = ImageDraw.Draw(img); ripples(d, t)
            lay = layer(); hero(H, ImageDraw.Draw(lay), 640, 470, t, 0.75, "big", "o")
            m = Image.new("L", (1280, 720), 0); ImageDraw.Draw(m).rectangle((0, 0, 1280, 430), fill=255); cl = layer(); cl.paste(lay, (0, 0), m); img = Image.alpha_composite(img, cl); d = ImageDraw.Draw(img)
            for r in (60, 100, 140): d.ellipse((640 - r - (t * 20) % 30, 420, 640 + r + (t * 20) % 30, 444), outline=(220, 240, 255, 255), width=3)
            for j in range(8): a = j * 0.8; k = min(1, (u - 0.4) * 3); d.ellipse((640 + 120 * k * math.cos(a) - 7, 400 - 120 * k * abs(math.sin(a)) - 7, 640 + 120 * k * math.cos(a) + 7, 400 - 120 * k * abs(math.sin(a)) + 7), fill=(150, 210, 250, 255))
        return img
    def s4(t, dur):
        img, d = scene(t, 500, 0.75, "closed", "smile", fx=820)
        for k in range(5): yy = Y0 - 150 + (t * 120 + k * 30) % 120; d.ellipse((440 + k * 28 - 4, yy - 6, 440 + k * 28 + 4, yy + 6), fill=(120, 190, 250, 230))
        return img
    h, f = c["h"], c["f"]
    return [(8, s1, [(0, f"{c['Hn']} cúi xuống {o}, và thấy một bạn trông y hệt mình."), (0.6, f"{h}: Chào cậu! Cậu là ai thế?")]),
            (9, s2, [(0, f"{h} lè lưỡi. Bạn dưới nước cũng lè lưỡi."), (0.5, f"{h}: Hừ, cậu bắt chước tớ à?")]),
            (9, s3, [(0, f"{h} nhảy ùm xuống để bắt bạn kia. Tõm!"), (0.55, f"{h}: Ơ, bạn ấy biến đâu mất rồi?")]),
            (9, s4, [(0, f"{f}: Đó là hình của cậu dưới nước đấy!"), (0.5, f"{h} mỉm cười, và bạn dưới nước cũng cười theo.")])]

GAGS = [
 dict(fn=g_jump, title="{Hn} bắt {o}", lesson="Bình tĩnh một chút, mọi việc sẽ dễ hơn.", c=((240, 150, 60), (255, 205, 120)), bg=["garden", "yard", "jungle"],
      var=[dict(o="bướm", kind="butterfly", p="chậu hoa", pk="pot"), dict(o="bóng bay đỏ", kind="balloon", p="bụi cây", pk="bush"), dict(o="chiếc lá vàng", kind="leaf", p="vũng bùn", pk="mud"), dict(o="bong bóng xà phòng", kind="bubble", p="đống lá khô", pk="pile")]),
 dict(fn=g_shadow, title="{Hn} và cái bóng", lesson="Điều gì chưa hiểu, hãy hỏi bạn bè.", c=((120, 110, 200), (190, 180, 250)), bg=["yard", "garden"], var=[{}]),
 dict(fn=g_slip, title="{Hn} giẫm phải {o}", lesson="Chơi xong thì dọn dẹp ngay nhé.", c=((110, 170, 80), (190, 230, 130)), bg=["jungle", "garden", "yard"],
      var=[dict(o="vỏ chuối", kind="peel"), dict(o="bánh xà phòng", kind="soap"), dict(o="mấy viên bi", kind="marble"), dict(o="vỏ dưa hấu", kind="melon")]),
 dict(fn=g_balloon, title="{Hn} bay cùng bóng {o}", lesson="Vừa đủ là vui nhất, và bạn bè luôn giúp nhau.", c=((230, 90, 120), (255, 170, 190)), bg=["garden", "yard", "river"],
      var=[dict(o="đỏ"), dict(o="xanh"), dict(o="vàng"), dict(o="tím")]),
 dict(fn=g_hose, title="{Hn} tưới {o}", lesson="Lỡ làm phiền bạn, hãy nói lời xin lỗi.", c=((70, 150, 220), (150, 205, 250)), bg=["garden", "yard"],
      var=[dict(o="hoa hồng", kind="rose"), dict(o="hoa hướng dương", kind="sun"), dict(o="cây cà chua", kind="tomato"), dict(o="vườn rau", kind="veg")]),
 dict(fn=g_sneeze, title="{Hn} hắt xì", lesson="Hắt xì thì che miệng, để giữ sạch cho bạn bè.", c=((200, 120, 60), (250, 190, 120)), bg=["garden", "jungle", "yard"],
      var=[dict(o="một bông hoa", kind="flower", hatcol=(240, 90, 80)), dict(o="lọ hạt tiêu", kind="pepper", hatcol=(60, 130, 230)), dict(o="bông bồ công anh", kind="dandelion", hatcol=(90, 180, 90)), dict(o="một đám bụi", kind="dust", hatcol=(170, 90, 200))]),
 dict(fn=g_hide, title="{Hn} chơi trốn tìm", lesson="Chơi vui là chính, thắng thua không quan trọng.", c=((90, 160, 90), (170, 220, 140)), bg=["jungle", "garden", "yard"],
      var=[dict(p="sau gốc cây", pk="tree"), dict(p="sau bụi cây", pk="bush"), dict(p="sau thùng gỗ", pk="crate"), dict(p="sau tảng đá", pk="rock")]),
 dict(fn=g_stack, title="{Hn} lấy {o}", lesson="Việc khó thì nhờ bạn giúp, cùng nhau sẽ làm được.", c=((180, 120, 60), (240, 190, 120)), bg=["garden", "yard", "jungle"],
      var=[dict(o="quả táo", kind="apple"), dict(o="quả xoài", kind="mango"), dict(o="con diều bị mắc", kind="kite"), dict(o="quả bóng bị mắc", kind="ball")]),
 dict(fn=g_cake, title="Chiếc {o} của {Hn}", lesson="Mang đồ thì đi chậm thôi, và cười lên khi có chuyện vui.", c=((230, 110, 160), (255, 190, 215)), bg=["garden", "yard", "river"],
      var=[dict(o="bánh dâu"), dict(o="bánh sô cô la"), dict(o="bánh chuối"), dict(o="bánh dưa hấu")]),
 dict(fn=g_mirror, title="{Hn} soi {o}", lesson="Mỉm cười với mọi người, mọi người sẽ cười với mình.", c=((60, 150, 200), (140, 210, 240)), bg=["bank"],
      var=[dict(o="mặt hồ"), dict(o="vũng nước"), dict(o="dòng suối"), dict(o="mặt ao")]),
]

def slugify(s):
    s = s.replace("đ", "d").replace("Đ", "D"); s = unicodedata.normalize("NFD", s); s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def catalog():
    out = []
    for b in range(10):
        for i, H in enumerate(KEYS):
            g = (i + b) % 10; G = GAGS[g]; F = KEYS[(i + g + 3) % 10]
            if F == H: F = KEYS[(i + g + 4) % 10]
            v = dict(G["var"][b % len(G["var"])]); bg = G["bg"][b % len(G["bg"])]
            if H == "penguin" and g in (2, 6): bg = "ice"
            c = dict(v, H=H, F=F, bg=bg, Hn=HEROES[H][0], h=HEROES[H][1], Fn=HEROES[F][0], f=HEROES[F][1])
            title = G["title"].format(**c)
            n = len(out) + 1
            out.append(dict(n=n, batch=b + 1, gag=g, ctx=c, title=title, lesson=G["lesson"], slug=f"hai-{n:03d}-{slugify(title)}"))
    return out

def build(item):
    G = GAGS[item["gag"]]; c = item["ctx"]; c1, c2 = G["c"]
    scenes = [(4, title_card(item["title"], "100 phim hài · Các bạn động vật", f"Phim số {item['n']}", c1, c2), [])] + G["fn"](c) + [(5, title_card("Hết", item["lesson"], "Cười một cái nào", c1, c2), [])]
    return scenes

def bgm(seed):
    def f(total):
        path = f"/tmp/h100_{seed}.wav"; music(path, total, seed, beat=0.28); return voice.read_wav(path) * 0.9
    return f

if __name__ == "__main__":
    cat_ = catalog()
    if sys.argv[1] == "list":
        for it in cat_: print(it["n"], it["batch"], it["slug"], "|", it["title"])
        sys.exit()
    if sys.argv[1] == "preview":
        for n in sys.argv[2:]:
            it = cat_[int(n) - 1]; tiles = []
            for dur, fn, subs in build(it)[1:-1]:
                for fr in (0.25, 0.6, 0.92):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 1080))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/h100_{n}.png")
        print("ok"); sys.exit()
    outdir = sys.argv[1]
    for n in sys.argv[2:]:
        it = cat_[int(n) - 1]; scenes = build(it)
        voice.render_voiced(it["slug"], scenes, outdir, subtitle, bgm(it["n"] * 7 + 1), {0: f"{it['title']}. Phim hài số {it['n']}.", len(scenes) - 1: "Hết rồi. " + it["lesson"]})
