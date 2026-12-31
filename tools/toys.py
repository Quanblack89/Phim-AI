import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import voice

def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def wheel(d, x, y, r, t, spin=1.0):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 40, 50, 255))
    d.ellipse((x - r * 0.55, y - r * 0.55, x + r * 0.55, y + r * 0.55), fill=(200, 200, 210, 255))
    for k in range(4):
        a = t * spin * 6 + k * math.pi / 2
        d.line((x, y, x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a)), fill=(120, 120, 130, 255), width=3)

def face(d, x, y, t, s=1.0, mood="happy", look=0):
    blink = (t % 3.4) < 0.15
    for dx in (-22, 22):
        cx = x + dx * s
        d.ellipse((cx - 16 * s, y - 16 * s, cx + 16 * s, y + 16 * s), fill=(255, 255, 255, 255), outline=INK, width=3)
        if blink: d.line((cx - 10 * s, y, cx + 10 * s, y), fill=INK, width=4)
        else: d.ellipse((cx - 7 * s + look, y - 7 * s, cx + 7 * s + look, y + 7 * s), fill=INK)
    if mood == "happy": d.arc((x - 20 * s, y + 6 * s, x + 20 * s, y + 34 * s), 20, 160, fill=INK, width=4)
    elif mood == "wow": d.ellipse((x - 8 * s, y + 14 * s, x + 8 * s, y + 30 * s), fill=INK)
    else: d.line((x - 12 * s, y + 22 * s, x + 12 * s, y + 22 * s), fill=INK, width=4)

def siren(d, x, y, t, c1, c2):
    on = int(t * 6) % 2 == 0
    d.rounded_rectangle((x - 30, y - 22, x, y), 6, fill=(c1 if on else lerp(c1, (60, 60, 60), 0.6)) + (255,))
    d.rounded_rectangle((x, y - 22, x + 30, y), 6, fill=(c2 if not on else lerp(c2, (60, 60, 60), 0.6)) + (255,))

# ---- vehicles (side view facing right; (x, y) = ground point under middle) ----
def fire_truck(d, x, y, t, s=1.0, mood="happy", spray=0.0, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-170, -130, 90, -30), 14, fill=(225, 50, 45, 255), outline=INK, width=3)
    d.rounded_rectangle(S(90, -170, 200, -30), 18, fill=(235, 60, 50, 255), outline=INK, width=3)
    d.rounded_rectangle(S(110, -155, 185, -105), 10, fill=(190, 230, 255, 255), outline=INK, width=2)
    d.rectangle(S(-160, -160, 70, -145), fill=(210, 210, 220, 255))
    for k in range(9): d.line((x + (-150 + k * 25) * s, y - 160 * s, x + (-150 + k * 25) * s, y - 145 * s), fill=(150, 150, 160, 255), width=3)
    d.rectangle(S(-150, -100, -40, -60), fill=(255, 220, 80, 255))
    siren(d, x + 145 * s, y - 170 * s, t, (255, 60, 60), (70, 140, 255))
    face(d, x + 160 * s, y - 75 * s, t, 0.8 * s, mood, look)
    if spray > 0:
        for k in range(10):
            p = (t * 2 + k / 10) % 1
            px = x + 70 * s + p * 420 * spray * s; py = y - 160 * s - math.sin(p * math.pi) * 120 * s + p * 40
            d.ellipse((px - 8, py - 8, px + 8, py + 8), fill=(120, 190, 255, 230))
    for wx in (-120, 0, 150): wheel(d, x + wx * s, y - 20 * s, 30 * s, t)

