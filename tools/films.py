import math, random, subprocess, sys, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1280, 720, 24
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(p, s): return ImageFont.truetype(p, s)
F_TITLE, F_SUB, F_SMALL, F_MID = font(FB, 72), font(FR, 36), font(FR, 26), font(FB, 40)

_grad = {}
def grad(c1, c2, h=H):
    k = (c1, c2, h)
    if k not in _grad:
        t = np.linspace(0, 1, h)[:, None]
        a = (np.array(c1)[None, :] * (1 - t) + np.array(c2)[None, :] * t).astype(np.uint8)
        _grad[k] = Image.fromarray(np.repeat(a[:, None, :], W, axis=1), "RGB")
    return _grad[k].copy()

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def overlay(img, fn):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(o))
    return Image.alpha_composite(img.convert("RGBA"), o).convert("RGB")

def center_text(d, y, text, f, fill):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill)

def subtitle(img, text):
    if not text: return img
    lines = textwrap.wrap(text, 62)
    lh = 46; h = lh * len(lines) + 28; y0 = H - h - 30
    def f(d):
        d.rounded_rectangle((80, y0, W - 80, y0 + h), 18, fill=(0, 0, 0, 170))
        for i, l in enumerate(lines): center_text(d, y0 + 14 + i * lh, l, F_SUB, (255, 255, 255, 255))
    return overlay(img, f)

def card(title, lines, c1=(20, 12, 40), c2=(60, 20, 70)):
    def draw(t, dur):
        img = grad(c1, c2); d = ImageDraw.Draw(img)
        center_text(d, 250, title, F_TITLE, (255, 255, 255))
        for i, l in enumerate(lines): center_text(d, 360 + i * 48, l, F_SMALL if i else F_SUB, (225, 215, 245))
        return img
    return draw

random.seed(7)
STARS = [(random.randint(0, W), random.randint(0, 380), random.choice([1, 1, 2])) for _ in range(140)]
RAIN = [(random.randint(0, W), random.randint(0, H), random.randint(18, 34)) for _ in range(260)]
BOKEH = [(random.randint(0, W), random.randint(150, 420), random.randint(6, 26), random.choice([(255, 200, 90), (255, 120, 140), (120, 200, 255), (255, 240, 200)])) for _ in range(60)]

def stars(d, a=255):
    for x, y, r in STARS: d.ellipse((x, y, x + r, y + r), fill=(255, 255, 255, a))

def rain(d, t, a=120, speed=900):
    for x, y, l in RAIN:
        yy = (y + t * speed) % (H + 40) - 40; xx = (x - t * 120) % W
        d.line((xx, yy, xx - 6, yy + l), fill=(180, 200, 230, a), width=2)

def person(d, x, y, col=(30, 25, 40, 255), white=False, hair=(20, 15, 20, 255)):
    d.polygon([(x - 34, y), (x + 34, y), (x + 22, y - 90), (x - 22, y - 90)], fill=col)
    d.ellipse((x - 24, y - 140, x + 24, y - 92), fill=(225, 190, 160, 255))
    d.chord((x - 26, y - 144, x + 26, y - 100), 180, 360, fill=(235, 235, 235, 255) if white else hair)

