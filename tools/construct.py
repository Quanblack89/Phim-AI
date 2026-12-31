import math, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import kids, voice
from toys import wheel, face, site, toy_room, excavator, layer

def rot(cx, cy, x, y, a):
    c, s = math.cos(a), math.sin(a); return (cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c)

def dump_truck(d, x, y, t, s=1.0, mood="happy", tilt=0.0, load=True, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rectangle(S(-190, -60, 190, -35), fill=(70, 70, 80, 255))
    a = -math.radians(40) * tilt; px, py = x - 180 * s, y - 60 * s
    bed = [rot(px, py, x + bx * s, y + by * s, a) for bx, by in [(-180, -60), (70, -60), (90, -170), (-190, -170)]]
    if load:
        top = [rot(px, py, x + bx * s, y + by * s, a) for bx, by in [(-170, -165), (60, -165), (-50, -215)]]
        d.polygon(top, fill=(160, 110, 60, 255))
    d.polygon(bed, fill=(245, 150, 40, 255), outline=INK)
    d.rounded_rectangle(S(90, -170, 200, -50), 16, fill=(250, 190, 50, 255), outline=INK, width=3)
    d.rounded_rectangle(S(110, -155, 185, -110), 10, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 150 * s, y - 80 * s, t, 0.7 * s, mood, look)
    if tilt > 0.6 and load is False:
        for k in range(6):
            p = (t * 1.5 + k / 6) % 1; d.ellipse((px - 30 * s - p * 40 * s - 12, py + p * 60 * s - 12, px - 30 * s - p * 40 * s + 12, py + p * 60 * s + 12), fill=(160, 110, 60, 255))
    for wx in (-130, -60, 140): wheel(d, x + wx * s, y - 25 * s, 30 * s, t)

def roller(d, x, y, t, s=1.0, mood="happy", look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-160, -130, 60, -60), 14, fill=(250, 200, 40, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-130, -230, -10, -130), 14, fill=(250, 210, 60, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-115, -215, -25, -165), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    d.rectangle(S(40, -120, 90, -100), fill=(70, 70, 80, 255))
    r = 70 * s; cx, cy = x + 130 * s, y - r
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 155, 165, 255), outline=INK, width=4)
    for k in range(6):
        a = t * 3 + k * math.pi / 3; d.line((cx + r * 0.3 * math.cos(a), cy + r * 0.3 * math.sin(a), cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a)), fill=(110, 115, 125, 255), width=4)
    face(d, x - 50 * s, y - 95 * s, t, 0.7 * s, mood, look)
    wheel(d, x - 110 * s, y - 40 * s, 40 * s, t)

def crane(d, x, y, t, s=1.0, mood="happy", hook=0.5, carry=True, swing=0.0, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-170, -90, 170, -30), 12, fill=(230, 70, 60, 255), outline=INK, width=3)
    d.rounded_rectangle(S(90, -160, 190, -60), 14, fill=(240, 90, 70, 255), outline=INK, width=3)
    d.rounded_rectangle(S(108, -145, 175, -105), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 140 * s, y - 75 * s, t, 0.6 * s, mood, look)
    for wx in (-120, -40, 120): wheel(d, x + wx * s, y - 25 * s, 26 * s, t)
    bx, by = x - 60 * s, y - 90 * s; tx, ty = bx, by - 330 * s
    d.line((bx - 18 * s, by, tx - 18 * s, ty), fill=(250, 200, 40, 255), width=int(8 * s)); d.line((bx + 18 * s, by, tx + 18 * s, ty), fill=(250, 200, 40, 255), width=int(8 * s))
    for k in range(10):
        y1 = by - k * 33 * s; d.line((bx - 18 * s, y1, bx + 18 * s, y1 - 33 * s), fill=(250, 200, 40, 255), width=int(4 * s))
    ex = tx + (380 + 40 * swing) * s
    d.line((tx - 100 * s, ty, ex, ty), fill=(250, 200, 40, 255), width=int(14 * s))
    d.rectangle((tx - 130 * s, ty - 10 * s, tx - 80 * s, ty + 30 * s), fill=(90, 90, 100, 255))
    hx = tx + (260 + 40 * swing) * s; hy = ty + (60 + 230 * hook) * s
    d.line((hx, ty, hx, hy), fill=INK, width=3)
    d.arc((hx - 12 * s, hy - 4 * s, hx + 12 * s, hy + 20 * s), 0, 200, fill=INK, width=4)
    if carry:
        d.line((hx, hy + 10 * s, hx - 70 * s, hy + 50 * s), fill=INK, width=2); d.line((hx, hy + 10 * s, hx + 70 * s, hy + 50 * s), fill=INK, width=2)
        d.rectangle((hx - 110 * s, hy + 50 * s, hx + 110 * s, hy + 75 * s), fill=(200, 110, 70, 255), outline=INK, width=2)
    return hx, hy