def excavator(d, x, y, t, s=1.0, mood="happy", arm=0.0, load=False, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-150, -50, 150, 0), 25, fill=(60, 60, 70, 255))
    for k in range(7): d.ellipse(S(-135 + k * 42, -40, -105 + k * 42, -10), fill=(120, 120, 130, 255))
    d.rounded_rectangle(S(-130, -150, 60, -50), 16, fill=(250, 190, 40, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-20, -230, 70, -145), 14, fill=(250, 200, 50, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-5, -215, 55, -170), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    face(d, x - 50 * s, y - 105 * s, t, 0.8 * s, mood, look)
    a1 = math.radians(40 - 50 * arm); bx, by = x + 60 * s, y - 130 * s
    ex, ey = bx + 150 * s * math.cos(a1), by - 150 * s * math.sin(a1)
    d.line((bx, by, ex, ey), fill=(240, 180, 30, 255), width=int(26 * s))
    a2 = a1 - math.radians(110 - 40 * arm)
    fx, fy = ex + 120 * s * math.cos(a2), ey - 120 * s * math.sin(a2)
    d.line((ex, ey, fx, fy), fill=(230, 170, 30, 255), width=int(20 * s))
    d.polygon([(fx - 30 * s, fy - 10 * s), (fx + 40 * s, fy - 10 * s), (fx + 25 * s, fy + 45 * s), (fx - 20 * s, fy + 40 * s)], fill=(90, 90, 100, 255), outline=INK)
    if load: d.ellipse((fx - 30 * s, fy - 30 * s, fx + 40 * s, fy + 5 * s), fill=(150, 100, 60, 255))

def bus(d, x, y, t, s=1.0, mood="happy", riders=0, look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-230, -200, 230, -30), 26, fill=(60, 180, 110, 255), outline=INK, width=3)
    d.rectangle(S(-230, -80, 230, -66), fill=(255, 255, 255, 255))
    for k in range(5):
        wx = -205 + k * 75
        d.rounded_rectangle(S(wx, -180, wx + 60, -120), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
        if k < riders:
            cx = x + (wx + 30) * s; d.ellipse((cx - 16 * s, y - 165 * s, cx + 16 * s, y - 133 * s), fill=SKIN); d.chord((cx - 17 * s, y - 168 * s, cx + 17 * s, y - 145 * s), 180, 360, fill=(40, 30, 30, 255))
    d.rounded_rectangle(S(170, -180, 220, -60), 8, fill=(170, 210, 240, 255), outline=INK, width=2)
    face(d, x + 120 * s, y - 105 * s, t, 0.75 * s, mood, look)
    for wx in (-140, 140): wheel(d, x + wx * s, y - 20 * s, 32 * s, t)

def train(d, x, y, t, s=1.0, mood="happy", cars=3, look=0, smoke=True):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    cols = [(70, 140, 230), (250, 190, 50), (150, 90, 210), (80, 190, 120)]
    for k in range(cars):
        cx = -270 - k * 190
        d.rounded_rectangle(S(cx - 80, -120, cx + 80, -30), 12, fill=cols[k % 4] + (255,), outline=INK, width=3)
        d.line((x + (cx + 80) * s, y - 50 * s, x + (cx + 110) * s, y - 50 * s), fill=INK, width=5)
        for wx in (-45, 45): wheel(d, x + (cx + wx) * s, y - 20 * s, 22 * s, t)
    d.rounded_rectangle(S(-160, -110, 90, -30), 14, fill=(230, 60, 60, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-170, -200, -50, -100), 12, fill=(240, 70, 70, 255), outline=INK, width=3)
    d.rounded_rectangle(S(-150, -185, -70, -135), 8, fill=(190, 230, 255, 255), outline=INK, width=2)
    d.rectangle(S(30, -170, 65, -110), fill=(60, 60, 70, 255)); d.rectangle(S(22, -180, 73, -165), fill=(60, 60, 70, 255))
    d.ellipse(S(80, -105, 130, -40), fill=(250, 220, 90, 255), outline=INK, width=3)
    face(d, x + 10 * s, y - 70 * s, t, 0.7 * s, mood, look)
    if smoke:
        for k in range(5):
            p = (t * 0.8 + k / 5) % 1; r = (12 + p * 28) * s
            sx, sy = x + (48 - p * 120) * s, y - (190 + p * 140) * s
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(240, 240, 245, int(220 * (1 - p))))
    for wx in (-120, -40, 50): wheel(d, x + wx * s, y - 20 * s, 26 * s, t)

def ambulance(d, x, y, t, s=1.0, mood="happy", look=0, lights=True):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.rounded_rectangle(S(-180, -190, 80, -30), 16, fill=(250, 250, 250, 255), outline=INK, width=3)
    d.rounded_rectangle(S(80, -150, 190, -30), 18, fill=(250, 250, 250, 255), outline=INK, width=3)
    d.rounded_rectangle(S(100, -138, 175, -95), 10, fill=(190, 230, 255, 255), outline=INK, width=2)
    d.rectangle(S(-180, -80, 190, -64), fill=(230, 60, 60, 255))
    d.rectangle(S(-90, -165, -60, -95), fill=(230, 60, 60, 255)); d.rectangle(S(-110, -145, -40, -115), fill=(230, 60, 60, 255))
    if lights: siren(d, x - 30 * s, y - 192 * s, t, (255, 60, 60), (70, 140, 255))
    face(d, x + 150 * s, y - 60 * s, t, 0.7 * s, mood, look)
    for wx in (-110, 130): wheel(d, x + wx * s, y - 20 * s, 30 * s, t)

def plane(d, x, y, t, s=1.0, mood="happy", look=0):
    S = lambda a, b, c, e: (x + a * s, y + b * s, x + c * s, y + e * s)
    d.polygon([(x - 160 * s, y - 20 * s), (x - 200 * s, y - 110 * s), (x - 150 * s, y - 110 * s), (x - 100 * s, y - 20 * s)], fill=(70, 150, 230, 255), outline=INK)
    d.rounded_rectangle(S(-200, -40, 170, 30), 35, fill=(245, 250, 255, 255), outline=INK, width=3)
    d.polygon([(x - 40 * s, y), (x + 60 * s, y), (x - 30 * s, y + 110 * s), (x - 90 * s, y + 110 * s)], fill=(70, 150, 230, 255), outline=INK)
    for k in range(5): d.ellipse(S(-140 + k * 45, -22, -118 + k * 45, 0), fill=(190, 230, 255, 255), outline=INK, width=2)
    d.chord(S(110, -40, 190, 30), 270, 90, fill=(190, 230, 255, 255))
    face(d, x + 125 * s, y + 5 * s, t, 0.6 * s, mood, look)

