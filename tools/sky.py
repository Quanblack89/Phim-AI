import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import kids, voice
from toys import wheel, face, toy_room, layer, plane, sky as sky_bg, airport
from construct import site, floors, name_speak
import topics

YEL = (250, 200, 40, 255)

def lattice(d, x1, y1, x2, y2, w, col=YEL, n=10):
    # vertical or horizontal lattice between two points, width w
    vert = abs(x1 - x2) < abs(y1 - y2)
    if vert:
        d.line((x1 - w, y1, x2 - w, y2), fill=col, width=6); d.line((x1 + w, y1, x2 + w, y2), fill=col, width=6)
        for k in range(n):
            ya = y1 + (y2 - y1) * k / n; yb = y1 + (y2 - y1) * (k + 1) / n
            d.line((x1 - w, ya, x1 + w, yb), fill=col, width=3); d.line((x1 - w, ya, x1 + w, ya), fill=col, width=3)
    else:
        d.line((x1, y1 - w, x2, y2 - w), fill=col, width=6); d.line((x1, y1 + w, x2, y2 + w), fill=col, width=6)
        for k in range(n):
            xa = x1 + (x2 - x1) * k / n; xb = x1 + (x2 - x1) * (k + 1) / n
            d.line((xa, y1 - w, xb, y1 + w), fill=col, width=3)

# ---------- construction cranes ----------
def tower_crane(d, x, y, t, trolley=0.5, drop=0.5, carry=True, mood="happy", h=420):
    top = y - h
    d.rectangle((x - 50, y - 20, x + 50, y), fill=(120, 120, 130, 255))
    lattice(d, x, y - 20, x, top, 18, n=12)
    lattice(d, x - 160, top, x + 520, top, 12, n=18)
    d.line((x, top - 70, x + 520, top - 12), fill=INK, width=2); d.line((x, top - 70, x - 160, top - 12), fill=INK, width=2)
    d.polygon([(x - 12, top - 12), (x + 12, top - 12), (x, top - 75)], fill=YEL)
    d.rectangle((x - 175, top + 10, x - 120, top + 55), fill=(110, 110, 120, 255), outline=INK, width=2)
    d.rounded_rectangle((x + 15, top + 10, x + 85, top + 70), 10, fill=(250, 210, 60, 255), outline=INK, width=3)
    face(d, x + 50, top + 35, t, 0.55, mood)
    tx = x + 120 + trolley * 380
    d.rectangle((tx - 16, top + 8, tx + 16, top + 22), fill=(80, 80, 90, 255))
    hy = top + 40 + drop * (h - 120)
    d.line((tx, top + 22, tx, hy), fill=INK, width=3); d.arc((tx - 12, hy - 4, tx + 12, hy + 20), 0, 200, fill=INK, width=4)
    if carry:
        d.line((tx, hy + 10, tx - 60, hy + 45), fill=INK, width=2); d.line((tx, hy + 10, tx + 60, hy + 45), fill=INK, width=2)
        d.rectangle((tx - 90, hy + 45, tx + 90, hy + 68), fill=(200, 110, 70, 255), outline=INK, width=2)
    return tx, hy

def truck_crane(d, x, y, t, s=1.0, fold=0.0, carry=False, cargo=0, mood="happy"):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rectangle(S(-230, -70, 120, -40), fill=(70, 70, 80, 255))
    d.rectangle(S(-230, -90, 40, -70), fill=(90, 150, 220, 255), outline=INK, width=2)
    for k in range(cargo): d.rectangle(S(-220 + k * 85, -150, -150 + k * 85, -90), fill=(200, 140, 80, 255), outline=INK, width=2)
    d.rounded_rectangle(S(120, -180, 230, -45), 16, fill=(90, 150, 230, 255), outline=INK, width=3)
    d.rounded_rectangle(S(140, -165, 215, -120), 10, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 180 * s, y - 85 * s, t, 0.65 * s, mood)
    bx, by = x + 80 * s, y - 90 * s
    d.rectangle((bx - 15 * s, by - 60 * s, bx + 15 * s, by), fill=(240, 180, 30, 255), outline=INK)
    a1 = math.radians(70 + 40 * fold); ex, ey = bx - 150 * s * math.cos(math.radians(180) - a1), by - 60 * s - 150 * s * math.sin(a1)
    ex = bx + 150 * s * math.cos(a1 + math.pi / 2 * fold) * -1; ey = by - 60 * s - 150 * s * math.sin(a1)
    d.line((bx, by - 60 * s, ex, ey), fill=(240, 180, 30, 255), width=int(18 * s))
    a2 = math.radians(-60 - 40 * fold); fx, fy = ex - 170 * s * math.cos(a2), ey - 170 * s * math.sin(a2)
    d.line((ex, ey, fx, fy), fill=(230, 170, 30, 255), width=int(14 * s))
    d.line((fx, fy, fx, fy + 60 * s), fill=INK, width=3)
    if carry: d.rectangle((fx - 35 * s, fy + 60 * s, fx + 35 * s, fy + 120 * s), fill=(200, 140, 80, 255), outline=INK, width=2)
    for wx in (-180, -100, 170): wheel(d, x + wx * s, y - 25 * s, 30 * s, t)
    return fx, fy