def mixer(d, x, y, t, s=1.0, mood="happy", pour=False, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rectangle(S(-200, -60, 190, -35), fill=(70, 70, 80, 255))
    cx, cy = x - 50 * s, y - 125 * s
    d.ellipse((cx - 140 * s, cy - 65 * s, cx + 140 * s, cy + 65 * s), fill=(110, 170, 230, 255), outline=INK, width=3)
    for k in range(5):
        off = ((t * 60 + k * 56) % 280) - 140
        d.arc((cx + off * s - 40 * s, cy - 62 * s, cx + off * s + 40 * s, cy + 62 * s), 300, 60, fill=(255, 255, 255, 255), width=int(6 * s))
    d.polygon([(cx - 140 * s, cy), (cx - 185 * s, cy - 30 * s), (cx - 185 * s, cy + 20 * s)], fill=(90, 140, 200, 255), outline=INK)
    d.rounded_rectangle(S(100, -170, 200, -50), 16, fill=(240, 240, 245, 255), outline=INK, width=3)
    d.rounded_rectangle(S(115, -155, 185, -110), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 150 * s, y - 80 * s, t, 0.65 * s, mood, look)
    if pour:
        d.line((cx - 185 * s, cy - 5 * s, cx - 260 * s, cy + 70 * s), fill=(150, 150, 160, 255), width=int(18 * s))
        for k in range(5):
            p = (t * 2 + k / 5) % 1; d.ellipse((cx - 265 * s - 12, cy + 70 * s + p * 70 * s - 12, cx - 265 * s + 12, cy + 70 * s + p * 70 * s + 12), fill=(140, 140, 150, 255))
    for wx in (-150, -80, 140): wheel(d, x + wx * s, y - 25 * s, 30 * s, t)

def bulldozer(d, x, y, t, s=1.0, mood="happy", blade=0.0, pile=0.0, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-160, -55, 120, 0), 26, fill=(60, 60, 70, 255))
    for k in range(7): d.ellipse(S(-145 + k * 40, -44, -115 + k * 40, -14), fill=(120, 120, 130, 255))
    d.rounded_rectangle(S(-140, -140, 100, -55), 14, fill=(250, 170, 30, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-110, -230, 10, -140), 14, fill=(250, 180, 40, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-95, -215, -5, -165), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x + 30 * s, y - 100 * s, t, 0.7 * s, mood, look)
    d.line((x + 100 * s, y - 80 * s, x + 170 * s, y - 60 * s - blade * 30 * s), fill=(60, 60, 70, 255), width=int(10 * s))
    by = y - blade * 30 * s
    d.polygon([(x + 165 * s, by - 120 * s), (x + 195 * s, by - 110 * s), (x + 195 * s, by), (x + 165 * s, by - 10 * s)], fill=(240, 160, 30, 255), outline=INK)
    if pile > 0:
        d.polygon([(x + 195 * s, y), (x + (195 + 160 * pile) * s, y), (x + 200 * s, y - 100 * pile * s)], fill=(160, 110, 60, 255))

def name_speak(names_voices):
    for n, v in names_voices.items():
        voice.VOICES[n] = v; kids.SPEAKERS.setdefault(n, (210, 110, 30, 255))