# ---- scenes helpers ----
def toy_room(t, vehicle_fn):
    img = room(t); d = ImageDraw.Draw(img)
    d.ellipse((380, 470, 1100, 590), fill=(120, 180, 230, 255))
    kid(d, 300, 600, t, "happy", arm_up=True)
    vehicle_fn(d, t)
    return img

def city_scroll(t, speed=200, sky=((150, 210, 255), (225, 245, 255)), fire=False):
    img = grad(*sky); d = ImageDraw.Draw(img)
    for i in range(12):
        x = (i * 190 - t * speed) % (12 * 190) - 190; h = 130 + (i * 53) % 110
        d.rectangle((x, 420 - h, x + 160, 420), fill=[(240, 210, 180, 255), (210, 220, 240, 255), (250, 230, 200, 255)][i % 3])
        for wy in range(420 - h + 18, 410, 40):
            for wx in (x + 20, x + 95): d.rectangle((wx, wy, wx + 40, wy + 24), fill=(170, 210, 240, 255))
    d.rectangle((0, 420, W, 440), fill=(200, 200, 200, 255)); d.rectangle((0, 440, W, H), fill=(80, 80, 90, 255))
    for k in range(10):
        x = (k * 160 - t * speed * 1.5) % (10 * 160) - 80; d.rectangle((x, 560, x + 80, 570), fill=(245, 245, 245, 255))
    return img

def house_fire(d, x, t, fire=1.0):
    d.rectangle((x - 130, 230, x + 130, 440), fill=(250, 225, 180, 255), outline=INK, width=3)
    d.polygon([(x - 160, 230), (x, 120), (x + 160, 230)], fill=(190, 80, 60, 255), outline=INK)
    d.rectangle((x - 30, 340, x + 30, 440), fill=(150, 100, 60, 255))
    for wx in (x - 100, x + 50): d.rectangle((wx, 270, wx + 50, 320), fill=(170, 210, 240, 255), outline=INK, width=2)
    if fire > 0:
        for k in range(6):
            fx = x - 110 + k * 45; h = (50 + 30 * math.sin(t * 8 + k)) * fire
            d.polygon([(fx - 25, 235), (fx + 25, 235), (fx + 5, 235 - h)], fill=(255, 120, 30, 255)); d.polygon([(fx - 12, 235), (fx + 12, 235), (fx + 2, 235 - h * 0.6)], fill=(255, 220, 60, 255))
        for k in range(4):
            p = (t * 0.5 + k / 4) % 1; r = 20 + p * 40
            d.ellipse((x - 60 + k * 30 - r, 140 - p * 120 - r, x - 60 + k * 30 + r, 140 - p * 120 + r), fill=(120, 120, 130, int(160 * (1 - p) * fire)))

# ================= V1: Xe cứu hỏa =================
def v1_s1(t, dur): return toy_room(t, lambda d, t: fire_truck(d, 760, 545, t, 0.8, "wow" if t > dur * 0.5 else "none"))
def v1_s2(t, dur):
    img = city_scroll(t, 260); d = ImageDraw.Draw(img); fire_truck(d, 560, 560, t * 3, 1.0, "happy"); return img
def v1_s3(t, dur):
    img = grad((150, 200, 240), (220, 235, 250)); d = ImageDraw.Draw(img); d.rectangle((0, 440, W, H), fill=(110, 170, 90, 255))
    k = t / dur; house_fire(d, 900, t, max(0, 1 - max(0, k - 0.3) * 1.6))
    fire_truck(d, 360, 600, t, 1.0, "happy", spray=1.0 if k > 0.15 else 0); return img
