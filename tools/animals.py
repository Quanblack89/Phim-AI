import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import kids, voice

kids.SPEAKERS.update({"Mướp": (230, 130, 30, 255), "Lu": (150, 95, 50, 255), "Sẻ": (120, 90, 60, 255), "Tít": (130, 80, 40, 255),
                      "Rùa": (60, 140, 70, 255), "Bông": (110, 115, 135, 255), "Pin": (40, 60, 110, 255), "Ộp": (50, 150, 60, 255)})
voice.VOICES.update({"Mướp": (1.2, 1.0), "Lu": (0.92, 1.0), "Sẻ": (1.32, 0.95), "Tít": (1.16, 0.95), "Rùa": (0.74, 1.15),
                     "Bông": (0.7, 1.08), "Pin": (1.26, 1.0), "Ộp": (0.84, 1.0)})

def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def rot(img, lay, angle, cx, cy): return Image.alpha_composite(img, lay.rotate(angle, center=(cx, cy), resample=Image.BICUBIC))
def dk(c, k=0.7): return tuple(int(v * k) for v in c[:3]) + (255,)
def lt(c, k=0.45): return tuple(int(v + (255 - v) * k) for v in c[:3]) + (255,)
def cc(c): return tuple(c[:3]) + (255,)

def star(d, sx, sy, r=12, col=(255, 215, 60, 255)):
    q = r / 3
    d.polygon([(sx, sy - r), (sx + q, sy - q), (sx + r, sy), (sx + q, sy + q), (sx, sy + r), (sx - q, sy + q), (sx - r, sy), (sx - q, sy - q)], fill=col)

def heart(d, x, y, r=14, col=(240, 80, 110, 255)):
    d.ellipse((x - r, y - r, x, y), fill=col); d.ellipse((x, y - r, x + r, y), fill=col); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=col)

def eyes(d, cx, cy, s, sp=24, r=12, state="open", look=(0, 0), t=0):
    for side in (-1, 1):
        ex = cx + side * sp * s; R = r * s
        if state == "closed": d.arc((ex - R, cy - R, ex + R, cy + R), 200, 340, fill=INK, width=max(2, int(4 * s)))
        elif state == "dizzy":
            pts = [(ex + (1 + k * 0.8) * s * math.cos(k * 0.7 + t * 10), cy + (1 + k * 0.8) * s * math.sin(k * 0.7 + t * 10)) for k in range(14)]
            d.line(pts, fill=INK, width=max(2, int(3 * s)))
        else:
            d.ellipse((ex - R, cy - R * 1.1, ex + R, cy + R * 1.1), fill=(255, 255, 255, 255), outline=INK, width=2)
            px = -side * R * 0.45 if state == "cross" else look[0] * R * 0.4
            py = look[1] * R * 0.4
            pr = R * (0.62 if state == "big" else 0.5)
            d.ellipse((ex + px - pr, cy + py - pr, ex + px + pr, cy + py + pr), fill=INK)
            d.ellipse((ex + px - pr * 0.2 - pr * 0.3, cy + py - pr * 0.6, ex + px + pr * 0.2 - pr * 0.3, cy + py - pr * 0.2), fill=(255, 255, 255, 255))

def mouth(d, cx, cy, s, kind="smile"):
    if kind == "smile": d.arc((cx - 16 * s, cy - 12 * s, cx + 16 * s, cy + 10 * s), 20, 160, fill=INK, width=max(2, int(4 * s)))
    elif kind == "o": d.ellipse((cx - 9 * s, cy - 6 * s, cx + 9 * s, cy + 12 * s), fill=(120, 40, 50, 255))
    elif kind == "wide":
        d.chord((cx - 22 * s, cy - 10 * s, cx + 22 * s, cy + 22 * s), 0, 180, fill=(120, 40, 50, 255)); d.chord((cx - 12 * s, cy + 4 * s, cx + 12 * s, cy + 20 * s), 0, 180, fill=(240, 110, 120, 255))
    elif kind == "flat": d.line((cx - 12 * s, cy, cx + 12 * s, cy), fill=INK, width=max(2, int(4 * s)))

# ---------------- characters ----------------
def cat(d, x, y, t, s=1.0, eye="open", m="smile", col=(245, 165, 70)):
    sway = math.sin(t * 3) * 0.4
    pts = [(x + 45 * s + 60 * s * math.sin(u * 2.2) * 0.5 + u * 50 * s, y - 25 * s - u * 120 * s + sway * u * u * 40 * s) for u in [k / 12 for k in range(13)]]
    d.line(pts, fill=cc(col), width=int(18 * s), joint="curve")
    d.ellipse((x - 55 * s, y - 115 * s, x + 55 * s, y), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 30 * s, y - 90 * s, x + 30 * s, y - 5 * s), fill=lt(col, 0.6))
    for sx in (-28, 28): d.ellipse((x + sx * s - 20 * s, y - 18 * s, x + sx * s + 20 * s, y + 4 * s), fill=lt(col, 0.5), outline=dk(col), width=2)
    hy = y - 160 * s
    for side in (-1, 1):
        d.polygon([(x + side * 52 * s, hy - 20 * s), (x + side * 44 * s, hy - 88 * s), (x + side * 8 * s, hy - 52 * s)], fill=cc(col), outline=dk(col))
        d.polygon([(x + side * 42 * s, hy - 32 * s), (x + side * 40 * s, hy - 70 * s), (x + side * 20 * s, hy - 50 * s)], fill=(250, 180, 190, 255))
    d.ellipse((x - 60 * s, hy - 55 * s, x + 60 * s, hy + 55 * s), fill=cc(col), outline=dk(col), width=3)
    for k in (-14, 0, 14): d.line((x + k * s, hy - 52 * s, x + k * s, hy - 32 * s), fill=dk(col), width=int(5 * s))
    eyes(d, x, hy - 2 * s, s, 24, 13, eye, t=t)
    d.polygon([(x - 7 * s, hy + 14 * s), (x + 7 * s, hy + 14 * s), (x, hy + 22 * s)], fill=(240, 120, 140, 255))
    mouth(d, x, hy + 26 * s, s * 0.8, m)
    for side in (-1, 1):
        for k in (-1, 0, 1): d.line((x + side * 22 * s, hy + 20 * s, x + side * 70 * s, hy + 14 * s + k * 10 * s), fill=dk(col, 0.5), width=2)
    return hy

