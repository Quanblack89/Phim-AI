import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import voice

def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ================= T1: Bin nhặt rác (môi trường) =================
BINS = [("Giấy", (60, 130, 230)), ("Nhựa", (240, 190, 40)), ("Thức ăn", (70, 170, 80))]
def trash_bins(d, x0=700):
    for i, (lab, c) in enumerate(BINS):
        x = x0 + i * 170
        d.rounded_rectangle((x - 60, 430, x + 60, 600), 12, fill=c + (255,), outline=INK, width=3)
        d.rounded_rectangle((x - 70, 410, x + 70, 440), 8, fill=lerp(c, (0, 0, 0), 0.25) + (255,), outline=INK, width=3)
        ctext(d, x, 480, lab, font(FB, 26), (255, 255, 255, 255))

def item(d, kind, x, y):
    if kind == 0: d.rectangle((x - 22, y - 16, x + 22, y + 16), fill=(245, 245, 235, 255), outline=(150, 150, 150, 255), width=2); d.line((x - 14, y - 4, x + 14, y - 4), fill=(150, 150, 150, 255), width=2)
    elif kind == 1: d.rounded_rectangle((x - 10, y - 30, x + 10, y + 26), 6, fill=(150, 210, 240, 220), outline=(80, 130, 170, 255), width=2); d.rectangle((x - 5, y - 38, x + 5, y - 30), fill=(40, 120, 200, 255))
    else: d.ellipse((x - 20, y - 14, x + 20, y + 14), fill=(250, 200, 60, 255)); d.arc((x - 20, y - 14, x + 20, y + 14), 200, 340, fill=(140, 110, 40, 255), width=3)

LITTER = [(0, 200, 500), (1, 380, 520), (2, 560, 505), (1, 260, 545), (0, 470, 540), (2, 620, 530)]
def t1_s1(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    for k, x, y in LITTER: item(d, k, x, y)
    kid(d, 760, 640, t, "sad"); bin_robot(d, 1000, 640, t, "alert")
    return img

def t1_s2(t, dur):
    img = park(t); d = ImageDraw.Draw(img); trash_bins(d)
    bin_robot(d, 340, 640, t, wave=True)
    return img

def t1_s3(t, dur):
    img = park(t); d = ImageDraw.Draw(img); trash_bins(d)
    n = int(t / dur * len(LITTER) * 1.1)
    for i, (k, x, y) in enumerate(LITTER):
        if i < n: continue
        if i == n:
            p = (t / dur * len(LITTER) * 1.1) % 1; tx = 700 + k * 170; ty = 400
            item(d, k, x + (tx - x) * p, y + (ty - y) * p - math.sin(p * math.pi) * 150)
        else: item(d, k, x, y)
    kid(d, 300, 640, t, "happy", arm_up=True); bin_robot(d, 520, 640, t, wave=True, scale=0.8)
    return img

def t1_s4(t, dur):
    img = park(t); d = ImageDraw.Draw(img); trash_bins(d)
    for k in range(6):
        fx = 120 + k * 90; fy = 640
        d.line((fx, fy, fx, fy - 40), fill=(60, 140, 60, 255), width=4)
        for a in range(5): d.ellipse((fx + 12 * math.cos(a * 1.26) - 9, fy - 48 + 12 * math.sin(a * 1.26) - 9, fx + 12 * math.cos(a * 1.26) + 9, fy - 48 + 12 * math.sin(a * 1.26) + 9), fill=[(255, 120, 150, 255), (255, 210, 60, 255), (180, 120, 255, 255)][k % 3])
        d.ellipse((fx - 6, fy - 54, fx + 6, fy - 42), fill=(255, 240, 120, 255))
    kid(d, 360, 560, t, "happy", arm_up=True, scale=0.85); kid(d, 520, 560, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", scale=0.85)
    return img

TOP1 = ("chu-de-bin-nhat-rac", [
    (6, title_card("Bin nhặt rác", "Phim hoạt hình cho bé · Chủ đề môi trường", "Từ 4 đến 12 tuổi", (60, 170, 90), (130, 210, 120)), []),
    (8, t1_s1, [(0, "An ra công viên, nhưng ở đâu cũng thấy rác."), (0.5, "An: Công viên bẩn quá, Bin ơi.")]),
    (9, t1_s2, [(0, "Bin: Mình cùng nhặt rác nhé. Nhưng nhớ phân loại."), (0.5, "Bin: Giấy vào thùng xanh dương, nhựa vào thùng vàng, thức ăn thừa vào thùng xanh lá.")]),
    (9, t1_s3, [(0, "An và Bin nhặt từng món, bỏ đúng thùng."), (0.55, "An: Vỏ chai nhựa này, vào thùng vàng!")]),
    (8, t1_s4, [(0, "Công viên sạch sẽ trở lại. Hoa nở, chim hót."), (0.5, "Mai: Ở đây đẹp quá!")]),
    (13, lesson_card(["Bỏ rác đúng nơi quy định.", "Phân loại rác: giấy, nhựa, thức ăn thừa.", "Mỗi người một tay, nơi mình sống sẽ sạch đẹp."], (60, 170, 90), (130, 210, 120)), []),
])

# ================= T2: Giọt nước và bóng đèn (tiết kiệm) =================
def bathroom(t):
    img = grad((210, 235, 250), (180, 215, 240)); d = ImageDraw.Draw(img)
    for x in range(0, W, 70):
        for y in range(0, 520, 70): d.rectangle((x + 2, y + 2, x + 68, y + 68), outline=(190, 215, 235, 255), width=2)
    d.rectangle((0, 520, W, H), fill=(160, 190, 210, 255))
    d.rounded_rectangle((440, 290, 840, 370), 20, fill=(255, 255, 255, 255), outline=INK, width=3)
    d.rectangle((620, 210, 660, 240), fill=(180, 180, 190, 255)); d.rectangle((640, 210, 700, 225), fill=(180, 180, 190, 255))
    d.rounded_rectangle((520, 20, 760, 190), 16, fill=(200, 230, 250, 255), outline=(150, 150, 160, 255), width=6)
    return img

def water(d, on, t):
    if not on: return
    for k in range(6):
        y = 225 + ((t * 300 + k * 13) % 70)
        d.line((692 + (k % 2) * 4, 225, 692 + (k % 2) * 4, 305), fill=(120, 190, 255, 200), width=7)
        d.ellipse((686, y, 698, y + 10), fill=(180, 220, 255, 255))

def bulb(d, x, y, on):
    if on:
        for r, a in ((70, 50), (45, 90)): d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 150, a))
    d.ellipse((x - 26, y - 30, x + 26, y + 20), fill=(255, 235, 120, 255) if on else (220, 220, 220, 255), outline=INK, width=3)
    d.rectangle((x - 12, y + 18, x + 12, y + 34), fill=(150, 150, 160, 255))