def v1_s4(t, dur):
    img = grad((150, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img); d.rectangle((0, 440, W, H), fill=(110, 170, 90, 255))
    house_fire(d, 900, t, 0); fire_truck(d, 360, 600, t, 1.0, "happy")
    kid(d, 820, 640, t, "happy", arm_up=True, scale=0.8); adult(d, 1000, 650, t, "mom")
    return img

TOY1 = ("xe-cuu-hoa-do-do", [
    (6, title_card("Xe cứu hỏa Đỏ Đỏ", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (220, 60, 50), (255, 140, 90)), []),
    (8, v1_s1, [(0, "An lấy chiếc xe cứu hỏa đồ chơi ra khỏi hộp."), (0.5, "Đỏ Đỏ: Xin chào! Mình là xe cứu hỏa Đỏ Đỏ!")]),
    (8, v1_s2, [(0, "Bỗng có tin báo cháy. Đỏ Đỏ bật còi, lao nhanh trên phố."), (0.55, "Đỏ Đỏ: Các xe ơi, nhường đường cho mình nhé!")]),
    (10, v1_s3, [(0, "Đỏ Đỏ dựng thang, phun nước thật mạnh."), (0.5, "Từng ngọn lửa nhỏ dần, rồi tắt hẳn.")]),
    (9, v1_s4, [(0, "Mọi người đều an toàn. Ai cũng vỗ tay cảm ơn Đỏ Đỏ."), (0.55, "Đỏ Đỏ: Gặp đám cháy, hãy gọi một một bốn nhé!")]),
    (13, lesson_card(["Xe cứu hỏa có thang dài và vòi phun nước.", "Gặp đám cháy, tránh xa và gọi người lớn.", "Số điện thoại cứu hỏa là 114."], (220, 60, 50), (255, 140, 90)), []),
])

# ================= V2: Máy xúc =================
def site(t):
    img = grad((160, 210, 250), (230, 240, 250)); d = ImageDraw.Draw(img)
    d.rectangle((0, 470, W, H), fill=(190, 150, 100, 255))
    for k in range(5): d.polygon([(900 + k * 40, 470), (980 + k * 40, 470), (940 + k * 40, 430 - k * 10)], fill=(170, 120, 70, 255))
    d.rectangle((60, 380, 300, 400), fill=(250, 200, 40, 255)); d.rectangle((70, 400, 80, 470), fill=INK); d.rectangle((280, 400, 290, 470), fill=INK)
    for k in range(6): d.polygon([(60 + k * 40, 380), (80 + k * 40, 380), (60 + k * 40 + 20, 400), (40 + k * 40 + 20, 400)], fill=INK)
    return img

def v2_s1(t, dur): return toy_room(t, lambda d, t: excavator(d, 760, 555, t, 0.7, "happy", arm=0.5 + 0.5 * math.sin(t * 2)))
def v2_s2(t, dur):
    img = site(t); d = ImageDraw.Draw(img); a = 0.5 + 0.5 * math.sin(t * 1.5)
    excavator(d, 560, 560, t, 1.0, "happy", arm=a, load=a > 0.6); return img
def v2_s3(t, dur):
    img = site(t); d = ImageDraw.Draw(img)
    k = t / dur
    d.rectangle((760, 330, 1150, 470), fill=(120, 190, 120, 255))
    if k > 0.3: d.rectangle((800, 250, 820, 470), fill=(200, 90, 70, 255)); d.rectangle((920, 250, 940, 470), fill=(200, 90, 70, 255)); d.line((810, 260, 930, 260), fill=(200, 90, 70, 255), width=8); d.line((850, 260, 850, 380), fill=INK, width=3); d.line((890, 260, 890, 380), fill=INK, width=3); d.rectangle((835, 380, 905, 392), fill=(80, 140, 230, 255))
    if k > 0.6: d.polygon([(1000, 470), (1000, 300), (1060, 300), (1140, 470)], fill=(255, 190, 60, 255), outline=INK)
    excavator(d, 380, 560, t, 1.0, "happy", arm=0.5 + 0.5 * math.sin(t * 2)); return img
def v2_s4(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    d.rectangle((760, 330, 780, 560), fill=(200, 90, 70, 255)); d.rectangle((900, 330, 920, 560), fill=(200, 90, 70, 255)); d.line((770, 340, 910, 340), fill=(200, 90, 70, 255), width=8)
    sw = 30 * math.sin(t * 3); d.line((820, 340, 820 + sw, 470), fill=INK, width=3); d.line((860, 340, 860 + sw, 470), fill=INK, width=3); d.rectangle((805 + sw, 470, 875 + sw, 482), fill=(80, 140, 230, 255))
    kid(d, 840 + sw, 470, t, "happy", scale=0.55, arm_up=True)
    excavator(d, 330, 590, t, 0.9, "happy", arm=0.3); kid(d, 1100, 640, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True)
    return img

TOY2 = ("may-xuc-vang-vang", [
    (6, title_card("Máy xúc Vàng Vàng", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (240, 170, 30), (255, 220, 100)), []),
    (8, v2_s1, [(0, "Hôm nay An chơi với chiếc máy xúc đồ chơi màu vàng."), (0.5, "Vàng Vàng: Chào An! Cánh tay của mình dài và khỏe lắm!")]),
    (9, v2_s2, [(0, "Ở công trường, Vàng Vàng đào đất, xúc từng gàu đầy ắp."), (0.55, "Vàng Vàng: Hây dô! Một gàu, hai gàu, ba gàu!")]),
    (9, v2_s3, [(0, "Đất được san phẳng. Rồi xích đu, cầu trượt mọc lên."), (0.55, "Vàng Vàng: Mình đang xây sân chơi cho các bạn nhỏ đấy.")]),
    (9, v2_s4, [(0, "Sân chơi mới đã xong! Các bạn nhỏ ùa ra chơi."), (0.5, "Vàng Vàng: Nhưng nhớ nhé, không được chơi gần công trường thật, nguy hiểm lắm!")]),
    (13, lesson_card(["Máy xúc có cánh tay dài và chiếc gàu để đào đất.", "Máy xúc giúp xây nhà, làm đường, làm sân chơi.", "Không chơi gần công trường đang thi công."], (240, 170, 30), (255, 220, 100)), []),
])

# ================= V3: Xe buýt =================
def stop_sign(d, x):
    d.rectangle((x - 5, 300, x + 5, 470), fill=(90, 90, 100, 255)); d.rounded_rectangle((x - 55, 240, x + 55, 310), 10, fill=(40, 120, 220, 255), outline=INK, width=3)
    ctext(d, x, 256, "Trạm xe", font(FB, 24), (255, 255, 255, 255))

def v3_s1(t, dur): return toy_room(t, lambda d, t: bus(d, 760, 545, t, 0.6, "happy"))
def v3_s2(t, dur):
    img = city_scroll(t if t < dur * 0.6 else dur * 0.6, 180); d = ImageDraw.Draw(img)
    stop_sign(d, 1000)
    n = 0 if t < dur * 0.6 else int((t - dur * 0.6) / (dur * 0.4) * 3) + 1
    for i in range(3 - min(3, n)): kid(d, 1060 + i * 60, 520, t, "happy", scale=0.55, shirt=[(255, 140, 90, 255), (170, 90, 200, 255), (80, 170, 120, 255)][i])
    bus(d, 560, 580, t * (3 if t < dur * 0.6 else 0), 1.0, "happy", riders=min(3, n)); return img
def v3_s3(t, dur):
    img = city_scroll(t, 240); d = ImageDraw.Draw(img); bus(d, 560, 580, t * 3, 1.0, "happy", riders=5); return img
def v3_s4(t, dur):
    img = school_bg(t); d = ImageDraw.Draw(img); bus(d, 400, 590, t * 0, 0.9, "happy", riders=max(0, 5 - int(t / dur * 6)))
    for i in range(min(5, int(t / dur * 6))): kid(d, 760 + i * 90, 590, t, "happy", scale=0.6, arm_up=True, shirt=[(255, 140, 90, 255), (170, 90, 200, 255), (80, 170, 120, 255), (90, 150, 230, 255), (240, 110, 140, 255)][i])
    return img

def school_bg(t):
    img = grad((150, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    d.rectangle((150, 120, 1130, 440), fill=(250, 220, 170, 255), outline=INK, width=3); d.polygon([(120, 120), (640, 30), (1160, 120)], fill=(210, 90, 70, 255))
    for k in range(6): d.rectangle((200 + k * 155, 180, 290 + k * 155, 260), fill=(170, 210, 240, 255), outline=INK, width=2)
    d.rectangle((0, 440, W, H), fill=(190, 190, 190, 255)); return img

TOY3 = ("xe-buyt-xanh-xanh", [
    (6, title_card("Xe buýt Xanh Xanh", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (40, 160, 100), (120, 210, 150)), []),
    (8, v3_s1, [(0, "An xếp các bạn búp bê nhỏ lên chiếc xe buýt đồ chơi."), (0.5, "Xanh Xanh: Chào buổi sáng! Mình chở các bạn đến trường nhé!")]),
    (10, v3_s2, [(0, "Xanh Xanh chạy đến trạm xe, rồi dừng lại."), (0.6, "Các bạn xếp hàng, lần lượt lên xe, không chen lấn.")]),
    (8, v3_s3, [(0, "Xanh Xanh: Các bạn ngồi yên trên ghế, không thò tay ra ngoài cửa sổ nhé!")]),
    (9, v3_s4, [(0, "Đến trường rồi! Các bạn chờ xe dừng hẳn mới xuống."), (0.55, "Mọi người: Cảm ơn Xanh Xanh!")]),
    (13, lesson_card(["Xếp hàng lên xe buýt, không chen lấn.", "Ngồi yên, không thò tay, thò đầu ra cửa sổ.", "Chờ xe dừng hẳn rồi mới xuống."], (40, 160, 100), (120, 210, 150)), []),
])

# ================= V4: Tàu hỏa =================
def hills(t, speed=120):
    img = grad((140, 205, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    for k in range(6):
        x = (k * 320 - t * speed * 0.4) % (6 * 320) - 320
        d.polygon([(x, 470), (x + 200, 200 + (k % 3) * 40), (x + 400, 470)], fill=(120, 160, 200, 255)); d.polygon([(x + 160, 230 + (k % 3) * 40), (x + 200, 200 + (k % 3) * 40), (x + 240, 230 + (k % 3) * 40)], fill=(255, 255, 255, 255))
    d.rectangle((0, 470, W, H), fill=(110, 175, 90, 255))
    d.rectangle((0, 600, W, 612), fill=(120, 90, 60, 255))
    for k in range(30):
        x = (k * 50 - t * speed * 1.5) % (30 * 50) - 50; d.rectangle((x, 595, x + 14, 620), fill=(140, 100, 60, 255))
    return img

def v4_s1(t, dur): return toy_room(t, lambda d, t: train(d, 950, 550, t, 0.45, "happy", cars=3))
def v4_s2(t, dur):
    img = hills(t); d = ImageDraw.Draw(img); train(d, 900, 600, t * 3, 0.85, "happy", cars=4); return img
def v4_s3(t, dur):
    img = grad((140, 205, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    d.rectangle((0, 520, W, H), fill=(80, 140, 210, 255))
    for k in range(6): d.line((k * 220 + (t * 40) % 220, 600, k * 220 + 60 + (t * 40) % 220, 600), fill=(220, 240, 255, 255), width=4)
    d.rectangle((0, 440, W, 470), fill=(170, 110, 70, 255))
    for k in range(7): d.arc((k * 190 - 20, 440, k * 190 + 170, 640), 180, 360, fill=(170, 110, 70, 255), width=14)
    x = -200 + (t / dur) * 1900; train(d, x, 450, t * 3, 0.8, "wow", cars=4); return img
def v4_s4(t, dur):
    img = hills(t, 80); d = ImageDraw.Draw(img)
    k = t / dur
    tx = 1300 - k * 1700
    train(d, tx, 600, t * 3, 0.85, "happy", cars=4)
    d.rectangle((300, 340, 600, 600), fill=(110, 100, 100, 255)); d.chord((340, 380, 560, 700), 180, 360, fill=(20, 20, 25, 255)); d.rectangle((340, 540, 560, 600), fill=(20, 20, 25, 255))
    d.ellipse((150, 250, 750, 420), fill=(110, 160, 110, 255))
    return img

TOY4 = ("tau-hoa-xinh-xich", [
    (6, title_card("Tàu hỏa Xình Xịch", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (200, 60, 70), (250, 150, 110)), []),
    (8, v4_s1, [(0, "An lắp đường ray, đặt chiếc tàu hỏa đồ chơi lên."), (0.5, "Xình Xịch: Tu tu! Lên tàu nào các bạn ơi!")]),
    (9, v4_s2, [(0, "Xình Xịch kéo bốn toa xe đủ màu, chạy qua cánh đồng, qua núi cao."), (0.6, "Xình Xịch: Một, hai, ba, bốn toa. Đủ cả rồi!")]),
    (9, v4_s3, [(0, "Tàu chạy qua cây cầu dài bắc ngang dòng sông."), (0.55, "Xình Xịch: Nhìn kìa, dưới sông có thuyền đang đi!")]),
    (9, v4_s4, [(0, "Rồi tàu chui vào đường hầm tối om."), (0.55, "Xình Xịch: Tu tu! Ra khỏi hầm rồi, về đến ga thôi!")]),
    (13, lesson_card(["Tàu hỏa chạy trên đường ray, kéo nhiều toa.", "Tàu chở rất nhiều người và hàng hóa đi xa.", "Không đi bộ hay chơi đùa trên đường ray."], (200, 60, 70), (250, 150, 110)), []),
])

# ================= V5: Xe cứu thương =================
def hospital(d):
    d.rectangle((760, 150, 1200, 470), fill=(245, 245, 250, 255), outline=INK, width=3)
    d.rectangle((960, 175, 1000, 255), fill=(230, 60, 60, 255)); d.rectangle((940, 195, 1020, 235), fill=(230, 60, 60, 255))
    for k in range(4): d.rectangle((790 + k * 100, 290, 850 + k * 100, 350), fill=(170, 210, 240, 255), outline=INK, width=2)
    d.rectangle((940, 390, 1020, 470), fill=(170, 210, 240, 255), outline=INK, width=2)

def v5_s1(t, dur): return toy_room(t, lambda d, t: ambulance(d, 760, 545, t, 0.7, "happy", lights=False))
def v5_s2(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    kid(d, 500, 640, t, "sad", shirt=(170, 90, 200, 255), hair="pigtails"); adult(d, 300, 650, t, "teacher")
    d.rounded_rectangle((640, 160, 1000, 240), 18, fill=(255, 255, 255, 255), outline=(230, 60, 60, 255), width=5); ctext(d, 820, 178, "Gọi 115", font(FB, 40), (230, 60, 60, 255))
    return img
def v5_s3(t, dur):
    img = city_scroll(t, 300); d = ImageDraw.Draw(img)
    for i, x in enumerate((140, 1120)):
        d.rounded_rectangle((x - 70, 470, x + 70, 520), 12, fill=[(250, 190, 50, 255), (90, 150, 230, 255)][i], outline=INK, width=2)
        for wx in (x - 40, x + 40): wheel(d, wx, 525, 16, 0)
    ambulance(d, 620, 600, t * 3, 1.0, "happy"); return img
def v5_s4(t, dur):
    img = grad((150, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img); d.rectangle((0, 470, W, H), fill=(200, 200, 200, 255))
    hospital(d); ambulance(d, 420, 560, t, 1.0, "happy", lights=False)
    if t > dur * 0.45: kid(d, 820, 590, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True, scale=0.8)
    return img

TOY5 = ("xe-cuu-thuong-trang-trang", [
    (6, title_card("Xe cứu thương Trắng Trắng", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (220, 70, 80), (255, 160, 160)), []),
    (8, v5_s1, [(0, "An có một chiếc xe cứu thương đồ chơi màu trắng."), (0.5, "Trắng Trắng: Chào An! Mình giúp người bị ốm, bị thương đấy.")]),
    (9, v5_s2, [(0, "Ở công viên, bạn Mai bị ngã, đau chân không đi được."), (0.5, "Cô giáo bình tĩnh gọi số một một năm để gọi xe cứu thương.")]),
    (9, v5_s3, [(0, "Trắng Trắng bật đèn, kêu bíp bo, bíp bo."), (0.5, "Các xe khác đều nép sang một bên, nhường đường.")]),
    (9, v5_s4, [(0, "Trắng Trắng đưa Mai đến bệnh viện. Bác sĩ chăm sóc chân cho Mai."), (0.55, "Mai: Cảm ơn Trắng Trắng, giờ mình đỡ đau rồi!")]),
    (13, lesson_card(["Xe cứu thương chở người bị ốm, bị thương đến bệnh viện.", "Số điện thoại cấp cứu là 115.", "Nghe tiếng còi xe cứu thương, mọi xe đều nhường đường."], (220, 70, 80), (255, 160, 160)), []),
])

# ================= V6: Máy bay =================
def sky(t, speed=150):
    img = grad((110, 180, 250), (200, 230, 255)); d = ImageDraw.Draw(img)
    for i in range(8):
        x = (i * 230 - t * speed) % (8 * 230) - 230; y = 80 + (i * 97) % 420; r = 50 + (i % 3) * 20
        for dx in (0, r * 0.8, r * 1.6): d.ellipse((x + dx - r / 2, y - r / 3, x + dx + r / 2, y + r / 3), fill=(255, 255, 255, 240))
    return img

def airport(t):
    img = grad((140, 205, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    d.rectangle((0, 400, W, H), fill=(110, 170, 90, 255)); d.rectangle((0, 430, W, 510), fill=(90, 90, 100, 255))
    for k in range(10): d.rectangle((k * 140, 466, k * 140 + 70, 474), fill=(250, 250, 250, 255))
    d.rectangle((1000, 220, 1040, 400), fill=(220, 220, 230, 255)); d.rounded_rectangle((970, 170, 1070, 230), 10, fill=(180, 220, 250, 255), outline=INK, width=3)
    return img

def v6_s1(t, dur): return toy_room(t, lambda d, t: plane(d, 760, 380 + 20 * math.sin(t * 2), t, 0.6, "happy"))
def v6_s2(t, dur):
    img = airport(t); d = ImageDraw.Draw(img)
    k = t / dur; x = 200 + k ** 2 * 1100; y = 440 - max(0, k - 0.45) * 600
    plane(d, x, y, t, 0.8, "wow" if k > 0.45 else "happy")
    if y > 420: wheel(d, x - 30, y + 30, 12, t * 4); wheel(d, x + 90, y + 30, 12, t * 4)
    return img
def v6_s3(t, dur):
    img = sky(t, 220); d = ImageDraw.Draw(img); plane(d, 620, 330 + 30 * math.sin(t * 1.5), t, 1.0, "happy"); return img
def v6_s4(t, dur):
    img = sky(t, 120); d = ImageDraw.Draw(img)
    d.rectangle((0, 540, W, H), fill=(110, 170, 90, 255))
    for k in range(8): d.rectangle((k * 170, 500 - (k * 37) % 120, k * 170 + 120, 540), fill=[(240, 210, 180, 255), (210, 220, 240, 255)][k % 2])
    d.rectangle((0, 520, 300, 540), fill=(80, 140, 210, 255))
    plane(d, 640, 250 + 20 * math.sin(t * 1.5), t, 0.9, "happy", look=0)
    return img
def v6_s5(t, dur):
    img = airport(t); d = ImageDraw.Draw(img)
    k = t / dur; x = min(700, -200 + k * 1600); y = min(440, 150 + k * 520)
    plane(d, x, y, t, 0.8, "happy")
    if k > 0.6: kid(d, 1100, 560, t, "happy", arm_up=True, scale=0.8)
    return img

TOY6 = ("may-bay-may-trang", [
    (6, title_card("Máy bay Mây Trắng", "Phim về xe đồ chơi · Bạn An và những chiếc xe", "Từ 3 đến 8 tuổi", (60, 140, 230), (140, 200, 255)), []),
    (8, v6_s1, [(0, "An cầm chiếc máy bay đồ chơi, giơ cao lên."), (0.5, "Mây Trắng: Vù vù! Mình là máy bay Mây Trắng!")]),
    (9, v6_s2, [(0, "Ở sân bay, Mây Trắng chạy thật nhanh trên đường băng."), (0.55, "Mây Trắng: Ba, hai, một, cất cánh!")]),
    (8, v6_s3, [(0, "Mây Trắng bay lên cao, cao mãi, xuyên qua những đám mây bông.")]),
    (8, v6_s4, [(0, "Từ trên cao nhìn xuống, nhà cửa nhỏ xíu như đồ chơi."), (0.55, "Mây Trắng: Nhìn kìa, kia là dòng sông, kia là thành phố!")]),
    (9, v6_s5, [(0, "Mây Trắng hạ thấp dần, rồi đáp xuống đường băng thật êm."), (0.6, "An: Chuyến bay tuyệt quá!")]),
    (13, lesson_card(["Máy bay chạy nhanh trên đường băng rồi mới cất cánh.", "Máy bay chở người đi rất xa, vượt qua núi và biển.", "Trên máy bay nhớ thắt dây an toàn."], (60, 140, 230), (140, 200, 255)), []),
])

FILMS = {"1": TOY1, "2": TOY2, "3": TOY3, "4": TOY4, "5": TOY5, "6": TOY6}
TITLES = {"1": "Xe cứu hỏa Đỏ Đỏ", "2": "Máy xúc Vàng Vàng", "3": "Xe buýt Xanh Xanh", "4": "Tàu hỏa Xình Xịch", "5": "Xe cứu thương Trắng Trắng", "6": "Máy bay Mây Trắng"}
SPEAK_POINTS = {
    "1": ["Xe cứu hỏa có thang dài và vòi phun nước.", "Gặp đám cháy, tránh xa và gọi người lớn.", "Số điện thoại cứu hỏa là một một bốn."],
    "5": ["Xe cứu thương chở người bị ốm, bị thương đến bệnh viện.", "Số điện thoại cấp cứu là một một năm.", "Nghe tiếng còi xe cứu thương, mọi xe đều nhường đường."],
}

def bg(seed):
    def f(total):
        path = f"/tmp/vbg_{seed}.wav"; music(path, total, seed, beat=0.32); return voice.read_wav(path) * 0.85
    return f

def points_of(k):
    if k in SPEAK_POINTS: return SPEAK_POINTS[k]
    card = FILMS[k][1][-1][1]
    return card.__closure__[0].cell_contents if False else None

if __name__ == "__main__":
    import kids
    # pull lesson points from the lesson card definitions above
    LP = {"2": ["Máy xúc có cánh tay dài và chiếc gàu để đào đất.", "Máy xúc giúp xây nhà, làm đường, làm sân chơi.", "Không chơi gần công trường đang thi công."],
          "3": ["Xếp hàng lên xe buýt, không chen lấn.", "Ngồi yên, không thò tay, thò đầu ra cửa sổ.", "Chờ xe dừng hẳn rồi mới xuống."],
          "4": ["Tàu hỏa chạy trên đường ray, kéo nhiều toa.", "Tàu chở rất nhiều người và hàng hóa đi xa.", "Không đi bộ hay chơi đùa trên đường ray."],
          "6": ["Máy bay chạy nhanh trên đường băng rồi mới cất cánh.", "Máy bay chở người đi rất xa, vượt qua núi và biển.", "Trên máy bay nhớ thắt dây an toàn."]}
    LP.update(SPEAK_POINTS)
    for n in ["Đỏ Đỏ", "Vàng Vàng", "Xanh Xanh", "Xình Xịch", "Trắng Trắng", "Mây Trắng", "Mọi người"]:
        voice.VOICES.setdefault(n, (1.15, 1.0)); kids.SPEAKERS.setdefault(n, (220, 90, 40, 255))
    voice.VOICES["Đỏ Đỏ"] = (0.95, 1.0); voice.VOICES["Vàng Vàng"] = (0.85, 1.05); voice.VOICES["Xanh Xanh"] = (1.05, 1.05)
    voice.VOICES["Xình Xịch"] = (0.9, 1.0); voice.VOICES["Trắng Trắng"] = (1.1, 1.05); voice.VOICES["Mây Trắng"] = (1.15, 1.0); voice.VOICES["Mọi người"] = (1.15, 1.0)
    if sys.argv[1] == "preview":
        for k, (name, scenes) in FILMS.items():
            tiles = []
            for dur, fn, subs in scenes[1:-1]:
                for fr in (0.3, 0.85):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/toy{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        name, scenes = FILMS[k]; p = LP[k]
        extra = {0: f"{TITLES[k]}. Phim về xe đồ chơi.", len(scenes) - 1: f"Điều cần nhớ. Một. {p[0]} Hai. {p[1]} Ba. {p[2]}"}
        voice.render_voiced(name, scenes, sys.argv[1], subtitle, bg(int(k) * 19), extra)