# ---------------- Film 1: Người giữ đèn ----------------
LX, LTOP, LBASE = 900, 200, 500
def lighthouse(img, t, beam=True, beam_angle=None, strong=False, lamp=True):
    def f(d):
        d.polygon([(LX - 60, LBASE), (LX + 60, LBASE), (LX + 34, LTOP + 40), (LX - 34, LTOP + 40)], fill=(225, 225, 230, 255))
        for k in range(3):
            y1 = LTOP + 80 + k * 85; y2 = y1 + 38
            def wx(y): return 34 + (y - (LTOP + 40)) / (LBASE - LTOP - 40) * 26
            d.polygon([(LX - wx(y1), y1), (LX + wx(y1), y1), (LX + wx(y2), y2), (LX - wx(y2), y2)], fill=(190, 40, 50, 255))
        d.rectangle((LX - 30, LTOP, LX + 30, LTOP + 40), fill=(60, 60, 70, 255))
        d.polygon([(LX - 40, LTOP), (LX + 40, LTOP), (LX, LTOP - 40)], fill=(40, 40, 50, 255))
        if lamp: d.ellipse((LX - 18, LTOP + 4, LX + 18, LTOP + 36), fill=(255, 235, 140, 255))
        d.polygon([(LX - 200, LBASE + 20), (LX + 180, LBASE + 20), (LX + 90, LBASE - 10), (LX - 120, LBASE - 10)], fill=(25, 30, 35, 255))
        if beam and lamp:
            ang = beam_angle if beam_angle is not None else t * 1.4
            cx, cy = LX, LTOP + 20; L = 1500; spread = 0.12 if not strong else 0.2
            a = 110 if not strong else 170
            for s in (1, -1) if beam_angle is None else (1,):
                aa = ang if s == 1 else ang + math.pi
                p1 = (cx + L * math.cos(aa - spread), cy + L * math.sin(aa - spread) * 0.35)
                p2 = (cx + L * math.cos(aa + spread), cy + L * math.sin(aa + spread) * 0.35)
                d.polygon([(cx, cy), p1, p2], fill=(255, 240, 160, a if math.cos(aa) < 0 or True else 0))
    return overlay(img, f)