# ---------- scenes ----------
def ground_site(t, flat=False):
    img = site(t); d = ImageDraw.Draw(img)
    if not flat:
        for k in range(4): d.ellipse((150 + k * 230, 480, 300 + k * 230, 530), fill=(170, 125, 75, 255))
    return img, d

# C1: Xe ben
def c1_s1(t, dur): return toy_room(t, lambda d, t: dump_truck(d, 760, 550, t, 0.65, "happy"))
def c1_s2(t, dur):
    img, d = ground_site(t)
    excavator(d, 330, 560, t, 0.8, "happy", arm=0.5 + 0.5 * math.sin(t * 2), load=math.sin(t * 2) > 0)
    dump_truck(d, 820, 570, 0, 0.9, "happy", load=t > dur * 0.4); return img
def c1_s3(t, dur):
    img = kids.park(t); d = ImageDraw.Draw(img)
    d.rectangle((0, 440, W, 560), fill=(90, 90, 100, 255))
    dump_truck(d, (t / dur) * 1500 - 250, 560, t * 3, 0.9, "happy"); return img
def c1_s4(t, dur):
    img, d = ground_site(t, flat=True)
    k = t / dur; tilt = min(1, k * 2.2)
    if k > 0.4: d.polygon([(380, 560), (620, 560), (500, 560 - 120 * min(1, (k - 0.4) * 2.5))], fill=(160, 110, 60, 255))
    dump_truck(d, 760, 570, t, 0.9, "happy", tilt=tilt, load=k < 0.45); return img

# C2: Xe lu
def road_site(t, done):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img)
    d.rectangle((0, 450, W, H), fill=(190, 150, 100, 255))
    d.rectangle((0, 470, W, 570), fill=(120, 110, 100, 255))
    for k in range(60): d.ellipse(((k * 47) % W, 480 + (k * 31) % 80, (k * 47) % W + 12, 488 + (k * 31) % 80), fill=(90, 85, 80, 255))
    d.rectangle((0, 470, done, 570), fill=(55, 55, 62, 255))
    return img, d

def c2_s1(t, dur): return toy_room(t, lambda d, t: roller(d, 760, 545, t, 0.6, "happy"))
def c2_s2(t, dur):
    img, d = road_site(t, 0); roller(d, 640, 560, t * 0.5, 0.9, "wow"); return img
def c2_s3(t, dur):
    x = 100 + (t / dur) * 1000
    img, d = road_site(t, x + 60); roller(d, x - 50, 560, t * 2, 0.9, "happy"); return img
def c2_s4(t, dur):
    img, d = road_site(t, W)
    for k in range(10): d.rectangle((k * 140 + 30, 515, k * 140 + 100, 525), fill=(250, 250, 250, 255))
    roller(d, 260, 560, t, 0.8, "happy"); kid(d, 820, 600, t, "happy", arm_up=True, scale=0.8); kid(d, 960, 600, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True, scale=0.8)
    return img

# C3: Cần cẩu
def c3_s1(t, dur): return toy_room(t, lambda d, t: crane(d, 760, 550, t, 0.5, "happy", hook=0.3 + 0.2 * math.sin(t * 2)))
def floors(d, n):
    for k in range(n):
        d.rectangle((560, 470 - (k + 1) * 70, 800, 470 - k * 70), fill=(235, 215, 185, 255), outline=INK, width=3)
        for wx in (585, 655, 725): d.rectangle((wx, 470 - (k + 1) * 70 + 15, wx + 50, 470 - (k + 1) * 70 + 50), fill=(170, 210, 240, 255))
def c3_s2(t, dur):
    img, d = ground_site(t, flat=True); floors(d, 1)
    k = t / dur; crane(d, 420, 560, t * 0.3, 0.9, "happy", hook=max(0.0, 0.9 - k * 1.3)); return img
def c3_s3(t, dur):
    img, d = ground_site(t, flat=True); k = t / dur
    floors(d, 2 if k < 0.7 else 3)
    crane(d, 420, 560, t * 0.3, 0.9, "happy", hook=0.15 + 0.35 * max(0, k - 0.4), swing=0.6 + 0.4 * math.sin(k * 3), carry=k < 0.7); return img