def dog(d, x, y, t, s=1.0, eye="open", m="smile", wag=None, col=(195, 135, 80), tongue=True):
    a = math.sin(t * 14) * 0.6 if wag is None else wag
    tx, ty = x + 48 * s, y - 50 * s
    d.line((tx, ty, tx + 60 * s * math.cos(-1.2 + a), ty + 60 * s * math.sin(-1.2 + a)), fill=cc(col), width=int(16 * s))
    d.ellipse((x - 55 * s, y - 115 * s, x + 55 * s, y), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 30 * s, y - 85 * s, x + 30 * s, y - 5 * s), fill=lt(col, 0.6))
    for sx in (-28, 28): d.ellipse((x + sx * s - 20 * s, y - 18 * s, x + sx * s + 20 * s, y + 4 * s), fill=lt(col, 0.4), outline=dk(col), width=2)
    hy = y - 160 * s
    d.ellipse((x - 58 * s, hy - 55 * s, x + 58 * s, hy + 55 * s), fill=cc(col), outline=dk(col), width=3)
    for side in (-1, 1):
        ex = x + side * 58 * s; d.ellipse((ex - 22 * s, hy - 45 * s, ex + 22 * s, hy + 35 * s), fill=dk(col, 0.6))
    d.ellipse((x - 34 * s, hy + 4 * s, x + 34 * s, hy + 50 * s), fill=lt(col, 0.6))
    eyes(d, x, hy - 12 * s, s, 22, 12, eye, t=t)
    d.ellipse((x - 12 * s, hy + 8 * s, x + 12 * s, hy + 24 * s), fill=INK)
    mouth(d, x, hy + 32 * s, s * 0.8, m)
    if tongue and m == "smile": d.rounded_rectangle((x - 8 * s, hy + 36 * s, x + 8 * s, hy + 56 * s), int(7 * s), fill=(240, 110, 130, 255))
    return hy

def bird(d, x, y, t, s=1.0, col=(175, 125, 80), eye="open"):
    f = math.sin(t * 16)
    d.ellipse((x - 26 * s, y - 40 * s, x + 26 * s, y), fill=cc(col), outline=dk(col), width=2)
    d.ellipse((x - 15 * s, y - 28 * s, x + 15 * s, y - 2 * s), fill=(245, 230, 205, 255))
    d.polygon([(x - 20 * s, y - 30 * s), (x - 50 * s, y - 30 * s - 18 * s * f), (x - 18 * s, y - 14 * s)], fill=dk(col))
    d.ellipse((x - 2 * s, y - 64 * s, x + 30 * s, y - 32 * s), fill=cc(col), outline=dk(col), width=2)
    d.ellipse((x + 12 * s, y - 54 * s, x + 20 * s, y - 46 * s), fill=INK) if eye == "open" else d.arc((x + 10 * s, y - 56 * s, x + 22 * s, y - 44 * s), 200, 340, fill=INK, width=2)
    d.polygon([(x + 28 * s, y - 50 * s), (x + 42 * s, y - 45 * s), (x + 28 * s, y - 40 * s)], fill=(250, 170, 40, 255))
    d.line((x - 6 * s, y, x - 6 * s, y + 10 * s), fill=(220, 150, 50, 255), width=3); d.line((x + 6 * s, y, x + 6 * s, y + 10 * s), fill=(220, 150, 50, 255), width=3)

def butterfly(d, x, y, t, s=1.0, col=(240, 110, 200)):
    w = 0.3 + 0.7 * abs(math.sin(t * 12))
    for side in (-1, 1):
        d.ellipse((x + min(0, side * 34 * s * w), y - 30 * s, x + max(0, side * 34 * s * w), y + 2 * s), fill=cc(col), outline=dk(col), width=2)
        d.ellipse((x + min(0, side * 24 * s * w), y - 2 * s, x + max(0, side * 24 * s * w), y + 22 * s), fill=lt(col, 0.3), outline=dk(col), width=2)
    d.rounded_rectangle((x - 4 * s, y - 24 * s, x + 4 * s, y + 20 * s), int(4 * s), fill=INK)
    d.line((x, y - 24 * s, x - 10 * s, y - 40 * s), fill=INK, width=2); d.line((x, y - 24 * s, x + 10 * s, y - 40 * s), fill=INK, width=2)

def monkey(d, x, y, t, s=1.0, eye="open", m="smile", arm=0, col=(145, 95, 55)):
    d.arc((x + 20 * s, y - 120 * s, x + 120 * s, y - 20 * s), 270, 160, fill=cc(col), width=int(12 * s))
    d.ellipse((x - 50 * s, y - 110 * s, x + 50 * s, y), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 30 * s, y - 85 * s, x + 30 * s, y - 8 * s), fill=(235, 200, 160, 255))
    for side in (-1, 1):
        up = arm if side == 1 else 0
        d.line((x + side * 42 * s, y - 85 * s, x + side * 75 * s, y - 85 * s - up * 70 * s + (1 - up) * 40 * s), fill=cc(col), width=int(16 * s))
        d.ellipse((x + side * 28 * s - 18 * s, y - 16 * s, x + side * 28 * s + 18 * s, y + 4 * s), fill=dk(col))
    hy = y - 150 * s
    for side in (-1, 1):
        ex = x + side * 58 * s; d.ellipse((ex - 22 * s, hy - 22 * s, ex + 22 * s, hy + 22 * s), fill=cc(col), outline=dk(col)); d.ellipse((ex - 12 * s, hy - 12 * s, ex + 12 * s, hy + 12 * s), fill=(235, 200, 160, 255))
    d.ellipse((x - 52 * s, hy - 52 * s, x + 52 * s, hy + 50 * s), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 40 * s, hy - 28 * s, x + 40 * s, hy + 46 * s), fill=(235, 200, 160, 255))
    eyes(d, x, hy - 6 * s, s, 18, 11, eye, t=t)
    d.ellipse((x - 8 * s, hy + 12 * s, x - 2 * s, hy + 18 * s), fill=INK); d.ellipse((x + 2 * s, hy + 12 * s, x + 8 * s, hy + 18 * s), fill=INK)
    mouth(d, x, hy + 30 * s, s * 0.9, m)
    return (x + 75 * s, y - 85 * s - arm * 70 * s + (1 - arm) * 40 * s)

def banana(d, x, y, s=1.0, peel=False, ang=0):
    if peel:
        for k in (-1, 0, 1):
            a = ang + k * 0.8 + math.pi / 2
            d.line((x, y, x + 26 * s * math.cos(a), y + 26 * s * math.sin(a) * 0.5 + 6 * s), fill=(240, 205, 50, 255), width=int(9 * s))
        d.ellipse((x - 7 * s, y - 6 * s, x + 7 * s, y + 6 * s), fill=(150, 110, 40, 255))
    else:
        d.arc((x - 30 * s, y - 40 * s, x + 30 * s, y + 10 * s), 20, 160, fill=(245, 210, 40, 255), width=int(13 * s))