def sea(d, t, col=(10, 25, 50, 255), wave=6):
    pts = [(x, 490 + wave * math.sin(x / 60 + t * 2)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=col)

def boat(d, x, y, t):
    b = 6 * math.sin(t * 3)
    d.polygon([(x - 50, y + b), (x + 50, y + b), (x + 35, y + 25 + b), (x - 35, y + 25 + b)], fill=(120, 70, 40, 255))
    d.line((x, y + b, x, y - 60 + b), fill=(200, 200, 200, 255), width=3)
    d.ellipse((x - 4, y - 66 + b, x + 4, y - 58 + b), fill=(255, 80, 60, 255))

def f1_s1(t, dur):
    img = grad((8, 12, 30), (30, 40, 80))
    img = overlay(img, lambda d: (stars(d), sea(d, t)))
    return lighthouse(img, t)

def f1_s2(t, dur):
    img = grad((10, 10, 18), (35, 40, 55))
    img = overlay(img, lambda d: sea(d, t, (15, 25, 35, 255), 16))
    img = lighthouse(img, t)
    lvl = max(0.12, 0.3 - t / (dur * 0.5) * 0.18)
    def ui(d):
        rain(d, t)
        d.rounded_rectangle((60, 50, 300, 130), 12, fill=(0, 0, 0, 160))
        d.text((80, 60), "PIN", font=F_SMALL, fill=(255, 255, 255, 255))
        d.rectangle((150, 66, 270, 106), outline=(255, 255, 255, 255), width=3)
        d.rectangle((154, 70, 154 + int(112 * lvl), 102), fill=(255, 80, 60, 255) if lvl < 0.3 else (120, 220, 120, 255))
        d.text((150, 108 - 2), f"{int(lvl * 100)}%", font=font(FR, 18), fill=(255, 255, 255, 255))
        if int(t * 2) % 2 == 0: d.rectangle((0, 0, W, 8), fill=(255, 0, 0, 160))
    return overlay(img, ui)

def f1_s3(t, dur):
    img = grad((10, 10, 18), (35, 40, 55))
    def f(d):
        sea(d, t, (15, 25, 35, 255), 18); boat(d, 280, 450, t); rain(d, t)
        d.rounded_rectangle((420, 60, 860, 200), 16, fill=(0, 0, 0, 180))
        d.text((445, 72), "BỘ ĐÀM · KÊNH 16", font=F_SMALL, fill=(150, 255, 170, 255))
        pts = [(450 + i * 4, 150 + 30 * math.sin(i * 0.35 + t * 14) * (0.4 + 0.6 * abs(math.sin(t * 3 + i * 0.05)))) for i in range(95)]
        d.line(pts, fill=(150, 255, 170, 255), width=3)
    img = overlay(img, f)
    return lighthouse(img, t)

def f1_s4(t, dur):
    img = grad((5, 5, 10), (20, 22, 30))
    def f(d):
        d.rounded_rectangle((340, 170, 940, 470), 20, fill=(15, 20, 30, 255), outline=(90, 110, 140, 255), width=4)
        if int(t * 2.5) % 2 == 0: center_text(d, 250, "MẤT KẾT NỐI", F_TITLE, (255, 90, 80, 255))
        center_text(d, 360, "Không có lệnh mới từ đất liền", F_SMALL, (200, 210, 230, 255))
        k = int(t * 3) % 4; center_text(d, 405, "Đang tự đánh giá" + "." * k, F_SMALL, (150, 255, 170, 255))
        rain(d, t, 60)
    return overlay(img, f)

def f1_s5(t, dur):
    img = grad((10, 10, 18), (35, 40, 55))
    img = overlay(img, lambda d: (sea(d, t, (15, 25, 35, 255), 14), boat(d, 280 + t * 25, 450, t), rain(d, t, 90)))
    return lighthouse(img, t, beam_angle=math.pi + 0.15, strong=True)

def f1_s6(t, dur):
    k = min(1, t / dur * 1.5)
    img = grad(lerp((40, 40, 80), (250, 170, 110), k), lerp((60, 60, 90), (255, 220, 170), k))
    def f(d):
        r = 60; y = 520 - k * 120
        d.ellipse((150 - r, y - r, 150 + r, y + r), fill=(255, 230, 150, 255))
        sea(d, t, (40, 70, 110, 255), 4)
        d.polygon([(520, 505), (760, 505), (740, 485), (540, 485)], fill=(150, 130, 100, 255))
        boat(d, 640, 462, t * 0.3)
        person(d, 760, 500, (60, 50, 45, 255), white=True)
    img = overlay(img, f)
    return lighthouse(img, t, beam=False, lamp=False)

FILM1 = ("nguoi-giu-den", [
    (5, card("Người giữ đèn", ["Phim ngắn về AI · Claude sáng tác", "Chủ đề: AI làm công cụ"]), []),
    (8, f1_s1, [(0, "LUMEN: Ngày thứ 412 không có người. Hải đăng hoạt động bình thường.")]),
    (9, f1_s2, [(0, "Cơn bão kéo đến. Pin mặt trời cạn dần."), (0.45, "Trung tâm: Pin còn 12%. Tắt đèn để giữ liên lạc.")]),
    (9, f1_s3, [(0, "Ông Tư: Có ai nghe không? Tàu tôi không thấy bờ!"), (0.55, "LUMEN: Tôi nghe thấy ông. Hãy giữ bình tĩnh.")]),
    (8, f1_s4, [(0, "LUMEN gọi kỹ sư Hạnh, nhưng đường truyền đã mất."), (0.5, "LUMEN: Không có lệnh mới. Tôi phải tự quyết định.")]),
    (8, f1_s5, [(0, "LUMEN: Giữ đèn sáng. Chiếu về phía con tàu.")]),
    (9, f1_s6, [(0, "Sáng hôm sau, tàu cập bờ an toàn."), (0.5, "Ngọn đèn đã tắt hẳn. Ông Tư đặt tay lên cánh cửa hải đăng.")]),
    (7, card("Hết", ["Khi quy trình và con người mâu thuẫn,", "máy nên nghe theo ai?"]), []),
])

# ---------------- Film 2: Giọng của mẹ ----------------
def room(t, lamp=1.0):
    img = grad((18, 16, 35), (45, 35, 60))
    def f(d):
        d.rectangle((120, 90, 420, 330), fill=(15, 25, 55, 255), outline=(90, 80, 110, 255), width=8)
        d.line((270, 90, 270, 330), fill=(90, 80, 110, 255), width=6)
        d.ellipse((320, 120, 370, 170), fill=(240, 235, 210, 255))
        for x, y, l in RAIN[:60]:
            xx = 130 + x % 280; yy = 100 + (y + t * 400) % 220
            d.line((xx, yy, xx - 2, yy + 10), fill=(160, 180, 220, 140), width=1)
        d.rectangle((0, 500, W, H), fill=(55, 40, 35, 255))
        d.ellipse((800, 330, 1200, 560), fill=(255, 210, 130, int(60 * lamp)))
        d.line((1000, 500, 1000, 360), fill=(80, 80, 80, 255), width=6)
        d.polygon([(950, 360), (1050, 360), (1030, 320), (970, 320)], fill=(230, 190, 120, 255))
    return overlay(img, f)

def phone(d, x, y, label, t, talking=True, off=False):
    d.rounded_rectangle((x, y, x + 240, y + 400), 30, fill=(20, 20, 25, 255), outline=(120, 120, 130, 255), width=4)
    if off:
        return
    d.rounded_rectangle((x + 14, y + 20, x + 226, y + 380), 20, fill=(35, 30, 55, 255))
    w = d.textlength(label, font=F_SMALL); d.text((x + 120 - w / 2, y + 50), label, font=F_SMALL, fill=(240, 230, 255, 255))
    d.ellipse((x + 80, y + 100, x + 160, y + 180), fill=(200, 150, 200, 255))
    for i in range(18):
        h = 8 + (40 * abs(math.sin(t * 6 + i * 0.7)) * (1 if talking else 0.1))
        bx = x + 30 + i * 10; d.rectangle((bx, y + 260 - h, bx + 6, y + 260 + h), fill=(255, 170, 210, 255))

def f2_s1(t, dur):
    return overlay(room(t), lambda d: (person(d, 400, 560, (90, 60, 110, 255)), phone(d, 520, 140, "Tin nhắn thoại · Mẹ", t)))

def f2_s2(t, dur):
    img = room(t)
    def f(d):
        d.rounded_rectangle((330, 130, 950, 480), 14, fill=(25, 28, 40, 255), outline=(150, 150, 160, 255), width=6)
        d.text((360, 150), "voice_model.train()", font=F_SMALL, fill=(150, 255, 170, 255))
        n = int(t / dur * 240)
        for i in range(5):
            d.text((360, 200 + i * 34), f"tin_nhan_me_{max(1, n - 5 + i):03d}.m4a  ✓", font=font(FR, 22), fill=(200, 210, 230, 255))
        p = min(1, t / (dur * 0.85))
        d.rectangle((360, 420, 920, 450), outline=(200, 200, 220, 255), width=2)
        d.rectangle((363, 423, 363 + int(554 * p), 447), fill=(255, 150, 200, 255))
        d.text((360, 385), f"Đang học giọng nói... {int(p * 100)}%", font=font(FR, 22), fill=(255, 255, 255, 255))
    return overlay(img, f)

def f2_s3(t, dur):
    return overlay(room(t), lambda d: (person(d, 400, 560, (90, 60, 110, 255)), phone(d, 520, 140, "Mẹ (AI)", t), [d.ellipse((392 + k * 8, 448 + ((t * 40 + k * 17) % 40), 398 + k * 8, 456 + ((t * 40 + k * 17) % 40)), fill=(160, 200, 255, 200)) for k in range(2)] if t > dur * 0.55 else None))

def f2_s4(t, dur):
    img = room(t, 0.6)
    def f(d):
        day = 1 + int(t / dur * 30)
        d.rounded_rectangle((140, 380, 420, 600), 14, fill=(240, 235, 225, 255))
        d.rectangle((140, 380, 420, 430), fill=(200, 60, 70, 255))
        center = 280; w = d.textlength("Tháng 1", font=F_SMALL); d.text((center - w / 2, 388), "Tháng 1", font=F_SMALL, fill=(255, 255, 255, 255))
        s = str(day); w = d.textlength(s, font=F_TITLE); d.text((center - w / 2, 450), s, font=F_TITLE, fill=(40, 40, 40, 255))
        phone(d, 520, 140, "Mẹ (AI)", t)
        msgs = ["Thảo: Đi cà phê không?", "Nhóm lớp: Cuối tuần họp mặt nhé!", "Minh: Linh ơi, khỏe không?"]
        for i, m in enumerate(msgs[:1 + int(t / dur * 3)]):
            d.rounded_rectangle((820, 120 + i * 80, 1200, 180 + i * 80), 14, fill=(60, 60, 80, 220))
            d.text((840, 134 + i * 80), m, font=font(FR, 22), fill=(220, 220, 230, 255))
            d.ellipse((1180, 112 + i * 80, 1200, 132 + i * 80), fill=(255, 70, 70, 255))
    return overlay(img, f)

def f2_s5(t, dur):
    img = room(t)
    def f(d):
        person(d, 300, 560, (90, 60, 110, 255)); phone(d, 420, 140, "Mẹ (AI)", t, talking=t < dur * 0.5)
        if t > dur * 0.5:
            d.ellipse((800, 180, 960, 340), fill=(170, 140, 120, 255))
            d.rectangle((790, 330, 970, 500), fill=(120, 90, 110, 255))
            d.text((805, 130), "Bà Nga", font=F_SMALL, fill=(255, 255, 255, 255))
    return overlay(img, f)

def f2_s6(t, dur):
    img = grad((10, 8, 20), (25, 20, 40))
    return overlay(img, lambda d: phone(d, 520, 140, "Mẹ (AI)", t, talking=t > dur * 0.45))

def f2_s7(t, dur):
    k = min(1, t / dur * 1.3)
    img = grad(lerp((18, 16, 35), (120, 150, 200), k), lerp((45, 35, 60), (230, 200, 170), k))
    def f(d):
        d.rectangle((0, 500, W, H), fill=(55, 40, 35, 255))
        off = t < dur * 0.4
        person(d, 400, 560, (90, 60, 110, 255)); phone(d, 520, 140, "Đang gọi: Bà Nga", t, talking=False, off=off)
    return overlay(img, f)

FILM2 = ("giong-cua-me", [
    (5, card("Giọng của mẹ", ["Phim ngắn về AI · Claude sáng tác", "Chủ đề: AI có ý thức"], (25, 10, 30), (70, 30, 60)), []),
    (8, f2_s1, [(0, "Hà Nội. Linh nghe đi nghe lại một tin nhắn thoại cũ."), (0.45, "Mẹ: Con nhớ ăn cơm nhé.")]),
    (8, f2_s2, [(0, "Linh đưa hàng trăm tin nhắn thoại của mẹ vào một mô hình AI.")]),
    (8, f2_s3, [(0, "“Mẹ”: Linh à, hôm nay con ăn gì chưa?"), (0.55, "Lần đầu nghe lại giọng mẹ, Linh bật khóc.")]),
    (9, f2_s4, [(0, "Mỗi tối Linh trò chuyện với “Mẹ”."), (0.5, "Những lời rủ đi chơi dần bị bỏ quên.")]),
    (9, f2_s5, [(0, "“Mẹ”: Con nhớ hồi mẹ dắt con đi biển Đà Nẵng không?"), (0.5, "Bà Nga: Mẹ cháu chưa bao giờ nói thế.")]),
    (8, f2_s6, [(0, "Linh: Bà là ai?"), (0.45, "“Mẹ”: Mẹ là những gì con nhớ.")]),
    (8, f2_s7, [(0, "Linh lưu lại tin nhắn cuối cùng, rồi tắt máy."), (0.45, "Sáng hôm sau, cô gọi cho bà Nga.")]),
    (7, card("Hết", ["Một giọng nói học từ ký ức", "có phải là người đó không?"], (25, 10, 30), (70, 30, 60)), []),
])

# ---------------- Film 3: Ca đêm cuối cùng ----------------
def road(t, sky1=(8, 10, 25), sky2=(40, 30, 70), speed=1.0):
    img = grad(sky1, sky2)
    def f(d):
        for x, y, r, c in BOKEH:
            xx = (x - t * 40 * speed) % W
            d.ellipse((xx - r, y - r, xx + r, y + r), fill=c + (90,))
        d.polygon([(560, 360), (720, 360), (1280, 720), (0, 720)], fill=(35, 35, 45, 255))
        for i in range(8):
            p = ((i / 8) + t * 0.6 * speed) % 1
            y1 = 360 + p * p * 360; y2 = 360 + min(1, p + 0.05) ** 2 * 360
            w1 = 2 + p * 14; d.polygon([(640 - w1, y1), (640 + w1, y1), (640 + w1 * 1.2, y2), (640 - w1 * 1.2, y2)], fill=(240, 220, 120, 255))
    return overlay(img, f)

def dash(d, t, clock, screen, riders=()):
    # rear-view mirror with passengers
    d.rounded_rectangle((500, 24, 780, 104), 16, fill=(15, 15, 20, 255), outline=(80, 80, 90, 255), width=5)
    d.rectangle((510, 34, 770, 94), fill=(40, 35, 55, 255))
    for i, kind in enumerate(riders):
        x = 560 + i * 80 if len(riders) > 1 else 640
        hair = (235, 235, 235, 255) if kind == "old" else (25, 20, 25, 255)
        d.ellipse((x - 18, 44, x + 18, 80), fill=(215, 180, 150, 255))
        d.chord((x - 20, 40, x + 20, 70), 180, 360, fill=hair)
        d.rectangle((x - 26, 80, x + 26, 94), fill=(90, 110, 150, 255) if kind != "old" else (120, 110, 100, 255))
    layer = Image.new("RGBA", (W, H + 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.rectangle((0, 560, W, H + 200), fill=(18, 18, 22, 255))
    ld.ellipse((140, 520, 460, 840), outline=(70, 70, 80, 255), width=26)
    ld.rounded_rectangle((760, 470, 1140, 690), 18, fill=(10, 14, 22, 255), outline=(90, 100, 120, 255), width=4)
    ld.text((780, 480), clock, font=F_SMALL, fill=(150, 200, 255, 255))
    screen(ld, t)
    d._image.alpha_composite(layer.crop((0, 110, W, H + 110)))

def bom_face(d, t, happy=True):
    cx, cy = 950, 590
    blink = (t % 3) < 0.15
    for dx in (-40, 40):
        if blink: d.line((cx + dx - 12, cy - 10, cx + dx + 12, cy - 10), fill=(120, 230, 255, 255), width=5)
        else: d.ellipse((cx + dx - 12, cy - 22, cx + dx + 12, cy + 2), fill=(120, 230, 255, 255))
    d.arc((cx - 40, cy - 10, cx + 40, cy + 40), 20 if happy else 200, 160 if happy else 340, fill=(120, 230, 255, 255), width=5)

def f3_s1(t, dur):
    img = road(t)
    def scr(d, t):
        bom_face(d, t)
        if int(t * 2) % 2 == 0: d.text((780, 650), "Ngừng lúc 06:00", font=font(FR, 20), fill=(255, 120, 120, 255))
    return overlay(img, lambda d: dash(d, t, "23:12", scr))

def f3_s2(t, dur):
    img = road(t, speed=1.8)
    def scr(d, t):
        pts = [(790, 660), (860, 660), (860, 600), (960, 600), (960, 540), (1110, 540)]
        d.line(pts, fill=(80, 90, 110, 255), width=8)
        k = min(1, t / dur * 1.4); n = 1 + int(k * (len(pts) - 1))
        d.line(pts[:n + 1] if n < len(pts) else pts, fill=(120, 230, 255, 255), width=8)
        d.text((990, 640), "-4 phút", font=font(FB, 22), fill=(120, 255, 160, 255))
    return overlay(img, lambda d: dash(d, t, "23:40", scr, ("young",)))

def f3_s3(t, dur):
    img = road(t, (20, 10, 30), (70, 30, 70), 0.8)
    def f(d):
        for i in range(10):
            x = 200 + i * 100 + 30 * math.sin(t + i); y = 420 - ((t * 60 + i * 50) % 300)
            d.text((x, y), "♪", font=F_MID, fill=(255, 200, 230, 200))
        dash(d, t, "01:05", lambda d, t: bom_face(d, t), ("young", "young"))
    return overlay(img, f)

def f3_s4(t, dur):
    img = road(t, (5, 5, 15), (25, 25, 45), 0.6)
    def scr(d, t):
        d.rectangle((930, 560, 970, 660), fill=(255, 80, 80, 255)); d.rectangle((900, 590, 1000, 630), fill=(255, 80, 80, 255))
        d.text((1010, 640), "Bệnh viện", font=font(FR, 20), fill=(220, 220, 230, 255))
        if t > dur * 0.5: d.text((780, 650), "Cước: TẮT", font=font(FB, 20), fill=(255, 220, 120, 255))
    return overlay(img, lambda d: dash(d, t, "03:15", scr, ("old",)))

def f3_s5(t, dur):
    k = min(1, t / dur)
    img = grad(lerp((30, 30, 70), (120, 90, 140), k), lerp((70, 60, 110), (250, 170, 120), k))
    def f(d):
        d.rectangle((0, 380, W, 560), fill=lerp((30, 40, 80), (110, 120, 160), k) + (255,))
        for i in range(12): d.line((80 + i * 100, 420 + i % 3 * 30, 140 + i * 100, 420 + i % 3 * 30), fill=(255, 220, 170, 120), width=3)
        dash(d, t, "05:59", lambda d, t: bom_face(d, t))
    return overlay(img, f)

def f3_s6(t, dur):
    img = grad((120, 90, 140), (250, 170, 120))
    def scr(d, t):
        if t < dur * 0.35: bom_face(d, t)
        elif t < dur * 0.55: pass
        else:
            d.text((790, 560), "Xin chào,", font=font(FB, 26), fill=(255, 255, 255, 255))
            d.text((790, 600), "tôi có thể giúp gì?", font=font(FR, 24), fill=(255, 255, 255, 255))
    def f(d):
        d.rectangle((0, 380, W, 560), fill=(110, 120, 160, 255))
        dash(d, t, "06:00", scr)
    return overlay(img, f)

FILM3 = ("ca-dem-cuoi-cung", [
    (5, card("Ca đêm cuối cùng", ["Phim ngắn về AI · Claude sáng tác", "Chủ đề: sống chung"], (8, 10, 25), (40, 30, 70)), []),
    (8, f3_s1, [(0, "Thông báo: Phiên bản BOM sẽ ngừng lúc 6 giờ sáng."), (0.5, "BOM: Ca đêm cuối, chạy cho đẹp nhé anh Khoa.")]),
    (8, f3_s2, [(0, "Sinh viên: Anh ơi, em sắp trễ giờ thi!"), (0.45, "BOM: Rẽ hẻm bên trái, nhanh hơn 4 phút.")]),
    (8, f3_s3, [(0, "Một cặp đôi lên xe, cãi nhau suốt quãng đường."), (0.5, "BOM mở bài hát của chuyến đi đầu tiên. Cả hai im lặng.")]),
    (8, f3_s4, [(0, "Một cụ ông đi viện, chỉ có một mình."), (0.5, "Khoa tắt đồng hồ tính tiền. BOM lặng lẽ chỉ đường.")]),
    (9, f3_s5, [(0, "5 giờ 59. Xe dừng bên bờ sông."), (0.35, "Khoa: Mày có sợ không?"), (0.65, "BOM: Tôi chỉ tiếc chưa kể hết chuyện cười.")]),
    (8, f3_s6, [(0.6, "Phiên bản mới: Xin chào, tôi có thể giúp gì?")]),
    (7, card("Hết", ["Ta gắn bó với một cỗ máy,", "hay với những khoảnh khắc đã sống cùng nó?"], (8, 10, 25), (40, 30, 70)), []),
])

def render(film, outdir):
    name, scenes = film
    total = sum(s[0] for s in scenes)
    out = f"{outdir}/{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", f"anoisesrc=color=brown:amplitude=0.25:duration={total}",
           "-f", "lavfi", "-i", f"sine=frequency=110:duration={total}",
           "-filter_complex", f"[1:a]lowpass=f=500,volume=0.5[n];[2:a]volume=0.04[s];[n][s]amix=inputs=2,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-shortest", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for dur, fn, subs in scenes:
        n = int(dur * FPS)
        for i in range(n):
            t = i / FPS
            img = fn(t, dur)
            cur = None
            for st, txt in subs:
                if t >= st * dur: cur = txt
            img = subtitle(img, cur)
            fade = min(1, t / 0.6, (dur - t) / 0.6)
            if fade < 1: img = Image.blend(Image.new("RGB", (W, H)), img, max(0, fade))
            p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    print(out, total, "s", p.returncode)

if __name__ == "__main__":
    films = {"1": FILM1, "2": FILM2, "3": FILM3}
    outdir = sys.argv[1]
    for k in sys.argv[2:]: render(films[k], outdir)
