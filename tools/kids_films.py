import math, sys
from PIL import ImageDraw
from kids import *

# ===== Film 1: Bí mật an toàn (an toàn trên mạng) =====
def puzzle(x, y, w, h, t):
    def f(d):
        cols = [(255, 120, 120, 255), (120, 200, 255, 255), (255, 210, 90, 255), (140, 220, 140, 255)]
        for i in range(4):
            for j in range(3):
                d.rounded_rectangle((x + 10 + i * (w - 20) / 4, y + 10 + j * (h - 20) / 3, x + 6 + (i + 1) * (w - 20) / 4, y + 6 + (j + 1) * (h - 20) / 3), 8, fill=cols[(i + j + int(t)) % 4])
    return f

def k1_s1(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    kid(d, 520, 540, t, "happy"); bin_robot(d, 820, 540, t)
    tablet(d, 420, 370, 200, 130, lambda x, y, w, h: puzzle(x, y, w, h, t)(d))
    return img

def k1_s2(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    tablet(d, 340, 90, 600, 380, lambda x, y, w, h: None)
    if t > 0.6:
        bubble(d, 380, 130, 520, "Chào bạn! Nhà bạn ở đâu? Bạn học trường nào? Cho mình số điện thoại nhé.", "Người lạ", (120, 120, 120, 255))
    kid(d, 180, 560, t, "wow", look=6)
    return img

def k1_s3(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    kid(d, 420, 540, t, "wow"); bin_robot(d, 760, 540, t, "alert", wave=True)
    items = ["Địa chỉ nhà", "Tên trường", "Số điện thoại"]
    for i, it in enumerate(items):
        if t > 1.5 + i * 1.2:
            y = 110 + i * 70
            d.rounded_rectangle((880, y, 1220, y + 56), 16, fill=(255, 255, 255, 255), outline=(255, 90, 110, 255), width=4)
            d.text((900, y + 12), "🔒 " if False else "", font=font(FB, 28))
            d.ellipse((898, y + 14, 926, y + 42), fill=(255, 90, 110, 255)); d.text((942, y + 12), it, font=font(FB, 30), fill=INK)
    return img

def k1_s4(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    kid(d, 420, 540, t, "happy" if t > dur * 0.5 else "none"); bin_robot(d, 760, 540, t)
    return img

def k1_s5(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    mx = max(640, 1300 - t * 300)
    adult(d, mx, 560, t, "mom"); kid(d, 440, 560, t, "happy"); bin_robot(d, 900, 560, t, wave=True)
    if t > dur * 0.5:
        d.rounded_rectangle((180, 90, 560, 170), 20, fill=(255, 255, 255, 255), outline=(60, 170, 90, 255), width=5)
        d.text((210, 110), "Đã chặn người lạ", font=font(FB, 32), fill=(40, 140, 70, 255))
    return img

FILM1 = ("be-bi-mat-an-toan", [
    (6, title_card("Bí mật an toàn", "Phim hoạt hình cho bé · Robot Bin và bạn An", "Từ 4 đến 10 tuổi", (255, 130, 100), (255, 190, 120)), []),
    (8, k1_s1, [(0, "An đang chơi trò xếp hình trên máy tính bảng. Bin ngồi bên cạnh.")]),
    (9, k1_s2, [(0, "Bỗng có một tin nhắn lạ hiện lên."), (0.5, "An: Ơ, ai thế nhỉ?")]),
    (10, k1_s3, [(0, "Bin: Khoan đã An! Đừng trả lời nhé."), (0.45, "Bin: Địa chỉ nhà, tên trường và số điện thoại là bí mật an toàn của mình.")]),
    (9, k1_s4, [(0, "An: Vậy mình phải làm sao hả Bin?"), (0.45, "Bin: Không trả lời, và kể ngay cho bố mẹ nghe.")]),
    (10, k1_s5, [(0, "An chạy đi kể cho mẹ."), (0.4, "Mẹ: Con làm đúng lắm. Mẹ sẽ chặn người này ngay.")]),
    (13, lesson_card(["Không cho người lạ biết địa chỉ, tên trường, số điện thoại.", "Không gửi ảnh của mình cho người lạ.", "Thấy điều gì lạ, kể ngay với bố mẹ."], (255, 130, 100), (255, 190, 120)), []),
])

# ===== Film 2: Bin cũng có lúc sai (kiểm tra thông tin) =====
def desk(d):
    d.rectangle((250, 400, 1030, 430), fill=(170, 110, 70, 255)); d.rectangle((280, 430, 310, 560), fill=(150, 95, 60, 255)); d.rectangle((970, 430, 1000, 560), fill=(150, 95, 60, 255))

def spider(d, cx, cy, legs, t, r=40):
    for i in range(legs):
        side = -1 if i < legs / 2 else 1; k = i % (legs // 2)
        a = math.radians(-50 + k * (100 / max(1, legs // 2 - 1))) + 0.05 * math.sin(t * 6 + i)
        x1 = cx + side * r * 0.6; y1 = cy
        x2 = cx + side * (r + 50) * math.cos(a); y2 = cy + (r + 30) * math.sin(a) - 20
        x3 = x2 + side * 25; y3 = y2 + 40
        d.line((x1, y1, x2, y2, x3, y3), fill=INK, width=5, joint="curve")
    d.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=(70, 60, 80, 255))
    d.ellipse((cx - r * 0.5, cy - r * 1.4, cx + r * 0.5, cy - r * 0.5), fill=(90, 80, 100, 255))
    for dx in (-8, 8): d.ellipse((cx + dx - 5, cy - r * 1.1 - 5, cx + dx + 5, cy - r * 1.1 + 5), fill=(255, 255, 255, 255))

def k2_s1(t, dur):
    img = room(t, wall=(220, 240, 255)); d = ImageDraw.Draw(img)
    desk(d); kid(d, 470, 560, t, "none"); bin_robot(d, 820, 560, t)
    d.rounded_rectangle((560, 362, 720, 400), 6, fill=(255, 255, 255, 255), outline=INK, width=3)
    d.text((585, 367), "Bài tập", font=font(FB, 24), fill=INK)
    return img

def k2_s2(t, dur):
    img = room(t, wall=(220, 240, 255)); d = ImageDraw.Draw(img)
    desk(d); kid(d, 470, 560, t, "happy"); bin_robot(d, 820, 560, t, wave=True)
    d.rounded_rectangle((900, 80, 1200, 200), 24, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 1050, 105, "6 chân!", font(FB, 52), (30, 140, 230, 255))
    return img

def k2_s3(t, dur):
    img = room(t, wall=(220, 240, 255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle((240, 70, 1040, 470), 20, fill=(255, 250, 235, 255), outline=(170, 110, 70, 255), width=8)
    d.line((640, 70, 640, 470), fill=(200, 160, 120, 255), width=4)
    d.text((280, 100), "Sách: Thế giới loài vật", font=font(FB, 28), fill=INK)
    d.text((280, 150), "Con nhện", font=font(FB, 44), fill=(170, 70, 60, 255))
    spider(d, 840, 280, 8, t, 45)
    n = min(8, int(t / (dur * 0.7) * 8) + 1)
    for i in range(n):
        d.ellipse((280 + i * 42, 380, 316 + i * 42, 416), fill=(255, 180, 60, 255)); ctext(d, 298 + i * 42, 382, str(i + 1), font(FB, 26), INK)
    return img

def k2_s4(t, dur):
    img = room(t, wall=(220, 240, 255)); d = ImageDraw.Draw(img)
    desk(d); kid(d, 470, 560, t, "happy"); bin_robot(d, 820, 560, t, "oops")
    for i, (lab, legs, x) in enumerate([("Côn trùng: 6 chân", 6, 330), ("Nhện: 8 chân", 8, 900)]):
        if t > 1 + i * 2:
            d.rounded_rectangle((x - 200, 70, x + 200, 300), 20, fill=(255, 255, 255, 255), outline=INK, width=3)
            ctext(d, x, 85, lab, font(FB, 32), INK)
            if legs == 8: spider(d, x, 210, 8, t, 32)
            else:
                for k in range(3):
                    d.line((x - 60 + k * 40, 210, x - 80 + k * 40, 260), fill=INK, width=5); d.line((x - 60 + k * 40, 210, x - 80 + k * 40, 160), fill=INK, width=5)
                d.ellipse((x - 90, 190, x + 20, 230), fill=(90, 160, 90, 255)); d.ellipse((x + 10, 195, x + 50, 225), fill=(70, 130, 70, 255))
    return img

def k2_s5(t, dur):
    img = room(t, wall=(220, 240, 255)); d = ImageDraw.Draw(img)
    adult(d, 300, 580, t, "teacher"); kid(d, 640, 560, t, "happy"); bin_robot(d, 940, 560, t)
    return img

FILM2 = ("bin-cung-co-luc-sai", [
    (6, title_card("Bin cũng có lúc sai", "Phim hoạt hình cho bé · Robot Bin và bạn An", "Từ 6 đến 12 tuổi", (70, 150, 240), (120, 200, 255)), []),
    (8, k2_s1, [(0, "An đang làm bài tập về các loài vật."), (0.45, "An: Bin ơi, con nhện có mấy chân?")]),
    (7, k2_s2, [(0, "Bin: Dễ lắm! Con nhện có 6 chân!")]),
    (10, k2_s3, [(0, "An vẫn muốn kiểm tra lại trong sách."), (0.5, "An: Một, hai, ba... tám! Sách ghi con nhện có 8 chân mà Bin.")]),
    (10, k2_s4, [(0, "Bin: Ôi, Bin nhầm rồi!"), (0.35, "Bin: Côn trùng như con kiến có 6 chân. Còn nhện có 8 chân, nhện không phải côn trùng.")]),
    (10, k2_s5, [(0, "Cô giáo: An kiểm tra lại là rất giỏi."), (0.45, "Cô giáo: AI biết nhiều, nhưng có lúc sai. Hãy hỏi sách và người lớn nữa nhé.")]),
    (13, lesson_card(["AI rất giỏi, nhưng có lúc nói sai.", "Kiểm tra lại bằng sách, hoặc hỏi thầy cô, bố mẹ.", "Tự suy nghĩ trước khi chép câu trả lời."], (70, 150, 240), (120, 200, 255)), []),
])

# ===== Film 3: Giờ nghỉ của màn hình =====
def bed(d):
    d.rounded_rectangle((120, 400, 560, 540), 20, fill=(120, 150, 230, 255)); d.rounded_rectangle((120, 340, 170, 540), 12, fill=(160, 110, 80, 255))
    d.rounded_rectangle((180, 370, 300, 420), 18, fill=(255, 255, 255, 255))

def clock(d, x, y, hh, mm):
    d.ellipse((x - 50, y - 50, x + 50, y + 50), fill=(255, 255, 255, 255), outline=INK, width=5)
    a = math.radians((hh % 12 + mm / 60) * 30 - 90); b = math.radians(mm * 6 - 90)
    d.line((x, y, x + 26 * math.cos(a), y + 26 * math.sin(a)), fill=INK, width=6); d.line((x, y, x + 40 * math.cos(b), y + 40 * math.sin(b)), fill=INK, width=4)

def k3_s1(t, dur):
    img = room(t, night=True); d = ImageDraw.Draw(img)
    clock(d, 640, 130, 21, 30 + int(t * 2))
    kid(d, 560, 560, t, "sleepy" if int(t * 1.5) % 3 == 0 else "none"); bin_robot(d, 880, 560, t)
    tablet(d, 460, 375, 200, 130, lambda x, y, w, h: d.rectangle((x, y, x + w, y + h), fill=lerp((255, 120, 120, 255), (120, 120, 255, 255), (math.sin(t * 3) + 1) / 2)))
    return img

def k3_s2(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    kid(d, 760, 560, t, "happy", look=10); bin_robot(d, 380, 560, t, wave=True)
    sec = max(0, 20 - int(t / dur * 22))
    d.rounded_rectangle((560, 80, 840, 200), 24, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 700, 92, "Nhìn xa", font(FB, 30), INK); ctext(d, 700, 130, f"{sec} giây", font(FB, 48), (30, 140, 230, 255))
    return img

def k3_s3(t, dur):
    img = room(t, night=True); d = ImageDraw.Draw(img)
    bed(d)
    d.ellipse((190, 330, 290, 420), fill=SKIN, outline=INK, width=3); d.chord((188, 322, 292, 380), 180, 360, fill=(40, 30, 30, 255))
    d.line((220, 375, 236, 375), fill=INK, width=4); d.line((246, 375, 262, 375), fill=INK, width=4)
    for k in range(3):
        y = 300 - ((t * 30 + k * 40) % 120); d.text((300 + k * 30, y), "z", font=font(FB, 34 + k * 6), fill=(255, 255, 255, 220))
    bin_robot(d, 900, 560, t, scale=0.9)
    tablet(d, 640, 450, 160, 100)
    return img

def k3_s4(t, dur):
    img = park(t); d = ImageDraw.Draw(img)
    bx = 640 + 260 * math.sin(t * 1.4); by = 480 - abs(math.sin(t * 2.8)) * 160
    kid(d, 340, 620, t, "happy", arm_up=True); kid(d, 940, 620, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True)
    d.ellipse((bx - 26, by - 26, bx + 26, by + 26), fill=(255, 255, 255, 255), outline=INK, width=4); d.arc((bx - 26, by - 26, bx + 26, by + 26), 30, 150, fill=(255, 80, 80, 255), width=6)
    bin_robot(d, 640, 640, t, wave=True, scale=0.7)
    return img

FILM3 = ("gio-nghi-cua-man-hinh", [
    (6, title_card("Giờ nghỉ của màn hình", "Phim hoạt hình cho bé · Robot Bin và bạn An", "Từ 4 đến 12 tuổi", (130, 90, 220), (190, 140, 255)), []),
    (9, k3_s1, [(0, "Đã muộn rồi mà An vẫn xem video. Mắt An bắt đầu mỏi."), (0.5, "An: Thêm một video nữa thôi...")]),
    (11, k3_s2, [(0, "Bin: Mắt cũng cần nghỉ đấy An."), (0.35, "Bin: Cứ 20 phút xem màn hình, hãy nhìn ra xa trong 20 giây nhé.")]),
    (10, k3_s3, [(0, "Bin: Đến giờ ngủ rồi. Tắt máy và để máy ra xa giường nhé."), (0.5, "Ngủ đủ giấc giúp An khỏe mạnh và học tốt hơn.")]),
    (11, k3_s4, [(0, "Sáng hôm sau, An ra công viên chơi bóng với bạn."), (0.5, "An: Chơi ngoài trời vui hơn mình nghĩ!")]),
    (13, lesson_card(["Cứ 20 phút, nhìn ra xa 20 giây cho mắt nghỉ.", "Tắt màn hình trước giờ đi ngủ.", "Mỗi ngày dành thời gian chơi ngoài trời."], (130, 90, 220), (190, 140, 255)), []),
])

# ===== Film 4: Lời nói tử tế (bắt nạt trên mạng) =====
def post(d, x, y, t, comments):
    d.rounded_rectangle((x, y, x + 520, y + 420), 22, fill=(255, 255, 255, 255), outline=(200, 200, 215, 255), width=4)
    d.ellipse((x + 20, y + 18, x + 64, y + 62), fill=(170, 70, 190, 255)); d.text((x + 76, y + 26), "Mai", font=font(FB, 28), fill=INK)
    d.rounded_rectangle((x + 20, y + 76, x + 500, y + 216), 14, fill=(255, 230, 200, 255))
    d.text((x + 40, y + 120), "Tranh mình vẽ mèo", font=font(FB, 28), fill=(150, 90, 40, 255))
    cx, cy = x + 440, y + 150
    d.polygon([(cx - 38, cy - 20), (cx - 30, cy - 62), (cx - 8, cy - 34)], fill=(255, 170, 80, 255)); d.polygon([(cx + 38, cy - 20), (cx + 30, cy - 62), (cx + 8, cy - 34)], fill=(255, 170, 80, 255))
    d.ellipse((cx - 42, cy - 40, cx + 42, cy + 40), fill=(255, 170, 80, 255))
    for dx in (-15, 15): d.ellipse((cx + dx - 5, cy - 12, cx + dx + 5, cy - 2), fill=INK)
    d.arc((cx - 10, cy, cx + 10, cy + 14), 20, 160, fill=INK, width=3)
    for i, (who, txt, col) in enumerate(comments):
        yy = y + 232 + i * 62
        d.rounded_rectangle((x + 20, yy, x + 500, yy + 54), 14, fill=col)
        d.text((x + 36, yy + 12), f"{who}: {txt}", font=font(FR, 24), fill=INK)

MEAN = [("Bạn A", "Xấu quá haha", (255, 225, 225, 255)), ("Bạn B", "Mèo gì mà như cục đá", (255, 225, 225, 255))]
def k4_s1(t, dur):
    img = room(t, wall=(255, 235, 240)); d = ImageDraw.Draw(img)
    post(d, 380, 50, t, MEAN[:1 + int(t > dur * 0.4)])
    kid(d, 200, 600, t, "wow", shirt=(80, 170, 120, 255), look=6)
    return img

def k4_s2(t, dur):
    img = room(t, wall=(255, 235, 240)); d = ImageDraw.Draw(img)
    kid(d, 420, 560, t, "happy" if t < dur * 0.5 else "none", shirt=(80, 170, 120, 255)); bin_robot(d, 780, 560, t, "alert" if t > dur * 0.4 else "happy")
    d.rounded_rectangle((300, 90, 700, 170), 20, fill=(255, 255, 255, 255), outline=(200, 120, 0, 255), width=4)
    d.text((320, 112), "Đang viết: Haha đúng thế...", font=font(FR, 26), fill=(150, 150, 150, 255))
    return img

def k4_s3(t, dur):
    img = room(t, wall=(255, 235, 240)); d = ImageDraw.Draw(img)
    kid(d, 300, 560, t, "sad", shirt=(170, 90, 200, 255), hair="pigtails")
    d.text((240, 290), "Mai", font=font(FB, 30), fill=(170, 70, 190, 255))
    for k in range(2):
        y = 380 + ((t * 40 + k * 30) % 60); d.ellipse((280 + k * 34, y, 288 + k * 34, y + 12), fill=(120, 180, 255, 255))
    bin_robot(d, 900, 560, t)
    d.rounded_rectangle((520, 120, 1220, 230), 24, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 870, 150, "Nếu là Mai, mình thấy sao?", font(FB, 36), (30, 140, 230, 255))
    return img

def k4_s4(t, dur):
    img = room(t, wall=(255, 235, 240)); d = ImageDraw.Draw(img)
    com = [MEAN[0], MEAN[1]]
    if t > dur * 0.3: com = [("Minh", "Mèo dễ thương quá! Vẽ tiếp nhé", (225, 255, 225, 255))] + com[:1]
    post(d, 380, 50, t, com)
    if t > dur * 0.6:
        d.rounded_rectangle((920, 140, 1240, 220), 20, fill=(255, 255, 255, 255), outline=(255, 90, 110, 255), width=5)
        d.text((945, 162), "Đã báo cáo", font=font(FB, 32), fill=(220, 60, 80, 255))
    kid(d, 200, 600, t, "happy", shirt=(80, 170, 120, 255), arm_up=True)
    return img

def k4_s5(t, dur):
    img = room(t, wall=(255, 235, 240)); d = ImageDraw.Draw(img)
    adult(d, 230, 580, t, "teacher"); kid(d, 560, 560, t, "happy", shirt=(80, 170, 120, 255))
    kid(d, 800, 560, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails"); bin_robot(d, 1060, 560, t, wave=True)
    if t > dur * 0.6:
        for k in range(5):
            x = 650 + k * 30; y = 260 - ((t * 50 + k * 25) % 100)
            d.polygon([(x, y + 8), (x - 10, y - 2), (x - 5, y - 10), (x, y - 5), (x + 5, y - 10), (x + 10, y - 2)], fill=(255, 100, 140, 255))
    return img

FILM4 = ("loi-noi-tu-te", [
    (6, title_card("Lời nói tử tế", "Phim hoạt hình cho bé · Robot Bin và bạn Minh", "Từ 8 đến 15 tuổi", (40, 170, 140), (110, 210, 170), shirt=(80, 170, 120, 255)), []),
    (9, k4_s1, [(0, "Minh thấy bạn Mai đăng tranh vẽ con mèo lên nhóm lớp."), (0.4, "Mọi người bắt đầu viết những lời chê bai.")]),
    (9, k4_s2, [(0, "Minh: Viết thêm một câu cho vui thôi mà."), (0.45, "Bin: Khoan đã Minh. Câu đùa trên mạng có thể làm bạn buồn thật.")]),
    (10, k4_s3, [(0, "Ở nhà, Mai đọc những bình luận đó và bật khóc."), (0.5, "Bin: Trước khi viết, hãy tự hỏi: nếu là Mai, mình thấy sao?")]),
    (10, k4_s4, [(0, "Minh xóa câu đang viết và viết một lời khen."), (0.55, "Minh bấm báo cáo những bình luận xấu.")]),
    (10, k4_s5, [(0, "Minh kể với cô giáo. Cô nói chuyện với cả lớp."), (0.5, "Mai: Cảm ơn Minh nhé. Mình sẽ vẽ tiếp!")]),
    (13, lesson_card(["Nghĩ trước khi viết: nếu là mình, mình thấy sao?", "Không bấm thích hay chia sẻ lời chế giễu bạn.", "Thấy bạn bị bắt nạt, báo người lớn và an ủi bạn."], (40, 170, 140), (110, 210, 170)), []),
])

if __name__ == "__main__":
    films = {"1": FILM1, "2": FILM2, "3": FILM3, "4": FILM4}
    for k in sys.argv[2:]: render(films[k], sys.argv[1], int(k) * 11)