def turtle(d, x, y, t, s=1.0, eye="open", m="smile"):
    step = math.sin(t * 4) * 6 * s
    for k, dx in enumerate((-45, -10, 25, 55)):
        d.ellipse((x + dx * s - 14 * s, y - 25 * s + (step if k % 2 else -step) * 0.4, x + dx * s + 14 * s, y + 2 * s), fill=(120, 185, 90, 255), outline=(70, 120, 50, 255))
    hx, hy = x + 95 * s, y - 50 * s
    d.ellipse((hx - 30 * s, hy - 26 * s, hx + 30 * s, hy + 26 * s), fill=(120, 185, 90, 255), outline=(70, 120, 50, 255), width=2)
    if eye == "closed": d.arc((hx - 2 * s, hy - 16 * s, hx + 16 * s, hy + 2 * s), 200, 340, fill=INK, width=3)
    else: d.ellipse((hx + 2 * s, hy - 14 * s, hx + 14 * s, hy - 2 * s), fill=INK)
    d.arc((hx - 4 * s, hy - 2 * s, hx + 24 * s, hy + 14 * s), 20, 140, fill=INK, width=3)
    d.chord((x - 80 * s, y - 110 * s, x + 80 * s, y + 10 * s), 180, 360, fill=(150, 105, 55, 255), outline=(100, 65, 30, 255), width=3)
    for cx in (-40, 0, 40): d.regular_polygon((x + cx * s, y - 60 * s, 18 * s), 6, fill=(180, 135, 75, 255), outline=(100, 65, 30, 255))
    d.rectangle((x - 80 * s, y - 52 * s, x + 80 * s, y - 40 * s), fill=(180, 135, 75, 255))

def elephant(d, x, y, t, s=1.0, trunk=0.0, eye="open", m="smile", col=(160, 165, 185)):
    hy = y - 190 * s
    for side in (-1, 1):
        ex = x + side * 78 * s; flap = math.sin(t * 3) * 6 * s
        d.ellipse((ex - 55 * s - flap, hy - 60 * s, ex + 55 * s + flap, hy + 60 * s), fill=cc(col), outline=dk(col), width=3)
        d.ellipse((ex - 38 * s, hy - 42 * s, ex + 38 * s, hy + 42 * s), fill=(240, 180, 190, 255))
    d.ellipse((x - 90 * s, y - 150 * s, x + 90 * s, y - 10 * s), fill=cc(col), outline=dk(col), width=3)
    for dx in (-55, -20, 20, 55): d.rounded_rectangle((x + dx * s - 18 * s, y - 50 * s, x + dx * s + 18 * s, y), int(8 * s), fill=cc(col), outline=dk(col), width=2)
    d.ellipse((x - 70 * s, hy - 70 * s, x + 70 * s, hy + 65 * s), fill=cc(col), outline=dk(col), width=3)
    px, py = x, hy + 30 * s; th = math.pi / 2; pts = [(px, py)]
    for i in range(12):
        u = i / 11; th = math.pi / 2 - trunk * 2.6 * u
        px += 14 * s * math.cos(th); py += 14 * s * math.sin(th); pts.append((px, py))
    for i in range(len(pts) - 1): d.line((pts[i], pts[i + 1]), fill=cc(col), width=int((34 - 18 * i / len(pts)) * s))
    d.ellipse((px - 10 * s, py - 10 * s, px + 10 * s, py + 10 * s), fill=dk(col, 0.85))
    eyes(d, x, hy - 14 * s, s, 30, 12, eye, t=t)
    for side in (-1, 1): d.ellipse((x + side * 48 * s - 10 * s, hy + 14 * s, x + side * 48 * s + 10 * s, hy + 26 * s), fill=(240, 160, 170, 160))
    return pts[-1]

def penguin(d, x, y, t, s=1.0, eye="open", m="smile", flap=0.0):
    for side in (-1, 1):
        a = flap * math.sin(t * 14) * 0.5
        fx = x + side * 48 * s
        d.polygon([(fx, y - 110 * s), (fx + side * 30 * s, y - 40 * s - a * 40 * s), (fx + side * 6 * s, y - 50 * s)], fill=(40, 45, 60, 255))
    d.ellipse((x - 52 * s, y - 165 * s, x + 52 * s, y - 5 * s), fill=(40, 45, 60, 255))
    d.ellipse((x - 38 * s, y - 120 * s, x + 38 * s, y - 10 * s), fill=(250, 250, 250, 255))
    d.ellipse((x - 36 * s, y - 150 * s, x + 36 * s, y - 100 * s), fill=(250, 250, 250, 255))
    eyes(d, x, y - 128 * s, s, 16, 9, eye, t=t)
    d.polygon([(x - 12 * s, y - 112 * s), (x + 12 * s, y - 112 * s), (x, y - 96 * s)], fill=(250, 150, 40, 255))
    if m == "o": d.ellipse((x - 5 * s, y - 104 * s, x + 5 * s, y - 94 * s), fill=(120, 40, 50, 255))
    for side in (-1, 1): d.ellipse((x + side * 20 * s - 18 * s, y - 10 * s, x + side * 20 * s + 18 * s, y + 6 * s), fill=(250, 150, 40, 255))
    for side in (-1, 1): d.ellipse((x + side * 28 * s - 8 * s, y - 112 * s, x + side * 28 * s + 8 * s, y - 104 * s), fill=(250, 170, 180, 200))