def t2_s1(t, dur):
    img = bathroom(t); d = ImageDraw.Draw(img); water(d, True, t)
    kid(d, 560, 590, t, "happy", scale=0.9)
    d.line((600, 400, 640, 360), fill=(255, 255, 255, 255), width=10); d.rectangle((632, 354, 652, 364), fill=(120, 200, 255, 255))
    return img

def t2_s2(t, dur):
    img = bathroom(t); d = ImageDraw.Draw(img); water(d, t < dur * 0.6, t)
    kid(d, 560, 590, t, "wow", scale=0.9); bin_robot(d, 980, 600, t, "alert" if t < dur * 0.6 else "happy")
    drops = int(t / dur * 40)
    d.rounded_rectangle((60, 90, 380, 200), 20, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 220, 105, "Nước chảy đi", font(FB, 28), INK); ctext(d, 220, 140, f"{drops} lít", font(FB, 40), (30, 140, 230, 255))
    return img

def t2_s3(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    on = t < dur * 0.55
    bulb(d, 400, 130, on); bulb(d, 640, 130, on); bulb(d, 880, 130, True)
    kid(d, 880, 620, t, "happy"); bin_robot(d, 400, 620, t, wave=True)
    return img

def t2_s4(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    for k in range(5):
        x = 200 + k * 220; y = 300 + 30 * math.sin(t * 2 + k)
        d.polygon([(x, y - 40), (x - 26, y + 10), (x + 26, y + 10)], fill=(120, 190, 255, 255)); d.ellipse((x - 26, y - 14, x + 26, y + 34), fill=(120, 190, 255, 255))
        d.ellipse((x - 10, y + 2, x - 2, y + 10), fill=INK); d.ellipse((x + 2, y + 2, x + 10, y + 10), fill=INK); d.arc((x - 9, y + 8, x + 9, y + 22), 20, 160, fill=INK, width=3)
    kid(d, 500, 640, t, "happy", arm_up=True); bin_robot(d, 760, 640, t, wave=True)
    return img

TOP2 = ("chu-de-giot-nuoc-bong-den", [
    (6, title_card("Giọt nước và bóng đèn", "Phim hoạt hình cho bé · Chủ đề tiết kiệm", "Từ 4 đến 10 tuổi", (60, 150, 230), (120, 200, 250)), []),
    (8, t2_s1, [(0, "Buổi sáng, An đánh răng mà để vòi nước chảy mãi."), (0.55, "An: La la la, đánh răng thật vui!")]),
    (9, t2_s2, [(0, "Bin: An ơi, nước đang chảy đi mất rồi kìa!"), (0.5, "Bin: Khi đánh răng, mình tắt vòi nước nhé. Chỉ mở khi cần súc miệng.")]),
    (9, t2_s3, [(0, "Bin: Còn nữa nè. Ra khỏi phòng, nhớ tắt đèn."), (0.5, "An: Phòng nào không có người, thì tắt đèn phòng đó!")]),
    (8, t2_s4, [(0, "Những giọt nước nhảy múa cảm ơn An."), (0.5, "Tiết kiệm từng chút, là giữ gìn cho cả Trái Đất.")]),
    (13, lesson_card(["Tắt vòi nước khi đánh răng, rửa mặt.", "Ra khỏi phòng nhớ tắt đèn, tắt quạt.", "Tiết kiệm nước và điện là bảo vệ Trái Đất."], (60, 150, 230), (120, 200, 250)), []),
])

# ================= T3: Qua đường an toàn =================
def street(t, light="red"):
    img = grad((150, 210, 255), (220, 240, 255)); d = ImageDraw.Draw(img)
    for i, x in enumerate(range(-40, W, 160)):
        h = 120 + (i * 37) % 100; d.rectangle((x, 250 - h, x + 140, 250), fill=[(230, 200, 170, 255), (200, 210, 230, 255), (240, 220, 200, 255)][i % 3])
        for wy in range(250 - h + 16, 240, 36):
            for wx in (x + 20, x + 80): d.rectangle((wx, wy, wx + 30, wy + 20), fill=(170, 210, 240, 255))
    d.rectangle((0, 250, W, 300), fill=(200, 200, 200, 255)); d.rectangle((0, 300, W, 470), fill=(70, 70, 80, 255)); d.rectangle((0, 470, W, H), fill=(205, 205, 205, 255))
    for k in range(8): d.rectangle((520, 306 + k * 20, 760, 316 + k * 20), fill=(245, 245, 245, 255))
    d.rectangle((880, 110, 900, 300), fill=(60, 60, 60, 255)); d.rounded_rectangle((850, 20, 930, 200), 12, fill=(30, 30, 35, 255))
    for i, c in enumerate(["red", "yellow", "green"]):
        col = {"red": (255, 60, 60), "yellow": (255, 210, 40), "green": (60, 210, 90)}[c]
        d.ellipse((868, 30 + i * 56, 912, 74 + i * 56), fill=(col if light == c else lerp(col, (30, 30, 35), 0.75)) + (255,))
    return img

def car(d, x, y, col):
    d.rounded_rectangle((x - 90, y - 50, x + 90, y), 16, fill=col + (255,), outline=INK, width=3)
    d.rounded_rectangle((x - 55, y - 85, x + 45, y - 45), 14, fill=col + (255,), outline=INK, width=3)
    d.rectangle((x - 45, y - 78, x + 35, y - 52), fill=(190, 230, 255, 255))
    for wx in (x - 55, x + 55): d.ellipse((wx - 20, y - 20, wx + 20, y + 20), fill=INK)

def t3_s1(t, dur):
    img = street(t, "green"); d = ImageDraw.Draw(img)
    for i, (c, off) in enumerate([((230, 70, 70), 0), ((70, 130, 230), 600)]):
        x = (off + t * 300) % (W + 400) - 200; car(d, x, 450 if i == 0 else 380, c)
    kid(d, 640, 640, t, "wow", scale=0.8); bin_robot(d, 440, 640, t, "alert", scale=0.8)
    return img

def t3_s2(t, dur):
    img = street(t, "red"); d = ImageDraw.Draw(img)
    car(d, 330, 450, (230, 70, 70)); car(d, 1100, 380, (70, 130, 230))
    look = -12 if int(t * 1.2) % 2 == 0 else 12
    kid(d, 640, 640, t, "none", scale=0.8, look=look); bin_robot(d, 440, 640, t, scale=0.8)
    return img

def t3_s3(t, dur):
    img = street(t, "red"); d = ImageDraw.Draw(img)
    car(d, 330, 450, (230, 70, 70)); car(d, 1100, 380, (70, 130, 230))
    y = 600 - 300 * min(1, t / dur * 1.2)
    kid(d, 640, y, t, "happy", scale=0.8, arm_up=True); bin_robot(d, 520, y, t, scale=0.7)
    return img

def t3_s4(t, dur):
    img = street(t, "green"); d = ImageDraw.Draw(img)
    x = 200 + t * 80; o = -150
    d.ellipse((x - 40, 540 + o, x + 40, 620 + o), outline=INK, width=6); d.ellipse((x + 120, 540 + o, x + 200, 620 + o), outline=INK, width=6)
    d.polygon([(x, 580 + o), (x + 160, 580 + o), (x + 120, 530 + o), (x + 30, 530 + o)], fill=(230, 90, 60, 255), outline=INK)
    adult(d, x + 70, 560 + o, t, "dad")
    d.chord((x + 20, 205 + o, x + 120, 290 + o), 180, 360, fill=(255, 210, 40, 255))
    kid(d, x + 140, 545 + o, t, "happy", scale=0.6)
    d.chord((x + 108, 380 + o, x + 172, 432 + o), 180, 360, fill=(60, 150, 230, 255))
    return img

TOP3 = ("chu-de-qua-duong-an-toan", [
    (6, title_card("Qua đường an toàn", "Phim hoạt hình cho bé · Chủ đề giao thông", "Từ 4 đến 10 tuổi", (230, 90, 70), (255, 170, 90)), []),
    (8, t3_s1, [(0, "Xe cộ chạy rất nhanh. An định chạy ngay qua đường."), (0.5, "Bin: Dừng lại đã An! Đèn cho xe đang xanh.")]),
    (9, t3_s2, [(0, "Bin: Mình chờ đèn đỏ cho xe, rồi nhìn bên trái, nhìn bên phải."), (0.55, "An: Xe dừng hết rồi, trái phải đều an toàn!")]),
    (8, t3_s3, [(0, "An nắm tay Bin, đi trên vạch kẻ trắng dành cho người đi bộ."), (0.6, "Đi chậm, không chạy, không đùa giỡn.")]),
    (9, t3_s4, [(0, "Chiều về, bố chở An bằng xe máy."), (0.45, "An: Con đội mũ bảo hiểm rồi, cài quai chắc chắn nữa!")]),
    (13, lesson_card(["Chờ đèn, nhìn trái, nhìn phải rồi mới qua đường.", "Đi trên vạch kẻ cho người đi bộ, nắm tay người lớn.", "Đội mũ bảo hiểm, cài quai khi ngồi xe máy."], (230, 90, 70), (255, 170, 90)), []),
])

# ================= T4: Đôi tay sạch =================
def germs(d, x, y, n, t, alpha=255):
    for k in range(n):
        gx = x + 40 * math.cos(k * 2.1 + t); gy = y + 30 * math.sin(k * 1.7 + t * 1.3)
        d.ellipse((gx - 12, gy - 12, gx + 12, gy + 12), fill=(120, 200, 80, alpha), outline=(60, 120, 40, alpha), width=2)
        for a in range(6): d.line((gx + 12 * math.cos(a), gy + 12 * math.sin(a), gx + 18 * math.cos(a), gy + 18 * math.sin(a)), fill=(60, 120, 40, alpha), width=2)
        d.ellipse((gx - 5, gy - 4, gx - 1, gy), fill=INK); d.ellipse((gx + 1, gy - 4, gx + 5, gy), fill=INK)

def t4_s1(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    kid(d, 520, 640, t, "happy", arm_up=True); bin_robot(d, 900, 640, t)
    d.ellipse((560, 360, 640, 440), fill=(255, 120, 90, 255), outline=INK, width=3)
    return img

def t4_s2(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    d.rounded_rectangle((500, 330, 780, 380), 10, fill=(170, 110, 70, 255)); d.ellipse((560, 290, 720, 340), fill=(255, 220, 150, 255))
    kid(d, 380, 640, t, "happy"); bin_robot(d, 980, 640, t, "alert")
    if t > dur * 0.4:
        d.ellipse((260, 320, 520, 520), outline=(255, 255, 255, 255), width=4, fill=(255, 255, 255, 220)); germs(d, 390, 420, 5, t)
    return img

def t4_s3(t, dur):
    img = bathroom(t); d = ImageDraw.Draw(img); water(d, True, t)
    kid(d, 560, 590, t, "happy", scale=0.9)
    lay = layer(); dl = ImageDraw.Draw(lay)
    for k in range(14):
        bx = 560 + 140 * math.cos(k * 0.9 + t); by = 330 - ((t * 60 + k * 30) % 220)
        r = 10 + k % 4 * 4; dl.ellipse((bx - r, by - r, bx + r, by + r), outline=(255, 255, 255, 230), width=3, fill=(220, 240, 255, 80))
    img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    sec = min(20, int(t / dur * 21))
    d.rounded_rectangle((900, 90, 1200, 210), 24, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 1050, 100, "Xoa xà phòng", font(FB, 28), INK); ctext(d, 1050, 140, f"{sec} giây", font(FB, 44), (30, 140, 230, 255))
    germs(d, 340, 300, max(0, 5 - int(t / dur * 6)), t)
    return img

def t4_s4(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    d.rounded_rectangle((500, 330, 780, 380), 10, fill=(170, 110, 70, 255)); d.ellipse((560, 290, 720, 340), fill=(255, 220, 150, 255))
    kid(d, 420, 640, t, "happy", arm_up=True); bin_robot(d, 900, 640, t, wave=True)
    for k in range(5):
        a = t * 3 + k * 1.25; sx, sy = 460 + 60 * math.cos(a), 360 + 40 * math.sin(a)
        d.polygon([(sx, sy - 10), (sx + 3, sy - 3), (sx + 10, sy), (sx + 3, sy + 3), (sx, sy + 10), (sx - 3, sy + 3), (sx - 10, sy), (sx - 3, sy - 3)], fill=(255, 230, 90, 255))
    return img

TOP4 = ("chu-de-doi-tay-sach", [
    (6, title_card("Đôi tay sạch", "Phim hoạt hình cho bé · Chủ đề vệ sinh", "Từ 3 đến 8 tuổi", (90, 170, 220), (150, 220, 230)), []),
    (8, t4_s1, [(0, "An chơi bóng ngoài sân thật vui."), (0.5, "An: Đói quá, vào ăn bánh thôi!")]),
    (9, t4_s2, [(0, "Bin: Khoan đã An!"), (0.35, "Bin: Trên tay có những vi khuẩn rất nhỏ, mắt mình không nhìn thấy được. Ăn vào có thể bị đau bụng đấy.")]),
    (11, t4_s3, [(0, "An rửa tay với xà phòng. Xoa lòng bàn tay, mu bàn tay, kẽ ngón tay."), (0.55, "Bin: Xoa ít nhất hai mươi giây, rồi rửa sạch bằng nước.")]),
    (8, t4_s4, [(0, "An: Tay sạch rồi, giờ ăn bánh ngon hơn!")]),
    (13, lesson_card(["Rửa tay bằng xà phòng trước khi ăn, sau khi đi vệ sinh.", "Xoa đủ lòng bàn tay, mu tay, kẽ ngón ít nhất 20 giây.", "Rửa sạch bằng nước và lau khô tay."], (90, 170, 220), (150, 220, 230)), []),
])

# ================= T5: Bin du hành vũ trụ =================
random.seed(9)
SPACE_STARS = [(random.randint(0, W), random.randint(0, H), random.choice([1, 2, 2, 3])) for _ in range(200)]
PLANETS = [("Sao Thủy", 14, (170, 160, 150)), ("Sao Kim", 22, (230, 190, 120)), ("Trái Đất", 24, (70, 140, 230)), ("Sao Hỏa", 18, (220, 100, 60)),
           ("Sao Mộc", 56, (220, 170, 120)), ("Sao Thổ", 46, (230, 210, 150)), ("Sao Thiên Vương", 32, (150, 220, 230)), ("Sao Hải Vương", 31, (80, 110, 230))]

def space(t):
    img = grad((5, 5, 20), (25, 15, 50)); d = ImageDraw.Draw(img)
    for x, y, r in SPACE_STARS:
        a = int(150 + 100 * math.sin(t * 2 + x)); d.ellipse((x, y, x + r, y + r), fill=(255, 255, 255, a))
    return img

def planet(d, x, y, r, c, ring=False, earth=False):
    if ring: d.ellipse((x - r * 1.9, y - r * 0.45, x + r * 1.9, y + r * 0.45), outline=(210, 190, 140, 255), width=6)
    d.ellipse((x - r, y - r, x + r, y + r), fill=c + (255,))
    if earth: d.ellipse((x - r * 0.5, y - r * 0.5, x + r * 0.1, y + r * 0.2), fill=(80, 170, 80, 255)); d.ellipse((x + r * 0.1, y + r * 0.1, x + r * 0.6, y + r * 0.6), fill=(80, 170, 80, 255))
    if c == (220, 170, 120):
        for k in range(-2, 3): d.line((x - r * 0.9, y + k * r * 0.3, x + r * 0.9, y + k * r * 0.3), fill=(190, 130, 90, 255), width=4)

def rocket(d, x, y, t):
    d.polygon([(x, y - 90), (x - 40, y - 20), (x + 40, y - 20)], fill=(230, 70, 70, 255), outline=INK)
    d.rounded_rectangle((x - 40, y - 30, x + 40, y + 70), 12, fill=(240, 240, 250, 255), outline=INK, width=3)
    d.ellipse((x - 22, y - 12, x + 22, y + 32), fill=(30, 40, 70, 255), outline=INK, width=3)
    for dx in (-12, 12): d.ellipse((x + dx - 5, y + 2, x + dx + 5, y + 12), fill=(110, 235, 255, 255))
    d.polygon([(x - 40, y + 30), (x - 70, y + 80), (x - 40, y + 70)], fill=(230, 70, 70, 255)); d.polygon([(x + 40, y + 30), (x + 70, y + 80), (x + 40, y + 70)], fill=(230, 70, 70, 255))
    fl = 40 + 15 * math.sin(t * 20)
    d.polygon([(x - 25, y + 70), (x + 25, y + 70), (x, y + 70 + fl)], fill=(255, 170, 40, 255))

def t5_s1(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    y = 520 - max(0, t - dur * 0.4) ** 2 * 60
    rocket(d, 760, y, t); kid(d, 400, 650, t, "wow", arm_up=True)
    return img

def t5_s2(t, dur):
    img = space(t); d = ImageDraw.Draw(img)
    r = 160; d.ellipse((-r, 360 - r, r, 360 + r), fill=(255, 200, 60, 255))
    for k in range(16):
        a = t * 0.3 + k * math.pi / 8; d.line((r * math.cos(a), 360 + r * math.sin(a), (r + 40) * math.cos(a), 360 + (r + 40) * math.sin(a)), fill=(255, 220, 80, 255), width=6)
    rocket(d, 640 + 40 * math.sin(t), 330, t)
    return img

def planet_tour(t, dur, idxs):
    img = space(t); d = ImageDraw.Draw(img)
    for j, i in enumerate(idxs):
        name, r, c = PLANETS[i]; x = 200 + j * (880 / max(1, len(idxs) - 1)) if len(idxs) > 1 else 640
        if t > j * dur / (len(idxs) + 0.5):
            planet(d, x, 300, r * 1.6, c, ring=name == "Sao Thổ", earth=name == "Trái Đất")
            ctext(d, x, 300 + r * 1.6 + 30, name, font(FB, 28), (255, 255, 255, 255))
    rocket(d, 120 + (t / dur) * 1000, 120, t)
    return img

def t5_s3(t, dur): return planet_tour(t, dur, [0, 1, 2, 3])
def t5_s4(t, dur): return planet_tour(t, dur, [4, 5, 6, 7])

def t5_s5(t, dur):
    img = space(t); d = ImageDraw.Draw(img)
    planet(d, 640, 330, 170, (70, 140, 230), earth=True)
    rocket(d, 1000, 300 + 20 * math.sin(t), t)
    return img

TOP5 = ("chu-de-bin-du-hanh-vu-tru", [
    (6, title_card("Bin du hành vũ trụ", "Phim hoạt hình cho bé · Chủ đề khoa học", "Từ 5 đến 12 tuổi", (40, 40, 110), (110, 70, 170)), []),
    (8, t5_s1, [(0, "Bin chui vào tên lửa. Ba, hai, một, bay lên!")]),
    (8, t5_s2, [(0, "Bin: Ở giữa hệ Mặt Trời, là Mặt Trời rực rỡ."), (0.5, "Bin: Có tám hành tinh quay xung quanh Mặt Trời.")]),
    (11, t5_s3, [(0, "Bin: Sao Thủy là hành tinh gần Mặt Trời nhất."), (0.4, "Bin: Tiếp theo là Sao Kim, Trái Đất của chúng ta, và Sao Hỏa màu đỏ.")]),
    (11, t5_s4, [(0, "Bin: Sao Mộc là hành tinh lớn nhất. Sao Thổ có vành đai rất đẹp."), (0.55, "Bin: Xa nhất là Sao Thiên Vương và Sao Hải Vương.")]),
    (9, t5_s5, [(0, "Bin: Trong tám hành tinh, Trái Đất là nơi duy nhất mà ta biết là có sự sống."), (0.6, "Bin: Hãy cùng nhau giữ gìn ngôi nhà chung nhé!")]),
    (13, lesson_card(["Hệ Mặt Trời có 8 hành tinh quay quanh Mặt Trời.", "Sao Thủy gần Mặt Trời nhất, Sao Mộc lớn nhất.", "Trái Đất là ngôi nhà duy nhất của chúng ta."], (40, 40, 110), (110, 70, 170)), []),
])

# ================= T6: Lời cảm ơn =================
def worker(d, x, y, t, kind):
    if kind == "guard":
        adult(d, x, y, t, "dad"); d.chord((x - 50, y - 350, x + 50, y - 280), 180, 360, fill=(40, 60, 120, 255)); d.rectangle((x - 60, y - 318, x + 60, y - 308), fill=(40, 60, 120, 255))
    elif kind == "janitor":
        adult(d, x, y, t, "teacher"); d.line((x + 70, y - 140, x + 110, y), fill=(140, 95, 60, 255), width=8); d.polygon([(x + 90, y), (x + 140, y), (x + 125, y - 30), (x + 105, y - 30)], fill=(220, 190, 90, 255))
    else: adult(d, x, y, t, "mom")

def school(t):
    img = grad((150, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    d.rectangle((150, 160, 1130, 520), fill=(250, 220, 170, 255), outline=INK, width=3); d.polygon([(120, 160), (640, 60), (1160, 160)], fill=(210, 90, 70, 255))
    for k in range(6): d.rectangle((200 + k * 155, 220, 290 + k * 155, 300), fill=(170, 210, 240, 255), outline=INK, width=2)
    d.rectangle((580, 380, 700, 520), fill=(150, 100, 60, 255))
    d.rectangle((0, 520, W, H), fill=(190, 190, 190, 255))
    return img

def hearts(d, x, y, t, n=4):
    for k in range(n):
        hx = x + k * 30 - n * 15; hy = y - ((t * 50 + k * 25) % 100)
        d.polygon([(hx, hy + 10), (hx - 12, hy - 2), (hx - 6, hy - 12), (hx, hy - 6), (hx + 6, hy - 12), (hx + 12, hy - 2)], fill=(255, 100, 140, 255))

def t6_s1(t, dur):
    img = school(t); d = ImageDraw.Draw(img)
    worker(d, 900, 640, t, "guard"); kid(d, 560, 640, t, "happy"); bin_robot(d, 320, 640, t)
    if t > dur * 0.5: hearts(d, 820, 280, t)
    return img

def t6_s2(t, dur):
    img = school(t); d = ImageDraw.Draw(img)
    worker(d, 900, 640, t, "janitor"); kid(d, 560, 640, t, "happy", arm_up=t > dur * 0.5); bin_robot(d, 320, 640, t)
    if t > dur * 0.5: hearts(d, 860, 280, t)
    return img

def t6_s3(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    d.rounded_rectangle((420, 420, 860, 460), 10, fill=(170, 110, 70, 255))
    for x in (520, 640, 760): d.ellipse((x - 40, 400, x + 40, 430), fill=(255, 255, 255, 255)); d.ellipse((x - 25, 395, x + 25, 418), fill=(250, 230, 160, 255))
    worker(d, 300, 640, t, "mom"); kid(d, 980, 640, t, "happy")
    if t > dur * 0.4: hearts(d, 300, 260, t, 5)
    return img

def t6_s4(t, dur):
    img = school(t); d = ImageDraw.Draw(img)
    worker(d, 200, 640, t, "guard"); worker(d, 1080, 640, t, "janitor")
    kid(d, 480, 640, t, "happy", arm_up=True); kid(d, 640, 640, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True); bin_robot(d, 820, 640, t, wave=True)
    hearts(d, 640, 300, t, 6)
    return img

TOP6 = ("chu-de-loi-cam-on", [
    (6, title_card("Lời cảm ơn", "Phim hoạt hình cho bé · Chủ đề lòng biết ơn", "Từ 4 đến 12 tuổi", (240, 110, 140), (255, 180, 170)), []),
    (9, t6_s1, [(0, "Sáng nào bác bảo vệ cũng mở cổng trường, đón các bạn nhỏ."), (0.5, "An: Cháu chào bác. Cảm ơn bác đã trông trường cho chúng cháu!")]),
    (9, t6_s2, [(0, "Cô lao công quét sạch sân trường từ sáng sớm."), (0.5, "An: Cảm ơn cô ạ. Sân trường sạch đẹp quá!")]),
    (9, t6_s3, [(0, "Buổi tối, mẹ nấu cơm cho cả nhà."), (0.45, "An: Con cảm ơn mẹ. Cơm mẹ nấu ngon nhất!")]),
    (9, t6_s4, [(0, "Bin: Một lời cảm ơn rất nhỏ, nhưng làm người khác vui cả ngày."), (0.55, "Cả trường cùng nói lời cảm ơn, ai cũng mỉm cười.")]),
    (13, lesson_card(["Nói cảm ơn khi được giúp đỡ.", "Biết ơn những người làm việc vì mình mỗi ngày.", "Lời cảm ơn nhỏ, niềm vui lớn."], (240, 110, 140), (255, 180, 170)), []),
])

FILMS = {"1": TOP1, "2": TOP2, "3": TOP3, "4": TOP4, "5": TOP5, "6": TOP6}
TITLES = {"1": "Bin nhặt rác", "2": "Giọt nước và bóng đèn", "3": "Qua đường an toàn", "4": "Đôi tay sạch", "5": "Bin du hành vũ trụ", "6": "Lời cảm ơn"}
POINTS = {
    "1": ["Bỏ rác đúng nơi quy định.", "Phân loại rác, giấy, nhựa, thức ăn thừa.", "Mỗi người một tay, nơi mình sống sẽ sạch đẹp."],
    "2": ["Tắt vòi nước khi đánh răng, rửa mặt.", "Ra khỏi phòng nhớ tắt đèn, tắt quạt.", "Tiết kiệm nước và điện là bảo vệ Trái Đất."],
    "3": ["Chờ đèn, nhìn trái, nhìn phải rồi mới qua đường.", "Đi trên vạch kẻ cho người đi bộ, nắm tay người lớn.", "Đội mũ bảo hiểm, cài quai khi ngồi xe máy."],
    "4": ["Rửa tay bằng xà phòng trước khi ăn, sau khi đi vệ sinh.", "Xoa đủ lòng bàn tay, mu tay, kẽ ngón ít nhất hai mươi giây.", "Rửa sạch bằng nước và lau khô tay."],
    "5": ["Hệ Mặt Trời có tám hành tinh quay quanh Mặt Trời.", "Sao Thủy gần Mặt Trời nhất, Sao Mộc lớn nhất.", "Trái Đất là ngôi nhà duy nhất của chúng ta."],
    "6": ["Nói cảm ơn khi được giúp đỡ.", "Biết ơn những người làm việc vì mình mỗi ngày.", "Lời cảm ơn nhỏ, niềm vui lớn."],
}

def bg(seed):
    def f(total):
        path = f"/tmp/tbg_{seed}.wav"; music(path, total, seed, beat=0.36); return voice.read_wav(path) * 0.85
    return f

if __name__ == "__main__":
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
            sheet.save(f"/home/user/render/frames/top{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        name, scenes = FILMS[k]; p = POINTS[k]
        extra = {0: f"{TITLES[k]}. Phim hoạt hình cho bé.", len(scenes) - 1: f"Điều cần nhớ. Một. {p[0]} Hai. {p[1]} Ba. {p[2]}"}
        voice.render_voiced(name, scenes, sys.argv[1], subtitle, bg(int(k) * 17), extra)