def c3_s4(t, dur):
    img, d = ground_site(t, flat=True); floors(d, 4)
    crane(d, 380, 560, t * 0.3, 0.85, "happy", hook=0.2, carry=False)
    kid(d, 1000, 580, t, "happy", scale=0.7, arm_up=True); d.chord((962, 398, 1038, 440), 180, 360, fill=(255, 210, 40, 255))
    return img

# C4: Xe trộn bê tông
def c4_s1(t, dur): return toy_room(t, lambda d, t: mixer(d, 780, 550, t, 0.6, "happy"))
def c4_s2(t, dur):
    img = kids.park(t); d = ImageDraw.Draw(img); d.rectangle((0, 440, W, 560), fill=(90, 90, 100, 255))
    mixer(d, 640, 560, t * 3, 0.9, "happy"); return img
def c4_s3(t, dur):
    img, d = ground_site(t, flat=True); k = t / dur
    d.rectangle((120, 470, 470, 560), fill=(110, 90, 70, 255), outline=INK, width=3)
    d.rectangle((126, 556 - 85 * min(1, k * 1.3), 464, 556), fill=(160, 160, 170, 255))
    mixer(d, 860, 570, t, 0.9, "happy", pour=k < 0.85); return img
def c4_s4(t, dur):
    img, d = ground_site(t, flat=True)
    d.rectangle((120, 470, 470, 560), fill=(170, 170, 180, 255), outline=INK, width=3)
    for k in range(5): d.rectangle((140 + k * 70, 300, 160 + k * 70, 470), fill=(170, 170, 180, 255), outline=INK, width=2)
    mixer(d, 860, 570, t, 0.9, "happy"); return img

# C5: Xe ủi
def c5_s1(t, dur): return toy_room(t, lambda d, t: bulldozer(d, 720, 545, t, 0.6, "happy"))
def c5_s2(t, dur):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 470, W, H), fill=(190, 150, 100, 255))
    for k in range(5): d.polygon([(500 + k * 150, 470), (640 + k * 150, 470), (570 + k * 150, 380 - (k % 2) * 40)], fill=(160, 115, 70, 255))
    for k in range(4): d.ellipse((560 + k * 170, 440, 610 + k * 170, 475), fill=(140, 140, 150, 255))
    bulldozer(d, 260, 560, t, 0.9, "wow"); return img
def c5_s3(t, dur):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 470, W, H), fill=(190, 150, 100, 255))
    k = t / dur; x = 150 + k * 700
    for j in range(5):
        px = 500 + j * 150
        if px > x + 230: d.polygon([(px, 470), (px + 140, 470), (px + 70, 380 - (j % 2) * 40)], fill=(160, 115, 70, 255))
    bulldozer(d, x, 560, t * 2, 0.9, "happy", blade=0.0, pile=min(1.3, 0.3 + k * 1.2)); return img
def c5_s4(t, dur):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 470, W, H), fill=(200, 165, 115, 255))
    d.polygon([(1050, 470), (1280, 470), (1280, 330)], fill=(160, 115, 70, 255))
    bulldozer(d, 400, 560, t, 0.9, "happy", blade=0.6 + 0.2 * math.sin(t * 2)); return img

# C6: Cả đội
def team_site(t, stage):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 470, W, H), fill=(190, 150, 100, 255))
    hx = 820
    if stage >= 2: d.rectangle((hx - 10, 450, hx + 330, 480), fill=(170, 170, 180, 255), outline=INK, width=2)
    if stage >= 3:
        for k in range(3): d.rectangle((hx, 450 - (k + 1) * 70, hx + 320, 450 - k * 70), fill=(240, 220, 190, 255), outline=INK, width=3)
    if stage >= 4:
        d.polygon([(hx - 30, 240), (hx + 160, 150), (hx + 350, 240)], fill=(200, 80, 60, 255), outline=INK)
        for k in range(3):
            for wx in (hx + 30, hx + 130, hx + 230): d.rectangle((wx, 450 - (k + 1) * 70 + 15, wx + 55, 450 - (k + 1) * 70 + 50), fill=(170, 210, 240, 255))
    if stage >= 5: d.rectangle((0, 560, W, 620), fill=(55, 55, 62, 255))
    return img, d