def frog(d, x, y, t, s=1.0, sac=0.0, eye="open", m="smile", col=(90, 185, 80)):
    for side in (-1, 1):
        d.ellipse((x + side * 60 * s - 34 * s, y - 34 * s, x + side * 60 * s + 34 * s, y + 4 * s), fill=dk(col, 0.85), outline=dk(col), width=2)
    d.ellipse((x - 70 * s, y - 95 * s, x + 70 * s, y), fill=cc(col), outline=dk(col), width=3)
    d.ellipse((x - 40 * s, y - 70 * s, x + 40 * s, y - 4 * s), fill=(220, 235, 150, 255))
    hy = y - 110 * s
    if sac > 0:
        R = (30 + sac * 150) * s; cy = hy + 32 * s + R * 0.7
        d.ellipse((x - R, cy - R * 0.85, x + R, cy + R * 0.85), fill=(250, 235, 170, 255), outline=(200, 180, 110, 255), width=3)
        d.ellipse((x - R * 0.5, cy - R * 0.6, x - R * 0.15, cy - R * 0.25), fill=(255, 250, 225, 255))
    d.ellipse((x - 78 * s, hy - 45 * s, x + 78 * s, hy + 45 * s), fill=cc(col), outline=dk(col), width=3)
    for side in (-1, 1):
        ex = x + side * 40 * s; d.ellipse((ex - 28 * s, hy - 68 * s, ex + 28 * s, hy - 12 * s), fill=cc(col), outline=dk(col), width=3)
    eyes(d, x, hy - 40 * s, s, 40, 15, eye, t=t)
    if m == "smile": d.arc((x - 50 * s, hy - 10 * s, x + 50 * s, hy + 26 * s), 15, 165, fill=dk(col, 0.4), width=int(5 * s))
    else: mouth(d, x, hy + 14 * s, s * 1.3, m)
    for side in (-1, 1): d.ellipse((x + side * 55 * s - 10 * s, hy + 2 * s, x + side * 55 * s + 10 * s, hy + 14 * s), fill=(240, 150, 160, 200))

def note(d, x, y, s=1.0, col=(120, 60, 200, 255)):
    d.ellipse((x - 10 * s, y - 7 * s, x + 10 * s, y + 7 * s), fill=col); d.line((x + 9 * s, y, x + 9 * s, y - 34 * s), fill=col, width=int(4 * s)); d.line((x + 9 * s, y - 34 * s, x + 22 * s, y - 26 * s), fill=col, width=int(4 * s))

# ---------------- backgrounds ----------------
def sky(c1=(150, 210, 250), c2=(220, 240, 255)): return grad(c1, c2)
def sun(d, x=1120, y=110): d.ellipse((x - 50, y - 50, x + 50, y + 50), fill=(255, 220, 90, 255))
def cloud(d, x, y, s=1.0):
    for dx, dy, r in ((0, 0, 34), (36, -14, 40), (76, 0, 32)): d.ellipse((x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s), fill=(255, 255, 255, 235))

def garden(t):
    img = sky(); d = ImageDraw.Draw(img); sun(d); cloud(d, 200 + t * 8, 100); cloud(d, 700 + t * 5, 70, 0.8)
    d.rectangle((0, 500, W, H), fill=(120, 200, 100, 255))
    for k, x in enumerate(range(40, W, 140)):
        c = [(240, 90, 110), (250, 200, 60), (180, 110, 230), (250, 140, 60)][k % 4]
        d.line((x, 500, x, 455), fill=(60, 140, 60, 255), width=4)
        for a in range(5): d.ellipse((x + 12 * math.cos(a * 1.26) - 9, 448 + 12 * math.sin(a * 1.26) - 9, x + 12 * math.cos(a * 1.26) + 9, 448 + 12 * math.sin(a * 1.26) + 9), fill=c + (255,))
        d.ellipse((x - 6, 442, x + 6, 454), fill=(255, 230, 120, 255))
    return img

def yard(t):
    img = sky(); d = ImageDraw.Draw(img); sun(d, 150, 100); cloud(d, 600 + t * 6, 90)
    d.rectangle((0, 300, W, 312), fill=(200, 150, 100, 255)); d.rectangle((0, 370, W, 382), fill=(200, 150, 100, 255))
    for x in range(20, W, 70): d.polygon([(x, 440), (x, 290), (x + 25, 270), (x + 50, 290), (x + 50, 440)], fill=(235, 195, 140, 255), outline=(180, 135, 90, 255))
    d.rectangle((0, 440, W, H), fill=(130, 205, 110, 255))
    return img

def jungle(t):
    img = grad((120, 200, 150), (200, 240, 190)); d = ImageDraw.Draw(img)
    for x in (100, 420, 760, 1120):
        d.rectangle((x - 22, 120, x + 22, 500), fill=(130, 90, 50, 255))
        for a in range(7):
            ang = a * 0.9; d.ellipse((x + 110 * math.cos(ang) - 80, 110 + 50 * math.sin(ang) - 40, x + 110 * math.cos(ang) + 80, 110 + 50 * math.sin(ang) + 40), fill=(60, 150, 70, 255))
    for k in range(9): d.line((60 + k * 140, 0, 70 + k * 140 + 20 * math.sin(t + k), 160 + (k % 3) * 40), fill=(70, 140, 60, 255), width=5)
    d.rectangle((0, 500, W, H), fill=(170, 135, 85, 255))
    return img

def river(t):
    img = sky(); d = ImageDraw.Draw(img); sun(d); cloud(d, 300 + t * 6, 90)
    d.polygon([(0, 330), (300, 260), (650, 320), (1000, 250), (W, 310), (W, 400), (0, 400)], fill=(140, 200, 120, 255))
    d.rectangle((0, 400, W, 470), fill=(80, 160, 220, 255))
    for k in range(14): x = (k * 100 + t * 40) % (W + 100) - 50; d.arc((x, 420 + (k % 3) * 12, x + 60, 440 + (k % 3) * 12), 200, 340, fill=(200, 235, 255, 255), width=3)
    d.rectangle((0, 470, W, H), fill=(225, 205, 150, 255))
    return img

def ice(t):
    img = grad((190, 225, 250), (240, 250, 255)); d = ImageDraw.Draw(img)
    for x, h in ((150, 220), (420, 280), (760, 200), (1080, 260)): d.polygon([(x - 200, 470), (x, 470 - h), (x + 200, 470)], fill=(215, 235, 250, 255), outline=(170, 205, 235, 255))
    for k in range(30):
        sx = (k * 97 + t * 20) % W; sy = (k * 53 + t * 60) % 460; d.ellipse((sx - 3, sy - 3, sx + 3, sy + 3), fill=(255, 255, 255, 255))
    d.rectangle((0, 470, W, H), fill=(235, 245, 255, 255)); d.rectangle((0, 470, W, 478), fill=(180, 215, 245, 255))
    return img

def pond(t):
    img = sky((255, 210, 160), (255, 240, 210)); d = ImageDraw.Draw(img); sun(d, 1100, 120); cloud(d, 200 + t * 5, 110)
    d.rectangle((0, 360, W, H), fill=(90, 170, 200, 255))
    for x in (60, 1180):
        for k in range(6): d.line((x + k * 12, 360, x + k * 12 - 10 + 20 * math.sin(t + k), 220), fill=(80, 150, 70, 255), width=6)
    for k in range(10): x = (k * 140 + t * 25) % (W + 80) - 40; d.arc((x, 380 + (k % 4) * 30, x + 70, 400 + (k % 4) * 30), 200, 340, fill=(190, 230, 245, 255), width=3)
    return img