def mobile_crane(d, x, y, t, s=1.0, boom=0.5, ext=0.5, legs=1.0, carry=False, mood="happy"):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-260, -110, 200, -45), 14, fill=(240, 90, 60, 255), outline=INK, width=3)
    d.rounded_rectangle(S(200, -170, 290, -45), 16, fill=(245, 110, 70, 255), outline=INK, width=3)
    d.rounded_rectangle(S(215, -155, 275, -115), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 245 * s, y - 80 * s, t, 0.55 * s, mood)
    for wx in (-210, -130, 60, 140): wheel(d, x + wx * s, y - 25 * s, 30 * s, t)
    for lx in (-250, 180):
        d.rectangle(S(lx, -60, lx + 20, -60 + 55 * legs), fill=(90, 90, 100, 255)); d.rectangle(S(lx - 15, -10 + 55 * legs - 50, lx + 35, -60 + 55 * legs + 8), fill=(90, 90, 100, 255))
    px, py = x - 40 * s, y - 120 * s
    d.rounded_rectangle(S(-110, -175, 30, -110), 12, fill=(250, 200, 40, 255), outline=INK, width=3)
    a = math.radians(15 + 50 * boom); L = (260 + 300 * ext) * s
    ex, ey = px + L * math.cos(a), py - L * math.sin(a)
    for k, w in enumerate((26, 20, 14)):
        seg = L * (0.45 + 0.27 * k)
        d.line((px, py, px + seg * math.cos(a), py - seg * math.sin(a)), fill=[(240, 180, 30, 255), (245, 195, 50, 255), (250, 210, 70, 255)][k], width=int(w * s))
    hy = ey + 120 * s
    d.line((ex, ey, ex, hy), fill=INK, width=3); d.arc((ex - 12, hy - 4, ex + 12, hy + 20), 0, 200, fill=INK, width=4)
    if carry: d.rectangle((ex - 60 * s, hy + 20, ex + 60 * s, hy + 70 * s), fill=(150, 150, 160, 255), outline=INK, width=2)
    return ex, hy

# ---------- air & space ----------
def helicopter(d, x, y, t, s=1.0, mood="happy", load=False):
    d.line((x - 70 * s, y - 10 * s, x - 260 * s, y - 40 * s), fill=(230, 80, 60, 255), width=int(22 * s))
    ra = t * 30; d.line((x - 260 * s + 30 * s * math.cos(ra), y - 40 * s + 30 * s * math.sin(ra), x - 260 * s - 30 * s * math.cos(ra), y - 40 * s - 30 * s * math.sin(ra)), fill=INK, width=4)
    d.ellipse((x - 120 * s, y - 80 * s, x + 120 * s, y + 60 * s), fill=(240, 90, 70, 255), outline=INK, width=3)
    d.chord((x + 10 * s, y - 70 * s, x + 115 * s, y + 30 * s), 270, 90, fill=(190, 230, 255, 255))
    face(d, x + 40 * s, y + 5 * s, t, 0.6 * s, mood)
    d.line((x - 70 * s, y + 85 * s, x + 80 * s, y + 85 * s), fill=INK, width=5); d.line((x - 40 * s, y + 55 * s, x - 40 * s, y + 85 * s), fill=INK, width=4); d.line((x + 50 * s, y + 55 * s, x + 50 * s, y + 85 * s), fill=INK, width=4)
    d.line((x, y - 80 * s, x, y - 100 * s), fill=INK, width=5)
    w = 230 * s * abs(math.cos(t * 25)) + 20
    d.line((x - w, y - 100 * s, x + w, y - 100 * s), fill=(60, 60, 70, 255), width=6)
    if load:
        d.line((x, y + 60 * s, x, y + 160 * s), fill=INK, width=2); d.rectangle((x - 45 * s, y + 160 * s, x + 45 * s, y + 220 * s), fill=(200, 140, 80, 255), outline=INK, width=2)
        d.rectangle((x - 10 * s, y + 175 * s, x + 10 * s, y + 205 * s), fill=(230, 60, 60, 255)); d.rectangle((x - 25 * s, y + 182 * s, x + 25 * s, y + 198 * s), fill=(230, 60, 60, 255))

def seaplane(d, x, y, t, s=1.0, mood="happy"):
    plane(d, x, y, t, s, mood)
    d.line((x - 40 * s, y + 30 * s, x - 70 * s, y + 85 * s), fill=INK, width=4); d.line((x + 80 * s, y + 30 * s, x + 90 * s, y + 85 * s), fill=INK, width=4)
    d.rounded_rectangle((x - 150 * s, y + 80 * s, x + 170 * s, y + 105 * s), 12, fill=(250, 200, 40, 255), outline=INK, width=3)