def c6_s1(t, dur):
    img, d = team_site(t, 0)
    bulldozer(d, 250, 560, t, 0.7, "happy", blade=0.2, pile=0.6); excavator(d, 620, 560, t, 0.7, "happy", arm=0.5 + 0.5 * math.sin(t * 2), load=math.sin(t * 2) > 0)
    return img
def c6_s2(t, dur):
    img, d = team_site(t, 1 if t < dur * 0.6 else 2)
    dump_truck(d, 250, 570, t, 0.7, "happy", tilt=0, load=True); mixer(d, 620, 570, t, 0.7, "happy", pour=t < dur * 0.6)
    return img
def c6_s3(t, dur):
    img, d = team_site(t, 2 if t < dur * 0.5 else 3)
    crane(d, 450, 570, t * 0.3, 0.8, "happy", hook=0.3 + 0.3 * math.sin(t), carry=t < dur * 0.5)
    return img
def c6_s4(t, dur):
    img, d = team_site(t, 4 if t < dur * 0.5 else 5)
    roller(d, 150 + (t / dur) * 500, 600, t * 2, 0.6, "happy")
    return img
def c6_s5(t, dur):
    img, d = team_site(t, 5)
    for i, fn in enumerate([lambda x: bulldozer(d, x, 540, t, 0.55, "happy"), lambda x: dump_truck(d, x, 550, t, 0.55, "happy"), lambda x: mixer(d, x, 550, t, 0.55, "happy"), lambda x: roller(d, x, 545, t, 0.55, "happy")]):
        fn(130 + i * 205)
    kid(d, 1180, 580, t, "happy", arm_up=True, scale=0.7)
    return img