def lily(d, x, y, w=150):
    d.pieslice((x - w, y - w * 0.32, x + w, y + w * 0.32), 20, 340, fill=(80, 170, 80, 255), outline=(50, 120, 50, 255), width=3)

def lines_speed(d, x, y, n=5, length=120, col=(255, 255, 255, 200)):
    for k in range(n): d.line((x - length - k * 10, y - 50 + k * 25, x - 20, y - 50 + k * 25), fill=col, width=5)

# ================= Film 1: Mướp và cô bướm =================
def a1_s1(t, dur):
    img = garden(t); d = ImageDraw.Draw(img)
    cat(d, 520, 500, t, eye="big", m="smile")
    a = t * 1.6; butterfly(d, 700 + 120 * math.cos(a), 250 + 50 * math.sin(a * 2), t)
    return img
def pot(d, x, y): d.polygon([(x - 80, y - 110), (x + 80, y - 110), (x + 60, y), (x - 60, y)], fill=(200, 100, 60, 255), outline=(140, 60, 30, 255)); d.rectangle((x - 90, y - 130, x + 90, y - 105), fill=(215, 115, 70, 255), outline=(140, 60, 30, 255))
def a1_s2(t, dur):
    img = garden(t); d = ImageDraw.Draw(img); u = t / dur
    pot(d, 900, 505)
    if u < 0.35:
        cat(d, 380, 500, t, eye="big", m="smile"); butterfly(d, 700, 220, t)
    elif u < 0.6:
        k = (u - 0.35) / 0.25; x = 380 + k * 520; y = 500 - math.sin(k * math.pi) * 260 - k * 40
        lay = layer(); cat(ImageDraw.Draw(lay), x, y, t, eye="big", m="o"); img = rot(img, lay, -k * 40, x, y - 100); d = ImageDraw.Draw(img)
        butterfly(d, 700 + k * 300, 220 - k * 120, t); pot(d, 900, 505)
    else:
        lay = layer(); hy = cat(ImageDraw.Draw(lay), 900, 560, t, eye="dizzy", m="o"); img = rot(img, lay, 15, 900, 400); d = ImageDraw.Draw(img)
        pot(d, 900, 505)
        for k in range(5): d.ellipse((880 + 18 * math.cos(k * 1.26) - 10, 330 + 18 * math.sin(k * 1.26) - 10, 880 + 18 * math.cos(k * 1.26) + 10, 330 + 18 * math.sin(k * 1.26) + 10), fill=(240, 90, 110, 255))
        for k in range(4): star(d, 900 + 80 * math.cos(t * 4 + k * 1.6), 300 + 20 * math.sin(t * 4 + k * 1.6))
        butterfly(d, 1100, 90 + 10 * math.sin(t * 3), t)
    return img
def a1_s3(t, dur):
    img = garden(t); d = ImageDraw.Draw(img); u = t / dur
    hy = cat(d, 640, 500, t, eye="open" if u < 0.4 else "cross", m="o" if u > 0.4 else "flat")
    for k in range(5): d.ellipse((610 + 16 * math.cos(k * 1.26) - 9, 262 + 16 * math.sin(k * 1.26) - 9, 610 + 16 * math.cos(k * 1.26) + 9, 262 + 16 * math.sin(k * 1.26) + 9), fill=(240, 90, 110, 255))
    if u < 0.4: bx, by = 900 - u / 0.4 * 260, 200 + u / 0.4 * 120
    else: bx, by = 640, hy + 8
    butterfly(d, bx, by, t if u < 0.4 else t * 0.3, 0.8)
    return img
def a1_s4(t, dur):
    img = garden(t); d = ImageDraw.Draw(img)
    cat(d, 640, 500, t, eye="closed", m="smile")
    for k in range(3): a = t * 1.2 + k * 2.1; butterfly(d, 640 + 200 * math.cos(a), 260 + 60 * math.sin(a), t + k, 0.8, [(240, 110, 200), (90, 170, 240), (250, 190, 50)][k])
    for k in range(3): heart(d, 560 + k * 80, 180 - (t * 30 + k * 25) % 80, 12)
    return img

# ================= Film 2: Lu đuổi đuôi =================
def a2_s1(t, dur):
    img = yard(t); d = ImageDraw.Draw(img)
    dog(d, 600, 500, t, eye="open", m="o", wag=math.sin(t * 10) * 0.9)
    d.text((720, 270), "?", font=font(FB, 80), fill=(230, 80, 40, 255))
    return img
def a2_s2(t, dur):
    img = yard(t); lay = layer(); speed = 300 + 900 * (t / dur)
    dog(ImageDraw.Draw(lay), 640, 500, t, eye="big", m="smile", wag=0.9)
    img = rot(img, lay, -(t * speed) % 360, 640, 400); d = ImageDraw.Draw(img)
    for k in range(6): a = t * 6 + k; d.arc((470, 230, 810, 570), math.degrees(a), math.degrees(a) + 40, fill=(255, 255, 255, 220), width=6)
    return img
def a2_s3(t, dur):
    img = yard(t); lay = layer(); dog(ImageDraw.Draw(lay), 560, 500, t, eye="dizzy", m="o", wag=0)
    img = rot(img, lay, 80, 560, 450); d = ImageDraw.Draw(img)
    for k in range(4): star(d, 470 + 90 * math.cos(t * 4 + k * 1.6), 370 + 25 * math.sin(t * 4 + k * 1.6))
    bird(d, 980, 300, t)
    return img
def a2_s4(t, dur):
    img = yard(t); d = ImageDraw.Draw(img)
    hy = dog(d, 600, 500, t, eye="closed", m="smile", wag=math.sin(t * 16) * 0.7)
    bird(d, 600, hy - 52, t, 0.9, eye="closed")
    for k in range(3): heart(d, 700 + k * 50, 330 - (t * 30 + k * 30) % 90, 12)
    return img

# ================= Film 3: Khỉ Tít và vỏ chuối =================
PEELS = [(300, 515), (380, 540), (240, 545), (450, 520), (330, 555)]
def a3_s1(t, dur):
    img = jungle(t); d = ImageDraw.Draw(img); u = t / dur
    n = min(5, int(u * 6))
    for i in range(n): banana(d, *PEELS[i], 1.0, True, i)
    hx, hy = monkey(d, 640, 500, t, eye="closed", m="wide", arm=0.6 + 0.4 * math.sin(t * 6))
    banana(d, hx, hy - 10, 1.0)
    if (t * 2) % 1 < 0.5: k = (t * 2) % 1 * 2; banana(d, 640 - k * 250, 330 - math.sin(k * math.pi) * 120 + k * 150, 1.0, True, k * 5)
    for k in range(4): banana(d, 860 + k * 40, 500, 1.0)
    return img