def big_rocket(d, x, y, t, s=1.0, mood="happy", flame=True):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.polygon([(x, y - 420 * s), (x - 55 * s, y - 320 * s), (x + 55 * s, y - 320 * s)], fill=(230, 70, 70, 255), outline=INK)
    d.rectangle(S(-55, -320, 55, -60), fill=(245, 245, 250, 255), outline=INK, width=3)
    d.rectangle(S(-55, -200, 55, -185), fill=(90, 140, 230, 255))
    d.ellipse(S(-30, -290, 30, -230), fill=(30, 40, 70, 255), outline=INK, width=3)
    face(d, x, y - 262 * s, t, 0.55 * s, mood)
    d.polygon([(x - 55 * s, y - 150 * s), (x - 110 * s, y - 40 * s), (x - 55 * s, y - 60 * s)], fill=(230, 70, 70, 255), outline=INK)
    d.polygon([(x + 55 * s, y - 150 * s), (x + 110 * s, y - 40 * s), (x + 55 * s, y - 60 * s)], fill=(230, 70, 70, 255), outline=INK)
    d.rectangle(S(-35, -60, 35, -35), fill=(90, 90, 100, 255))
    if flame:
        fl = (120 + 40 * math.sin(t * 25)) * s
        d.polygon([(x - 35 * s, y - 35 * s), (x + 35 * s, y - 35 * s), (x, y - 35 * s + fl)], fill=(255, 150, 40, 255)); d.polygon([(x - 18 * s, y - 35 * s), (x + 18 * s, y - 35 * s), (x, y - 35 * s + fl * 0.6)], fill=(255, 240, 120, 255))

def astronaut(d, x, y, t, scale=0.7):
    s = scale
    d.rounded_rectangle((x - 45 * s, y - 160 * s, x + 45 * s, y - 50 * s), 20, fill=(245, 245, 250, 255), outline=INK, width=3)
    d.rectangle((x - 35 * s, y - 50 * s, x - 8 * s, y), fill=(240, 240, 245, 255), outline=INK); d.rectangle((x + 8 * s, y - 50 * s, x + 35 * s, y), fill=(240, 240, 245, 255), outline=INK)
    d.ellipse((x - 55 * s, y - 270 * s, x + 55 * s, y - 150 * s), fill=(245, 245, 250, 255), outline=INK, width=3)
    d.ellipse((x - 38 * s, y - 250 * s, x + 38 * s, y - 175 * s), fill=SKIN)
    d.chord((x - 38 * s, y - 252 * s, x + 38 * s, y - 205 * s), 180, 360, fill=(40, 30, 30, 255))
    for dx in (-13, 13): d.ellipse((x + dx * s - 4, y - 215 * s - 4, x + dx * s + 4, y - 215 * s + 4), fill=INK)
    d.arc((x - 12 * s, y - 208 * s, x + 12 * s, y - 192 * s), 20, 160, fill=INK, width=3)
    d.rectangle((x - 18 * s, y - 130 * s, x + 18 * s, y - 100 * s), fill=(90, 140, 230, 255))

# ---------- self-driving ----------
def auto_car(d, x, y, t, s=1.0, mood="happy", sense=True, stop=False):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    if sense:
        for k in range(3):
            r = (60 + ((t * 120 + k * 60) % 180)) * s
            d.arc((x + 60 * s - r, y - 170 * s - r * 0.6, x + 60 * s + r, y - 170 * s + r * 0.6), 300, 60, fill=(80, 200, 255, int(220 * (1 - ((t * 120 + k * 60) % 180) / 180))), width=4)
    d.rounded_rectangle(S(-170, -150, 170, -35), 50, fill=(120, 210, 200, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-120, -140, 110, -90), 22, fill=(190, 230, 255, 255), outline=INK, width=2)
    d.rectangle(S(-12, -185, 12, -150), fill=(60, 60, 70, 255)); d.ellipse(S(-22, -205, 22, -175), fill=(70, 80, 100, 255), outline=INK, width=2)
    d.ellipse(S(-6, -196, 6, -184), fill=(80, 200, 255, 255) if int(t * 3) % 2 == 0 else (40, 120, 200, 255))
    face(d, x + 115 * s, y - 70 * s, t, 0.6 * s, mood)
    if stop: d.ellipse(S(150, -80, 175, -55), fill=(255, 70, 70, 255))
    for wx in (-100, 100): wheel(d, x + wx * s, y - 25 * s, 30 * s, 0 if stop else t)

def delivery_bot(d, x, y, t, s=1.0, mood="happy", open_=False):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.line((x - 50 * s, y - 120 * s, x - 50 * s, y - 230 * s), fill=INK, width=3)
    d.polygon([(x - 50 * s, y - 230 * s), (x - 5 * s, y - 215 * s), (x - 50 * s, y - 200 * s)], fill=(255, 120, 60, 255))
    d.rounded_rectangle(S(-80, -130, 80, -30), 18, fill=(245, 245, 250, 255), outline=INK, width=3)
    if open_: d.polygon([(x - 80 * s, y - 130 * s), (x + 80 * s, y - 130 * s), (x + 60 * s, y - 190 * s), (x - 60 * s, y - 190 * s)], fill=(230, 230, 240, 255), outline=INK); d.rectangle(S(-40, -150, 40, -125), fill=(200, 140, 80, 255))
    d.rounded_rectangle(S(20, -110, 72, -70), 10, fill=(30, 40, 70, 255))
    for dx in (34, 58): d.ellipse((x + dx * s - 6, y - 96 * s - 6, x + dx * s + 6, y - 96 * s + 6), fill=(110, 235, 255, 255))
    d.arc((x + 34 * s, y - 92 * s, x + 58 * s, y - 76 * s), 20, 160, fill=(110, 235, 255, 255), width=3)
    for wx in (-55, 0, 55): wheel(d, x + wx * s, y - 18 * s, 16 * s, t)