TITLE = lambda n, c1, c2: title_card(n, "Phim về xe công trường · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", c1, c2)
FILMS = {
 "1": ("cong-truong-xe-ben-ben-ben", [
    (6, TITLE("Xe ben Ben Ben", (240, 140, 40), (255, 200, 110)), []),
    (8, c1_s1, [(0, "An có thêm một chiếc xe ben đồ chơi, thùng xe nâng lên hạ xuống được."), (0.55, "Ben Ben: Chào An! Mình chở đất đá giỏi lắm!")]),
    (9, c1_s2, [(0, "Ở công trường, máy xúc đổ từng gàu đất vào thùng xe."), (0.5, "Ben Ben: Đầy thùng rồi! Mình lên đường đây.")]),
    (8, c1_s3, [(0, "Ben Ben chạy chậm và cẩn thận, để đất không rơi xuống đường.")]),
    (9, c1_s4, [(0, "Đến nơi, Ben Ben nâng thùng lên thật cao."), (0.5, "Ào một cái, đất đổ xuống thành một đống lớn!")]),
    (13, lesson_card(["Xe ben chở đất, đá, cát trên thùng xe lớn.", "Thùng xe nâng lên để đổ hàng xuống.", "Không đứng gần xe ben khi xe đang đổ hàng."], (240, 140, 40), (255, 200, 110)), []),
 ], "Xe ben Ben Ben", ["Xe ben chở đất, đá, cát trên thùng xe lớn.", "Thùng xe nâng lên để đổ hàng xuống.", "Không đứng gần xe ben khi xe đang đổ hàng."]),
 "2": ("cong-truong-xe-lu-lu-lu", [
    (6, TITLE("Xe lu Lu Lu", (230, 180, 30), (255, 225, 110)), []),
    (8, c2_s1, [(0, "Chiếc xe lu đồ chơi có một cái trống thép to tròn ở phía trước."), (0.55, "Lu Lu: Chào An! Mình nặng lắm, nhưng hiền lắm!")]),
    (8, c2_s2, [(0, "Con đường mới còn đầy đá sỏi, gồ ghề."), (0.5, "Lu Lu: Để mình lăn cho phẳng nhé!")]),
    (10, c2_s3, [(0, "Lu Lu lăn chậm rãi, ầm ầm, ầm ầm."), (0.5, "Đi tới đâu, mặt đường phẳng lì tới đó.")]),
    (9, c2_s4, [(0, "Con đường mới đã xong, phẳng và đẹp."), (0.5, "Các bạn: Cảm ơn Lu Lu!")]),
    (13, lesson_card(["Xe lu có trống thép to và rất nặng.", "Xe lu lăn chậm để nén chặt, làm phẳng mặt đường.", "Nhờ xe lu, con đường mới êm và bền."], (230, 180, 30), (255, 225, 110)), []),
 ], "Xe lu Lu Lu", ["Xe lu có trống thép to và rất nặng.", "Xe lu lăn chậm để nén chặt, làm phẳng mặt đường.", "Nhờ xe lu, con đường mới êm và bền."]),
 "3": ("cong-truong-can-cau-cau-cao", [
    (6, TITLE("Cần cẩu Cẩu Cao", (220, 70, 60), (255, 150, 110)), []),
    (8, c3_s1, [(0, "An dựng chiếc cần cẩu đồ chơi lên, cánh tay vươn cao lắm."), (0.55, "Cẩu Cao: Chào An! Mình nâng được những thứ rất nặng!")]),
    (9, c3_s2, [(0, "Ngôi nhà mới đang được xây. Cẩu Cao thả móc xuống thấp."), (0.55, "Cẩu Cao: Móc chắc rồi, nâng lên nào!")]),
    (10, c3_s3, [(0, "Cẩu Cao nhấc tấm dầm lên cao, xoay nhẹ cánh tay."), (0.6, "Rồi đặt nhẹ nhàng lên tầng trên cùng.")]),
    (9, c3_s4, [(0, "Từng tầng, từng tầng, ngôi nhà cao dần lên."), (0.5, "Cẩu Cao: Nhớ nhé, không bao giờ đứng dưới vật đang được cẩu!")]),
    (13, lesson_card(["Cần cẩu nâng vật nặng lên rất cao.", "Cần cẩu giúp xây nhà cao tầng, cầu và tòa nhà.", "Không đứng dưới vật đang được cẩu."], (220, 70, 60), (255, 150, 110)), []),
 ], "Cần cẩu Cẩu Cao", ["Cần cẩu nâng vật nặng lên rất cao.", "Cần cẩu giúp xây nhà cao tầng, cầu và tòa nhà.", "Không đứng dưới vật đang được cẩu."]),
 "4": ("cong-truong-xe-tron-be-tong", [
    (6, TITLE("Xe trộn Trộn Trộn", (70, 140, 220), (140, 200, 250)), []),
    (8, c4_s1, [(0, "Chiếc xe trộn bê tông đồ chơi có cái bồn tròn quay vòng vòng."), (0.55, "Trộn Trộn: Chào An! Bồn của mình lúc nào cũng quay!")]),
    (8, c4_s2, [(0, "Trên đường đi, bồn xe vẫn quay đều."), (0.5, "Trộn Trộn: Quay liên tục để bê tông không bị đông cứng đấy.")]),
    (10, c4_s3, [(0, "Đến công trường, Trộn Trộn đổ bê tông vào khuôn móng nhà."), (0.55, "Bê tông chảy ra, xám xịt và mềm dẻo.")]),
    (9, c4_s4, [(0, "Bê tông khô lại, cứng như đá."), (0.5, "Trộn Trộn: Móng nhà và cột nhà vững chắc rồi!")]),
    (13, lesson_card(["Xe trộn bê tông có bồn quay liên tục.", "Bồn quay để bê tông không bị đông cứng trên đường.", "Bê tông khô lại rất cứng, làm móng và cột nhà."], (70, 140, 220), (140, 200, 250)), []),
 ], "Xe trộn Trộn Trộn", ["Xe trộn bê tông có bồn quay liên tục.", "Bồn quay để bê tông không bị đông cứng trên đường.", "Bê tông khô lại rất cứng, làm móng và cột nhà."]),
 "5": ("cong-truong-xe-ui-ui-ui", [
    (6, TITLE("Xe ủi Ủi Ủi", (240, 160, 30), (255, 210, 100)), []),
    (8, c5_s1, [(0, "Chiếc xe ủi đồ chơi có một lưỡi ủi to ở phía trước."), (0.55, "Ủi Ủi: Chào An! Mình đẩy được cả đống đất đấy!")]),
    (8, c5_s2, [(0, "Khu đất mới đầy những ụ đất và đá lởm chởm."), (0.5, "Ủi Ủi: Việc này để mình lo!")]),
    (10, c5_s3, [(0, "Ủi Ủi hạ lưỡi xuống, đẩy đất về phía trước."), (0.5, "Ụ đất này, ụ đất kia, đều được gạt sang một bên.")]),
    (9, c5_s4, [(0, "Khu đất đã phẳng phiu, sẵn sàng để xây nhà."), (0.5, "Ủi Ủi: Giờ các bạn khác có thể bắt đầu làm việc rồi!")]),
    (13, lesson_card(["Xe ủi có lưỡi ủi to ở phía trước.", "Xe ủi đẩy đất đá, san phẳng mặt bằng.", "Xe ủi đi bằng bánh xích, đi được trên đất gồ ghề."], (240, 160, 30), (255, 210, 100)), []),
 ], "Xe ủi Ủi Ủi", ["Xe ủi có lưỡi ủi to ở phía trước.", "Xe ủi đẩy đất đá, san phẳng mặt bằng.", "Xe ủi đi bằng bánh xích, đi được trên đất gồ ghề."]),
 "6": ("cong-truong-ca-doi-xay-nha", [
    (6, TITLE("Cả đội cùng xây nhà", (200, 120, 50), (250, 190, 110)), []),
    (9, c6_s1, [(0, "Hôm nay cả đội xe công trường cùng nhau xây một ngôi nhà."), (0.5, "Ủi Ủi san phẳng đất, Vàng Vàng đào móng.")]),
    (9, c6_s2, [(0, "Ben Ben chở đất đi chỗ khác."), (0.5, "Trộn Trộn đổ bê tông làm móng nhà thật chắc.")]),
    (9, c6_s3, [(0, "Cẩu Cao nhấc từng tấm dầm, xây từng tầng nhà.")]),
    (9, c6_s4, [(0, "Mái nhà đỏ được lợp xong."), (0.5, "Lu Lu lăn phẳng con đường dẫn vào nhà.")]),
    (9, c6_s5, [(0, "Ngôi nhà mới thật đẹp!"), (0.5, "An: Mỗi xe một việc, cùng nhau làm thì việc gì cũng xong!")]),
    (13, lesson_card(["Mỗi xe công trường làm một việc riêng.", "Cùng nhau làm việc thì xây được cả ngôi nhà.", "Trẻ em không vào công trường, chỉ xem từ xa."], (200, 120, 50), (250, 190, 110)), []),
 ], "Cả đội cùng xây nhà", ["Mỗi xe công trường làm một việc riêng.", "Cùng nhau làm việc thì xây được cả ngôi nhà.", "Trẻ em không vào công trường, chỉ xem từ xa."]),
}

def bg(seed):
    def f(total):
        path = f"/tmp/cbg_{seed}.wav"; music(path, total, seed, beat=0.32); return voice.read_wav(path) * 0.85
    return f

name_speak({"Ben Ben": (0.9, 1.0), "Lu Lu": (0.82, 1.08), "Cẩu Cao": (0.95, 1.05), "Trộn Trộn": (1.08, 1.0), "Ủi Ủi": (0.86, 1.0), "Các bạn": (1.2, 1.0)})

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for k, (name, scenes, _, _) in FILMS.items():
            tiles = []
            for dur, fn, subs in scenes[1:-1]:
                for fr in (0.3, 0.85):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/con{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        name, scenes, title, p = FILMS[k]
        extra = {0: f"{title}. Phim về xe công trường.", len(scenes) - 1: f"Điều cần nhớ. Một. {p[0]} Hai. {p[1]} Ba. {p[2]}"}
        voice.render_voiced(name, scenes, sys.argv[1], subtitle, bg(int(k) * 23), extra)