def a3_s2(t, dur):
    img = jungle(t); d = ImageDraw.Draw(img)
    for i in range(5): banana(d, *PEELS[i], 1.0, True, i)
    monkey(d, 820, 500, t, eye="open", m="smile", arm=0.9)
    turtle(d, 260 + t * 8, 500, t)
    return img
def a3_s3(t, dur):
    img = jungle(t); d = ImageDraw.Draw(img); u = t / dur
    for i in range(5): banana(d, *PEELS[i], 1.0, True, i)
    if u < 0.35: x = 820 - u / 0.35 * 470; y = 500; ang = 0; eye, m = "open", "smile"
    elif u < 0.7: k = (u - 0.35) / 0.35; x = 350 - k * 120; y = 500 - math.sin(k * math.pi) * 200; ang = k * 270; eye, m = "big", "o"
    else: x, y, ang = 230, 520, 270; eye, m = "dizzy", "o"
    lay = layer(); monkey(ImageDraw.Draw(lay), x, y, t, eye=eye, m=m, arm=1 if u > 0.35 else 0.2)
    img = rot(img, lay, ang if u < 0.7 else 90, x, y - 80); d = ImageDraw.Draw(img)
    if u >= 0.7:
        for k in range(4): star(d, 180 + 80 * math.cos(t * 4 + k * 1.6), 400 + 20 * math.sin(t * 4 + k * 1.6))
        banana(d, 175, 395, 1.0, True, 2)
    if u < 0.4: lines_speed(d, x + 220, 420)
    turtle(d, 900, 500, t, eye="open", m="o")
    return img
def a3_s4(t, dur):
    img = jungle(t); d = ImageDraw.Draw(img); u = t / dur
    left = max(0, 5 - int(u * 6))
    for i in range(left): banana(d, *PEELS[i], 1.0, True, i)
    d.rounded_rectangle((520, 400, 620, 510), 10, fill=(60, 150, 90, 255), outline=INK, width=3); d.rectangle((510, 390, 630, 410), fill=(50, 120, 70, 255))
    ctext(d, 570, 440, "RÁC", font(FB, 26), (255, 255, 255, 255))
    monkey(d, 420, 500, t, eye="closed", m="smile", arm=0.8)
    turtle(d, 820, 500, t, eye="closed")
    return img

# ================= Film 4: Voi Bông đi tắm =================
def spray(d, x0, y0, x1, y1, t, n=26, h=120):
    for k in range(n):
        u = ((t * 1.5 + k / n) % 1.0); x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u - math.sin(u * math.pi) * h
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(120, 190, 250, 230))
def drench(d, x, y, t):
    for k in range(8): yy = y + (t * 120 + k * 30) % 90; d.ellipse((x - 60 + k * 16 - 4, yy - 6, x - 60 + k * 16 + 4, yy + 6), fill=(120, 190, 250, 230))
def rock(d, x, y): d.chord((x - 90, y - 70, x + 90, y + 40), 180, 360, fill=(150, 145, 140, 255), outline=(100, 95, 90, 255), width=3)
def a4_s1(t, dur):
    img = river(t); d = ImageDraw.Draw(img)
    tip = elephant(d, 560, 500, t, trunk=0.15, eye="closed")
    for k in range(5): yy = tip[1] - (t * 80 + k * 20) % 60; d.ellipse((tip[0] - 5, yy - 5, tip[0] + 5, yy + 5), fill=(120, 190, 250, 200))
    rock(d, 1000, 500); monkey(d, 1000, 470, t, s=0.7)
    return img
def a4_s2(t, dur):
    img = river(t); d = ImageDraw.Draw(img); u = t / dur
    rock(d, 1000, 500); monkey(d, 1000, 470, t, s=0.7, eye="closed" if u > 0.4 else "open", m="o" if u > 0.4 else "smile")
    tip = elephant(d, 560, 500, t, trunk=0.85, eye="closed" if u < 0.5 else "big")
    if u > 0.15: spray(d, tip[0], tip[1], 1000, 330, t)
    if u > 0.4: drench(d, 1000, 300, t)
    return img
def a4_s3(t, dur):
    img = river(t); d = ImageDraw.Draw(img); u = t / dur
    lay = layer(); tip = elephant(ImageDraw.Draw(lay), 640, 500, t, trunk=0.85, eye="big", m="o")
    img = Image.alpha_composite(img, lay.transpose(Image.FLIP_LEFT_RIGHT)); d = ImageDraw.Draw(img)
    tip = (W - tip[0], tip[1])
    bx = 220 - (u * 80 if u > 0.4 else 0); by = 300 - (u * 40 if u > 0.4 else 0)
    bird(d, bx, by, t, 1.1, eye="closed" if u > 0.4 else "open")
    if u > 0.2: spray(d, tip[0], tip[1], bx, by - 30, t)
    if u > 0.4: drench(d, bx, by - 60, t)
    return img
def a4_s4(t, dur):
    img = river(t); d = ImageDraw.Draw(img); u = t / dur
    k = min(1, u * 1.6)
    for i, c in enumerate([(240, 70, 70), (250, 150, 40), (250, 220, 60), (90, 190, 90), (70, 140, 230), (150, 90, 210)]):
        r = 330 - i * 16
        if k > 0.1: d.arc((640 - r, 380 - r, 640 + r, 380 + r), 180, 180 + 180 * k, fill=c + (220,), width=16)
    rock(d, 1040, 500); monkey(d, 1040, 470, t, s=0.7, eye="closed", m="wide", arm=1)
    tip = elephant(d, 640, 500, t, trunk=1.0, eye="closed")
    spray(d, tip[0], tip[1], tip[0] + 10, tip[1] - 20, t, 18, 160)
    bird(d, 230, 400, t, 1.0, eye="closed")
    return img

# ================= Film 5: Cánh cụt Pin trượt băng =================
def fish(d, x, y, s=1.0):
    d.ellipse((x - 22 * s, y - 10 * s, x + 18 * s, y + 10 * s), fill=(250, 150, 60, 255)); d.polygon([(x + 14 * s, y), (x + 32 * s, y - 12 * s), (x + 32 * s, y + 12 * s)], fill=(250, 150, 60, 255)); d.ellipse((x - 14 * s, y - 4 * s, x - 8 * s, y + 2 * s), fill=INK)