def sidewalk(t, speed=120):
    img = grad((150, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    for i in range(10):
        x = (i * 200 - t * speed * 0.5) % 2000 - 200; h = 150 + (i * 47) % 100
        d.rectangle((x, 430 - h, x + 170, 430), fill=[(245, 215, 185, 255), (210, 225, 245, 255), (240, 230, 200, 255)][i % 3])
        d.rectangle((x + 60, 360, x + 110, 430), fill=(150, 100, 60, 255))
        for wy in range(430 - h + 18, 340, 40): d.rectangle((x + 20, wy, x + 60, wy + 24), fill=(170, 210, 240, 255)); d.rectangle((x + 110, wy, x + 150, wy + 24), fill=(170, 210, 240, 255))
    d.rectangle((0, 430, W, 560), fill=(215, 210, 200, 255))
    for k in range(14):
        x = (k * 100 - t * speed) % 1400 - 100; d.line((x, 430, x - 40, 560), fill=(195, 190, 180, 255), width=3)
    d.rectangle((0, 560, W, H), fill=(80, 80, 90, 255))
    return img

# ================= scenes =================
def sky_site(t):
    img = grad((150, 205, 250), (230, 240, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 520, W, H), fill=(190, 150, 100, 255)); return img, d

def tower_floors(d, n, x0=780, w=300):
    for k in range(n):
        d.rectangle((x0, 520 - (k + 1) * 60, x0 + w, 520 - k * 60), fill=(235, 215, 185, 255), outline=INK, width=3)
        for wx in range(x0 + 25, x0 + w - 40, 75): d.rectangle((wx, 520 - (k + 1) * 60 + 12, wx + 40, 520 - (k + 1) * 60 + 44), fill=(170, 210, 240, 255))

# T1 tower crane
def t1_s1(t, dur):
    img = room(t); d = ImageDraw.Draw(img); d.ellipse((380, 470, 1100, 590), fill=(120, 180, 230, 255)); kid(d, 300, 600, t, "happy", arm_up=True)
    lay = layer(); tower_crane(ImageDraw.Draw(lay), 600, 540, t, 0.4 + 0.3 * math.sin(t), 0.4, True, h=300)
    return Image.alpha_composite(img, lay)
def t1_s2(t, dur):
    img, d = sky_site(t); tower_floors(d, 3); k = t / dur
    tower_crane(d, 360, 520, t, trolley=0.1 + 0.4 * k, drop=0.75 - 0.6 * k); return img
def t1_s3(t, dur):
    img, d = sky_site(t); k = t / dur; tower_floors(d, 3 if k < 0.75 else 4)
    tower_crane(d, 360, 520, t, trolley=min(1.0, 0.5 + k), drop=0.15 + 0.25 * max(0, k - 0.5), carry=k < 0.75); return img
def t1_s4(t, dur):
    img, d = sky_site(t); tower_floors(d, 6)
    tower_crane(d, 360, 520, t, trolley=0.5, drop=0.2, carry=False); kid(d, 650, 600, t, "happy", arm_up=True, scale=0.7); d.chord((612, 418, 688, 460), 180, 360, fill=(255, 210, 40, 255))
    return img

# T2 truck crane
def t2_s1(t, dur): return toy_room(t, lambda d, t: truck_crane(d, 760, 550, t, 0.55, fold=1.0))
def t2_s2(t, dur):
    img, d = sky_site(t)
    for k in range(3): d.rectangle((960 + k * 90, 450, 1030 + k * 90, 520), fill=(200, 140, 80, 255), outline=INK, width=2)
    truck_crane(d, 520, 590, t * 3 if t < dur * 0.5 else 0, 0.9, fold=1.0); return img
def t2_s3(t, dur):
    img, d = sky_site(t); k = t / dur
    left = 3 - int(k * 3.2)
    for j in range(max(0, left)): d.rectangle((960 + j * 90, 450, 1030 + j * 90, 520), fill=(200, 140, 80, 255), outline=INK, width=2)
    truck_crane(d, 520, 590, 0, 0.9, fold=0.4 + 0.3 * math.sin(t * 2), carry=(k * 3.2) % 1 < 0.6, cargo=min(3, int(k * 3.2))); return img
def t2_s4(t, dur):
    img = topics.street(t, "green"); d = ImageDraw.Draw(img); truck_crane(d, (t / dur) * 1400 - 150, 460, t * 3, 0.75, fold=1.0, cargo=3); return img

# T3 mobile crane
def t3_s1(t, dur): return toy_room(t, lambda d, t: mobile_crane(d, 740, 550, t, 0.5, boom=0.4 + 0.2 * math.sin(t), ext=0.3, legs=0))
def t3_s2(t, dur):
    img, d = sky_site(t); k = t / dur
    mobile_crane(d, 420 + max(0, 0.5 - k) * 600, 545, t * 3 if k < 0.5 else 0, 0.8, boom=0.1, ext=0.0, legs=max(0, (k - 0.5) * 2)); return img
def t3_s3(t, dur):
    img, d = sky_site(t); k = t / dur
    d.rectangle((900, 300, 1200, 520), fill=(235, 215, 185, 255), outline=INK, width=3)
    ex, hy = mobile_crane(d, 420, 545, 0, 0.8, boom=0.2 + 0.6 * min(1, k * 1.5), ext=min(1, k * 1.5), legs=1, carry=True)
    return img
def t3_s4(t, dur):
    img, d = sky_site(t)
    d.rectangle((900, 300, 1200, 520), fill=(235, 215, 185, 255), outline=INK, width=3); d.rectangle((950, 250, 1150, 300), fill=(150, 150, 160, 255), outline=INK, width=2)
    mobile_crane(d, 420, 545, 0, 0.8, boom=0.8, ext=1.0, legs=1, carry=False); return img

# A1 helicopter
def island(d, x):
    d.rectangle((0, 470, W, H), fill=(70, 140, 220, 255)); d.ellipse((x - 220, 420, x + 220, 520), fill=(240, 220, 150, 255))
    d.rectangle((x - 10, 330, x + 10, 450), fill=(140, 95, 60, 255)); d.ellipse((x - 70, 290, x + 70, 350), fill=(70, 160, 80, 255))
def a1_s1(t, dur): return toy_room(t, lambda d, t: helicopter(d, 760, 380 + 15 * math.sin(t * 2), t, 0.6))
def a1_s2(t, dur):
    img = airport(t); d = ImageDraw.Draw(img); helicopter(d, 640, 380 - min(1, t / dur * 1.4) * 220, t, 0.9, "happy", load=True); return img
def a1_s3(t, dur):
    img = sky_bg(t, 160); d = ImageDraw.Draw(img); d.rectangle((0, 520, W, H), fill=(70, 140, 220, 255))
    for k in range(8): d.arc(((k * 180 + t * 60) % W, 540, (k * 180 + t * 60) % W + 80, 570), 200, 340, fill=(220, 240, 255, 255), width=3)
    helicopter(d, 640, 250, t, 0.9, "happy", load=True); return img
def a1_s4(t, dur):
    img = sky_bg(t, 30); d = ImageDraw.Draw(img); island(d, 760); k = t / dur
    helicopter(d, 760, 200, t, 0.8, "happy", load=k < 0.5)
    if k >= 0.5: d.rectangle((715, 410, 805, 470), fill=(200, 140, 80, 255), outline=INK, width=2)
    kid(d, 1010, 520, t, "happy", arm_up=True, scale=0.6, shirt=(80, 170, 120, 255))
    return img

# A2 rocket to the Moon
def a2_s1(t, dur): return toy_room(t, lambda d, t: big_rocket(d, 760, 560, t, 0.45, "happy", flame=False))
def a2_s2(t, dur):
    img = grad((120, 180, 240), (220, 235, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 520, W, H), fill=(160, 160, 170, 255))
    k = t / dur; y = 560 - max(0, k - 0.5) ** 2 * 3000
    d.rectangle((780, 150, 810, 560), fill=(200, 60, 60, 255))
    for j in range(8): d.line((780, 150 + j * 50, 810, 200 + j * 50), fill=(150, 40, 40, 255), width=3)
    if k < 0.5: ctext(d, 300, 120, str(max(1, 3 - int(k * 6))), font(FB, 120), (255, 255, 255, 255))
    big_rocket(d, 640, y, t, 0.9, "wow" if k > 0.5 else "happy", flame=k > 0.45)
    if k > 0.45:
        lay = layer(); dl = ImageDraw.Draw(lay)
        for j in range(8): r = 60 + j * 15; dl.ellipse((640 - r * 2 + j * 20, 520 - r * 0.5, 640 + r * 2 - j * 20, 520 + r * 0.5), fill=(240, 240, 245, 120))
        img = Image.alpha_composite(img, lay)
    return img
def a2_s3(t, dur):
    img = topics.space(t); d = ImageDraw.Draw(img)
    r = 200; d.ellipse((-120 - r, 700 - r, -120 + r, 700 + r), fill=(70, 140, 230, 255)); d.ellipse((-100, 560, 0, 620), fill=(80, 170, 80, 255))
    d.ellipse((1060, 80, 1220, 240), fill=(220, 220, 225, 255)); d.ellipse((1100, 120, 1140, 160), fill=(190, 190, 195, 255)); d.ellipse((1150, 170, 1180, 200), fill=(190, 190, 195, 255))
    lay = layer(); big_rocket(ImageDraw.Draw(lay), 640, 520, t, 0.7, "happy"); img = Image.alpha_composite(img, lay.rotate(-50, center=(640, 380), resample=Image.BICUBIC))
    return img
def a2_s4(t, dur):
    img = topics.space(t); d = ImageDraw.Draw(img)
    d.ellipse((-300, 470, 1580, 1100), fill=(205, 205, 210, 255))
    for cx, cy, r in [(200, 560, 50), (520, 610, 35), (980, 560, 60), (1180, 640, 30)]: d.ellipse((cx - r, cy - r * 0.4, cx + r, cy + r * 0.4), fill=(180, 180, 185, 255))
    big_rocket(d, 330, 560, t, 0.6, "happy", flame=False)
    astronaut(d, 760, 560 - abs(math.sin(t * 1.5)) * 50, t, 0.8)
    d.line((960, 560, 960, 380), fill=INK, width=4); d.rectangle((960, 380, 1060, 440), fill=(230, 70, 70, 255))
    d.ellipse((1060, 80, 1180, 200), fill=(70, 140, 230, 255)); d.ellipse((1090, 110, 1130, 150), fill=(80, 170, 80, 255))
    return img

# A3 seaplane
def lake(t):
    img = grad((140, 205, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    for k in range(5): d.polygon([(k * 300 - 100, 430), (k * 300 + 60, 260 + (k % 2) * 50), (k * 300 + 220, 430)], fill=(110, 160, 120, 255))
    d.rectangle((0, 430, W, H), fill=(80, 150, 220, 255))
    for k in range(10): d.arc(((k * 140 + t * 40) % W, 470 + (k % 3) * 30, (k * 140 + t * 40) % W + 70, 490 + (k % 3) * 30), 200, 340, fill=(220, 240, 255, 255), width=3)
    return img
def a3_s1(t, dur): return toy_room(t, lambda d, t: seaplane(d, 760, 420, t, 0.5))
def a3_s2(t, dur):
    img = lake(t); d = ImageDraw.Draw(img); k = t / dur
    x = 200 + k ** 2 * 1100; y = 370 - max(0, k - 0.5) * 500
    if y > 340:
        lay = layer(); ImageDraw.Draw(lay).polygon([(x - 160, 470), (x - 360, 450), (x - 360, 490)], fill=(255, 255, 255, 140)); img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    seaplane(d, x, y, t, 0.8, "happy"); return img
def a3_s3(t, dur):
    img = sky_bg(t, 180); d = ImageDraw.Draw(img); seaplane(d, 620, 280 + 25 * math.sin(t * 1.5), t, 0.9, "happy"); return img
def a3_s4(t, dur):
    img = lake(t); d = ImageDraw.Draw(img); k = t / dur
    d.rectangle((900, 440, 1280, 470), fill=(160, 110, 70, 255))
    x = min(760, -100 + k * 1400); y = min(370, 120 + k * 400)
    seaplane(d, x, y, t, 0.8, "happy")
    if k > 0.65: kid(d, 1100, 450, t, "happy", arm_up=True, scale=0.65)
    return img

# S1 self-driving car
def s1_s1(t, dur): return toy_room(t, lambda d, t: auto_car(d, 760, 550, t, 0.6, "happy"))
def s1_s2(t, dur):
    img = topics.street(t, "green"); d = ImageDraw.Draw(img)
    auto_car(d, 640, 455, t * 3, 0.85, "happy")
    d.rounded_rectangle((820, 80, 1180, 200), 18, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=4)
    for i, lab in enumerate(["Camera: thấy đường", "Cảm biến: an toàn"]): d.text((840, 100 + i * 45), lab, font=font(FB, 26), fill=INK)
    return img
def s1_s3(t, dur):
    img = topics.street(t, "red"); d = ImageDraw.Draw(img); k = t / dur
    auto_car(d, 280, 455, t, 0.85, "wow", stop=True)
    kid(d, 640, 610 - 280 * min(1, k * 1.2), t, "happy", scale=0.7, arm_up=True); adult(d, 740, 640 - 280 * min(1, k * 1.2), t, "mom")
    return img
def s1_s4(t, dur):
    img = topics.street(t, "green"); d = ImageDraw.Draw(img)
    auto_car(d, (t / dur) * 1400 - 200, 455, t * 3, 0.85, "happy")
    return img

# S2 delivery robot
def s2_s1(t, dur): return toy_room(t, lambda d, t: delivery_bot(d, 760, 550, t, 0.8, "happy"))
def s2_s2(t, dur):
    img = sidewalk(t); d = ImageDraw.Draw(img); delivery_bot(d, 560, 540, t * 3, 1.0, "happy")
    return img
def s2_s3(t, dur):
    img = sidewalk(t * 0.2, 0); d = ImageDraw.Draw(img); k = t / dur
    delivery_bot(d, 520, 540, 0 if k > 0.3 else t, 1.0, "happy")
    d.rectangle((640, 430, 760, 560), fill=(255, 255, 255, 255)); [d.rectangle((640 + j * 0, 440 + j * 24, 760, 452 + j * 24), fill=(60, 60, 70, 255)) for j in range(5)]
    if k > 0.5: kid(d, 820, 540, t, "happy", scale=0.6)
    return img
def s2_s4(t, dur):
    img = sidewalk(0, 0); d = ImageDraw.Draw(img); k = t / dur
    delivery_bot(d, 560, 540, 0, 1.0, "happy", open_=k > 0.3)
    adult(d, 820, 560, t, "dad"); kid(d, 980, 560, t, "happy", arm_up=True, scale=0.75)
    return img

T = lambda n, sub, c1, c2: title_card(n, sub, "Từ 3 đến 10 tuổi", c1, c2)
CON, AIR, AUTO = "Phim về xe công trường · Bạn An và những chiếc xe", "Phim về máy bay và tên lửa · Bạn An và những chiếc xe", "Phim về xe tự hành · Bạn An và những chiếc xe"

FILMS = {
 "1": ("cong-truong-can-truc-thap", "Cần trục tháp Tháp Cao", CON, (220, 160, 30), (255, 215, 100), [
    (8, t1_s1, [(0, "An dựng một chiếc cần trục tháp đồ chơi, cao hơn cả các bạn xe khác."), (0.55, "Tháp Cao: Chào An! Mình đứng một chỗ, nhưng với được rất xa!")]),
    (9, t1_s2, [(0, "Ở công trường nhà cao tầng, Tháp Cao chạy xe con trên cánh tay dài."), (0.55, "Tháp Cao: Móc tấm sàn này lên nào!")]),
    (10, t1_s3, [(0, "Tháp Cao nâng tấm sàn lên cao, cao hơn cả mái nhà."), (0.6, "Rồi thả xuống thật chậm, đúng vào tầng trên cùng.")]),
    (9, t1_s4, [(0, "Nhờ Tháp Cao, tòa nhà cao thêm từng tầng mỗi ngày."), (0.55, "Tháp Cao: Mình phải đứng thật vững, mới nâng được đồ nặng.")]),
  ], ["Cần trục tháp đứng một chỗ, có cánh tay rất dài.", "Cần trục tháp dùng để xây nhà cao tầng.", "Trên công trường luôn đội mũ bảo hộ."]),
 "2": ("cong-truong-xe-cau-thung", "Xe cẩu thùng Cẩu Thùng", CON, (60, 130, 220), (130, 190, 250), [
    (8, t2_s1, [(0, "Chiếc xe cẩu thùng đồ chơi vừa có thùng chở hàng, vừa có cánh tay cẩu."), (0.55, "Cẩu Thùng: Chào An! Mình tự bốc hàng, tự chở hàng luôn!")]),
    (9, t2_s2, [(0, "Cẩu Thùng đến kho, nơi có những kiện hàng đang chờ."), (0.55, "Cẩu Thùng: Mở cánh tay ra nào!")]),
    (10, t2_s3, [(0, "Cánh tay cẩu gắp từng kiện hàng, đặt lên thùng xe."), (0.55, "Một kiện, hai kiện, ba kiện. Đầy thùng rồi!")]),
    (8, t2_s4, [(0, "Cẩu Thùng gập cánh tay lại, chở hàng đi giao."), (0.55, "Cẩu Thùng: Gập tay gọn gàng thì mới chạy trên đường được.")]),
  ], ["Xe cẩu thùng có cánh tay cẩu đặt ngay sau ca bin.", "Xe tự bốc hàng lên thùng, rồi chở đi.", "Khi chạy trên đường, cánh tay cẩu phải gập gọn."]),
 "3": ("cong-truong-can-cau-banh-lop", "Cần cẩu bánh lốp Bánh Lốp", CON, (230, 90, 60), (255, 160, 110), [
    (8, t3_s1, [(0, "Đây là cần cẩu bánh lốp đồ chơi, có cánh tay rút ra rút vào được."), (0.55, "Bánh Lốp: Chào An! Mình chạy được trên đường, đến đâu cũng cẩu được!")]),
    (9, t3_s2, [(0, "Đến công trường, Bánh Lốp dừng lại, rồi hạ bốn chân chống xuống đất."), (0.55, "Bánh Lốp: Chân chống giúp mình đứng vững, không bị nghiêng.")]),
    (10, t3_s3, [(0, "Bánh Lốp nâng cánh tay lên, rồi kéo dài ra từng đoạn."), (0.55, "Cánh tay vươn cao, đưa khối máy lên tận mái nhà.")]),
    (8, t3_s4, [(0, "Khối máy đã nằm gọn trên mái. Xong việc!"), (0.55, "Bánh Lốp: Thu tay lại, nhấc chân lên, mình đi chỗ khác làm tiếp đây.")]),
  ], ["Cần cẩu bánh lốp chạy trên đường như ô tô.", "Khi cẩu, xe hạ chân chống để đứng thật vững.", "Cánh tay cẩu rút ra rút vào được, vươn rất cao."]),
 "4": ("bau-troi-truc-thang-canh-quat", "Trực thăng Cánh Quạt", AIR, (230, 90, 70), (255, 170, 120), [
    (8, a1_s1, [(0, "An cầm chiếc trực thăng đồ chơi, cánh quạt quay tít."), (0.55, "Cánh Quạt: Chào An! Mình bay thẳng lên được, không cần đường băng!")]),
    (9, a1_s2, [(0, "Cánh Quạt mang theo thùng thuốc, bay thẳng lên trời."), (0.55, "Cánh Quạt: Có một hòn đảo nhỏ đang cần thuốc men.")]),
    (8, a1_s3, [(0, "Cánh Quạt bay qua biển rộng, cánh quạt kêu phành phạch.")]),
    (10, a1_s4, [(0, "Đến đảo, Cánh Quạt bay lơ lửng, thả thùng thuốc xuống thật nhẹ."), (0.55, "Bạn nhỏ trên đảo: Cảm ơn Cánh Quạt!")]),
  ], ["Trực thăng có cánh quạt lớn quay trên nóc.", "Trực thăng bay thẳng lên, không cần đường băng.", "Trực thăng giúp chở người và hàng đến nơi khó đi."]),
 "5": ("bau-troi-ten-lua-tia-sang", "Tên lửa Tia Sáng", AIR, (40, 40, 110), (110, 80, 180), [
    (8, a2_s1, [(0, "Chiếc tên lửa đồ chơi của An cao và sáng bóng."), (0.55, "Tia Sáng: Chào An! Mình sẽ bay lên Mặt Trăng!")]),
    (9, a2_s2, [(0, "Ba, hai, một. Phóng!"), (0.5, "Lửa và khói phụt ra, Tia Sáng lao vút lên trời.")]),
    (9, a2_s3, [(0, "Tia Sáng bay ra khỏi Trái Đất, vào vũ trụ tối đen."), (0.55, "Tia Sáng: Kia rồi, Mặt Trăng tròn và xám bạc!")]),
    (11, a2_s4, [(0, "Phi hành gia bước ra, nhảy từng bước nhẹ tâng trên Mặt Trăng."), (0.5, "Trên Mặt Trăng không có không khí, nên phải mặc đồ du hành vũ trụ.")]),
  ], ["Tên lửa đưa con người và tàu vũ trụ vào không gian.", "Mặt Trăng không có không khí để thở.", "Phi hành gia mặc đồ du hành vũ trụ để an toàn."]),
 "6": ("bau-troi-thuy-phi-co-song-bien", "Thủy phi cơ Sóng Biển", AIR, (40, 150, 200), (120, 210, 240), [
    (8, a3_s1, [(0, "Chiếc máy bay đồ chơi này có hai cái phao dưới bụng."), (0.55, "Sóng Biển: Chào An! Mình là thủy phi cơ, cất cánh ngay trên mặt nước!")]),
    (9, a3_s2, [(0, "Sóng Biển lướt trên mặt hồ, rẽ nước trắng xóa."), (0.55, "Rồi nhẹ nhàng nhấc mình lên khỏi mặt nước.")]),
    (8, a3_s3, [(0, "Sóng Biển bay qua núi xanh và những đám mây.")]),
    (9, a3_s4, [(0, "Sóng Biển hạ xuống mặt hồ, cập vào bến gỗ."), (0.6, "An: Hạ cánh trên nước, hay quá!")]),
  ], ["Thủy phi cơ có phao để nổi trên mặt nước.", "Thủy phi cơ cất cánh và hạ cánh trên sông hồ, biển.", "Mỗi loại máy bay có cách cất cánh riêng."]),
 "7": ("tu-hanh-xe-tu-lai-tu-tu", "Xe tự lái Tự Tự", AUTO, (40, 170, 160), (120, 220, 200), [
    (8, s1_s1, [(0, "Chiếc xe tự lái đồ chơi không có vô lăng, trên nóc có một mắt thần."), (0.55, "Tự Tự: Chào An! Mình tự lái, không cần tài xế!")]),
    (9, s1_s2, [(0, "Tự Tự dùng camera và cảm biến để nhìn đường, nhìn xe xung quanh."), (0.55, "Tự Tự: Đường thông thoáng, mình đi tiếp nhé.")]),
    (10, s1_s3, [(0, "Đèn đỏ bật lên. Tự Tự dừng lại trước vạch."), (0.5, "Mẹ và An đi qua đường. Tự Tự chờ đến khi mọi người qua hết.")]),
    (8, s1_s4, [(0, "Đèn xanh, Tự Tự lăn bánh êm ru."), (0.55, "Tự Tự: Dù là xe tự lái, mình vẫn luôn tuân thủ luật giao thông.")]),
  ], ["Xe tự lái dùng camera và cảm biến để nhìn đường.", "Xe tự dừng khi gặp đèn đỏ và người đi bộ.", "Đi đường vẫn phải quan sát kỹ, kể cả với xe tự lái."]),
 "8": ("tu-hanh-robot-giao-hang", "Robot giao hàng Hộp Nhỏ", AUTO, (240, 120, 60), (255, 190, 120), [
    (8, s2_s1, [(0, "Hộp Nhỏ là chú robot giao hàng đồ chơi, có sáu bánh xe và một lá cờ."), (0.55, "Hộp Nhỏ: Chào An! Mình mang quà đến tận cửa nhà!")]),
    (8, s2_s2, [(0, "Hộp Nhỏ tự chạy trên vỉa hè, tránh người đi bộ và cây cối.")]),
    (9, s2_s3, [(0, "Đến chỗ qua đường, Hộp Nhỏ dừng lại chờ."), (0.55, "Hộp Nhỏ: Chờ đèn, nhìn kỹ, rồi mới đi.")]),
    (9, s2_s4, [(0, "Đến nhà An, nắp hộp mở ra. Bên trong là món quà sinh nhật!"), (0.55, "An: Cảm ơn Hộp Nhỏ!")]),
  ], ["Robot giao hàng tự chạy trên vỉa hè.", "Robot biết dừng lại, nhường đường cho người đi bộ.", "Không leo trèo hay nghịch robot đang làm việc."]),
}

name_speak({"Tháp Cao": (0.9, 1.05), "Cẩu Thùng": (1.0, 1.0), "Bánh Lốp": (0.85, 1.05), "Cánh Quạt": (1.05, 0.98), "Tia Sáng": (1.12, 1.0),
            "Sóng Biển": (1.08, 1.02), "Tự Tự": (1.1, 1.0), "Hộp Nhỏ": (1.2, 1.0), "Bạn nhỏ trên đảo": (1.2, 1.0)})

def build(k):
    name, title, sub, c1, c2, body, pts = FILMS[k]
    scenes = [(6, T(title, sub, c1, c2), [])] + body + [(13, lesson_card(pts, c1, c2), [])]
    return name, title, scenes, pts

def bg(seed):
    def f(total):
        path = f"/tmp/sbg_{seed}.wav"; music(path, total, seed, beat=0.34); return voice.read_wav(path) * 0.85
    return f

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for k in FILMS:
            name, title, scenes, _ = build(k); tiles = []
            for dur, fn, subs in scenes[1:-1]:
                for fr in (0.3, 0.85):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/sky{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        name, title, scenes, p = build(k)
        extra = {0: f"{title}.", len(scenes) - 1: f"Điều cần nhớ. Một. {p[0]} Hai. {p[1]} Ba. {p[2]}"}
        voice.render_voiced(name, scenes, sys.argv[1], subtitle, bg(int(k) * 29), extra)