def a5_s1(t, dur):
    img = ice(t); lay = layer(); x = 300 + t * 30
    penguin(ImageDraw.Draw(lay), x, 500, t, flap=1.0)
    img = rot(img, lay, math.sin(t * 8) * 12, x, 500); d = ImageDraw.Draw(img)
    for k in range(int(t * 2)): d.ellipse((290 + k * 15 - 8, 505, 290 + k * 15 + 8, 515), fill=(200, 225, 245, 255))
    return img
def a5_s2(t, dur):
    img = ice(t); u = t / dur; lay = layer(); x = 520 + min(u, 0.5) * 200
    penguin(ImageDraw.Draw(lay), x, 500, t, eye="big" if u < 0.5 else "closed", m="o", flap=1.0)
    ang = 0 if u < 0.25 else -min(1, (u - 0.25) / 0.2) * 88
    img = rot(img, lay, ang, x, 500); d = ImageDraw.Draw(img)
    if u > 0.45:
        for k in range(4): star(d, x + 120 + 60 * math.cos(t * 5 + k * 1.6), 420 + 18 * math.sin(t * 5 + k * 1.6))
    return img
def a5_s3(t, dur):
    img = ice(t); u = t / dur; lay = layer(); x = 120 + u * 1000
    penguin(ImageDraw.Draw(lay), x, 470, t, eye="closed", m="o", flap=1.0)
    img = rot(img, lay, -88, x, 470); d = ImageDraw.Draw(img)
    lines_speed(d, x - 140, 470, 4, 160, (120, 170, 220, 220))
    for k in range(6): d.ellipse((x - 200 - k * 40 - 6, 470 - (k % 2) * 20 - 6, x - 200 - k * 40 + 6, 470 - (k % 2) * 20 + 6), fill=(255, 255, 255, 255))
    fish(d, 1000, 280 - math.sin(t * 3) * 60)
    return img
def a5_s4(t, dur):
    img = ice(t); d = ImageDraw.Draw(img); u = t / dur
    d.line((1050, 330, 1050, 470), fill=INK, width=4); d.polygon([(1050, 330), (1120, 350), (1050, 370)], fill=(240, 80, 80, 255))
    for i in range(3):
        lay = layer(); x = 150 + min(1, u * 1.2) * (820 - i * 160); y = 440 + i * 30
        penguin(ImageDraw.Draw(lay), x, y, t, s=1.0 if i == 0 else 0.75, eye="closed", m="o", flap=1.0)
        img = rot(img, lay, -88, x, y)
    d = ImageDraw.Draw(img)
    if u > 0.8:
        d.ellipse((900, 260, 960, 320), fill=(250, 200, 40, 255), outline=(200, 150, 20, 255), width=4); ctext(d, 930, 272, "1", font(FB, 30), INK)
        for k in range(5): star(d, 930 + 120 * math.cos(t * 3 + k * 1.26), 290 + 60 * math.sin(t * 3 + k * 1.26))
    return img

# ================= Film 6: Ếch Ộp hát vang =================
def a6_s1(t, dur):
    img = pond(t); d = ImageDraw.Draw(img); lily(d, 640, 470, 170)
    frog(d, 640, 470, t, sac=0.2 + 0.15 * abs(math.sin(t * 5)), eye="closed", m="wide")
    for k in range(4): note(d, 760 + k * 70, 300 - (t * 50 + k * 40) % 160, 1.0)
    return img
def a6_s2(t, dur):
    img = pond(t); d = ImageDraw.Draw(img); u = t / dur; lily(d, 640, 470, 170); lily(d, 1020, 420, 90)
    frog(d, 640, 470, t, sac=0.3 + 0.7 * u, eye="closed", m="wide")
    bird(d, 1020, 410, t, 1.1, eye="closed")
    for side in (-1, 1): d.ellipse((1012 + side * 26 - 8, 360 - 8, 1012 + side * 26 + 8, 360 + 8), fill=(175, 125, 80, 255))
    for k in range(5): note(d, 480 - k * 60, 300 - (t * 70 + k * 30) % 180, 1.0 + u * 0.6)
    return img
def a6_s3(t, dur):
    img = pond(t); d = ImageDraw.Draw(img); u = t / dur; lily(d, 640, 470, 170)
    y = 470 - u * 260; x = 640 + math.sin(t * 2) * 60
    frog(d, x, y, t, sac=1.0, eye="big", m="o")
    for k in range(4): d.line((x - 60 + k * 40, y + 10, x - 70 + k * 40 + 10 * math.sin(t * 6 + k), y + 50), fill=(255, 255, 255, 200), width=3)
    return img
def a6_s4(t, dur):
    img = pond(t); d = ImageDraw.Draw(img); u = t / dur; lily(d, 640, 470, 170); lily(d, 300, 450, 90); lily(d, 1000, 450, 90)
    if u < 0.45: k = u / 0.45; y = 210 + k * 260; x = 640 + math.sin(k * 12) * 80 * (1 - k); sac = 1 - k * 0.8
    else: x, y, sac = 640, 470, 0.2 + 0.1 * abs(math.sin(t * 4))
    frog(d, x, y, t, sac=sac, eye="closed", m="smile")
    if u >= 0.45:
        bird(d, 300, 440, t, 1.0, eye="closed"); frog(d, 1000, 450, t, s=0.55, sac=0.15, eye="closed", col=(120, 200, 90))
        for k in range(4): note(d, 500 + k * 90, 260 - (t * 40 + k * 35) % 120, 0.8, (90, 150, 230, 255))
    return img

def end_card(text, c1, c2): return title_card("Hết", text, "Cười một cái nào", c1, c2)
SUB = "Phim hoạt hình hài · Các bạn động vật"
FILMS = {
 "1": ("dong-vat-meo-muop-va-co-buom", "Mèo Mướp và cô bướm", "Hết rồi. Bình tĩnh một chút, bạn bè sẽ tự đến.", (240, 150, 60), (255, 205, 120), [
    (8, a1_s1, [(0, "Mèo Mướp đang ngồi phơi nắng, thì một cô bướm bay tới."), (0.55, "Mướp: Bướm ơi, chơi với tớ nào!")]),
    (9, a1_s2, [(0, "Mướp lấy đà, rồi nhảy phốc lên một cái."), (0.55, "Ối! Bướm bay mất. Mướp rơi tõm vào chậu hoa.")]),
    (9, a1_s3, [(0, "Mướp: Bướm đâu rồi nhỉ?"), (0.45, "Bướm đậu ngay trên mũi. Mướp nhìn đến lác cả mắt!")]),
    (9, a1_s4, [(0, "Mướp ngồi yên, thở thật nhẹ nhàng."), (0.45, "Mướp: À, không cần bắt. Ngồi yên là bướm tự đến chơi!")])]),
 "2": ("dong-vat-cho-lu-duoi-duoi", "Chó Lu đuổi cái đuôi", "Hết rồi. Đôi khi thứ mình tìm ở ngay bên cạnh.", (190, 130, 80), (240, 200, 140), [
    (8, a2_s1, [(0, "Chó Lu thấy có cái gì đó cứ ngoe nguẩy phía sau."), (0.55, "Lu: Ai đi theo tớ đấy?")]),
    (8, a2_s2, [(0, "Lu quay vòng vòng để bắt."), (0.4, "Một vòng, hai vòng, rồi mười vòng!")]),
    (9, a2_s3, [(0, "Lu chóng mặt quá, ngã lăn ra đất."), (0.45, "Sẻ: Lu ơi, đó là cái đuôi của cậu mà!")]),
    (9, a2_s4, [(0, "Lu: Ồ! Thế thì nó là bạn thân nhất của tớ rồi."), (0.55, "Từ đó, cái đuôi chỉ dùng để vẫy chào thôi.")])]),
 "3": ("dong-vat-khi-tit-va-vo-chuoi", "Khỉ Tít và vỏ chuối", "Hết rồi. Vứt rác đúng chỗ, không ai bị ngã.", (110, 170, 80), (190, 230, 130), [
    (9, a3_s1, [(0, "Khỉ Tít ăn chuối rất nhanh. Ăn xong, Tít vứt vỏ ra sau lưng."), (0.6, "Tít: Một quả, hai quả, ba quả!")]),
    (9, a3_s2, [(0, "Rùa: Tít ơi, nhặt vỏ chuối đi, kẻo trượt ngã đấy."), (0.55, "Tít: Không sao đâu, tớ nhanh lắm!")]),
    (9, a3_s3, [(0, "Tít chạy đi lấy thêm chuối. Và trượt một cái thật dài!"), (0.7, "Tít: Ái da!")]),
    (9, a3_s4, [(0, "Tít: Từ giờ, tớ bỏ vỏ chuối vào thùng rác."), (0.55, "Rùa: Đúng rồi! Gọn gàng thì không ai bị ngã.")])]),
 "4": ("dong-vat-voi-bong-di-tam", "Voi Bông đi tắm", "Hết rồi. Lỡ làm phiền bạn thì nói lời xin lỗi.", (90, 150, 220), (160, 210, 250), [
    (8, a4_s1, [(0, "Voi Bông ra sông tắm. Bông hút thật nhiều nước vào vòi."), (0.6, "Bông: Tắm mát nào!")]),
    (9, a4_s2, [(0, "Bông phun nước lên. Ơ, nước bay hết sang Khỉ Tít."), (0.55, "Tít: Ướt hết lông tớ rồi!")]),
    (9, a4_s3, [(0, "Bông quay người, phun lần nữa. Lần này đến lượt Sẻ."), (0.55, "Sẻ: Bông ơi, phun lên người cậu ấy!")]),
    (10, a4_s4, [(0, "Bông giơ vòi thật cao. Nước rơi xuống thành cầu vồng."), (0.5, "Bông: Xin lỗi các cậu nhé. Giờ mình cùng tắm nào!")])]),
 "5": ("dong-vat-canh-cut-pin-truot-bang", "Cánh cụt Pin trượt băng", "Hết rồi. Ngã thì đứng dậy, và thử một cách mới.", (80, 140, 210), (180, 220, 250), [
    (8, a5_s1, [(0, "Cánh cụt Pin muốn đi thật nhanh trên băng. Nhưng chân Pin ngắn quá."), (0.6, "Pin: Lạch bạch, lạch bạch.")]),
    (8, a5_s2, [(0, "Pin bước vội, trượt chân, và ngã sấp bụng."), (0.6, "Pin: Ối!")]),
    (9, a5_s3, [(0, "Nhưng mà, Pin trượt vèo vèo như một chiếc xe trượt tuyết!"), (0.6, "Pin: Ô hô, nhanh quá!")]),
    (10, a5_s4, [(0, "Pin rủ các bạn cùng thi trượt bụng."), (0.5, "Pin: Ngã một lần, mình lại tìm ra cách đi nhanh hơn!")])]),
 "6": ("dong-vat-ech-op-hat-vang", "Ếch Ộp hát vang", "Hết rồi. Hát vừa đủ nghe, ai cũng vui.", (90, 170, 90), (170, 225, 140), [
    (8, a6_s1, [(0, "Ếch Ộp rất thích hát. Ộp hát to nhất cả ao."), (0.6, "Ộp: Ộp ộp ộp!")]),
    (9, a6_s2, [(0, "Ộp muốn hát to hơn nữa. Má Ộp phồng lên, phồng lên."), (0.6, "Sẻ: Ộp ơi, to quá rồi!")]),
    (9, a6_s3, [(0, "Má phồng to như quả bóng, và Ộp bay lên trời!"), (0.55, "Ộp: Ơ, sao tớ lại bay thế này?")]),
    (10, a6_s4, [(0, "Ộp thở ra từ từ, rồi hạ xuống chiếc lá sen."), (0.5, "Ộp: Hát vừa đủ nghe thôi. Mọi người cùng hát nhé!")])]),
}

def build(k):
    slug, title, end, c1, c2, body = FILMS[k]
    return slug, title, end, [(5, title_card(title, SUB, "Cho cả nhà", c1, c2), [])] + body + [(6, end_card(end.replace("Hết rồi. ", ""), c1, c2), [])]

def fun_bg(seed):
    def f(total):
        path = f"/tmp/abg_{seed}.wav"; music(path, total, seed, beat=0.28); return voice.read_wav(path) * 0.9
    return f

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for k in (sys.argv[2:] or FILMS):
            slug, title, end, scenes = build(k); tiles = []
            for dur, fn, subs in scenes[1:-1]:
                for fr in (0.25, 0.55, 0.9):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/animal{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        slug, title, end, scenes = build(k)
        voice.render_voiced(slug, scenes, sys.argv[1], subtitle, fun_bg(int(k) * 13 + 5), {0: f"{title}. Phim hoạt hình hài.", len(scenes) - 1: end})
