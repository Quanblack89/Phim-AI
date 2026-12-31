import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import voice

def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def paste_rot(img, lay, angle, cx, cy):
    r = lay.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)
    return Image.alpha_composite(img, r)

def dizzy_eyes(d, x, y, t, s=1.0):
    for dx in (-22, 22):
        cx, cy = x + dx * s, y - 182 * s
        pts = [(cx + (2 + k * 0.9) * math.cos(k * 0.6 + t * 10), cy + (2 + k * 0.9) * math.sin(k * 0.6 + t * 10)) for k in range(14)]
        d.line(pts, fill=(110, 235, 255, 255), width=3)

def stars_around(d, x, y, t, n=4):
    for k in range(n):
        a = t * 4 + k * 2 * math.pi / n
        sx, sy = x + 70 * math.cos(a), y + 20 * math.sin(a)
        d.polygon([(sx, sy - 12), (sx + 4, sy - 4), (sx + 12, sy), (sx + 4, sy + 4), (sx, sy + 12), (sx - 4, sy + 4), (sx - 12, sy), (sx - 4, sy - 4)], fill=(255, 220, 60, 255))

# ================= Funny 1: Bin nấu ăn =================
def kitchen(t):
    img = grad((255, 245, 220), (255, 225, 190)); d = ImageDraw.Draw(img)
    for x in range(0, W, 64):
        for y in range(0, 300, 64): d.rectangle((x + 2, y + 2, x + 62, y + 62), outline=(240, 220, 190, 255), width=2)
    d.rectangle((0, 420, W, 470), fill=(200, 140, 90, 255)); d.rectangle((0, 470, W, H), fill=(230, 190, 140, 255))
    d.rounded_rectangle((60, 300, 360, 420), 10, fill=(180, 180, 190, 255), outline=INK, width=3)
    for cx in (140, 280): d.ellipse((cx - 45, 340, cx + 45, 380), fill=(60, 60, 70, 255))
    return img

def egg(d, x, y, r=18, cracked=False):
    if cracked:
        d.ellipse((x - r * 1.6, y - r * 0.8, x + r * 1.6, y + r * 0.8), fill=(255, 255, 255, 255), outline=(220, 220, 220, 255))
        d.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), fill=(255, 200, 40, 255))
    else:
        d.ellipse((x - r * 0.8, y - r, x + r * 0.8, y + r), fill=(255, 250, 235, 255), outline=(200, 180, 150, 255), width=2)

random.seed(5)
EGGPILE = [(random.uniform(-1, 1), random.uniform(0, 1)) for _ in range(160)]

def eggs_pile(d, cx, base, n):
    for i in range(min(n, len(EGGPILE))):
        u, v = EGGPILE[i]
        h = (i / 160) ** 0.6
        x = cx + u * (170 - 120 * h); y = base - h * 260 - v * 10
        egg(d, x, y, 16)

def f1_s1(t, dur):
    img = kitchen(t); d = ImageDraw.Draw(img)
    kid(d, 520, 600, t, "happy"); bin_robot(d, 860, 600, t)
    return img

def f1_s2(t, dur):
    img = kitchen(t); d = ImageDraw.Draw(img)
    bin_robot(d, 860, 600, t, wave=True)
    n = int((t / dur) ** 1.5 * 160)
    eggs_pile(d, 560, 470, n)
    kid(d, 250, 600, t, "wow" if n > 40 else "happy")
    d.rounded_rectangle((960, 70, 1230, 170), 22, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 1095, 90, f"{n} quả", font(FB, 50), (30, 140, 230, 255))
    return img

def f1_s3(t, dur):
    img = kitchen(t); d = ImageDraw.Draw(img)
    eggs_pile(d, 560, 470, 160)
    kid(d, 250, 600, t, "wow")
    # flying egg lands on Bin's head
    p = min(1, t / (dur * 0.45))
    ex = 560 + (860 - 560) * p; ey = 200 - math.sin(p * math.pi) * 180 + (p * 160 if p >= 1 else 0)
    if p < 1:
        bin_robot(d, 860, 600, t, "happy"); egg(d, ex, ey, 22)
    else:
        bin_robot(d, 860, 600, t, "oops")
        b = 6 * math.sin(t * 3)
        egg(d, 860, 600 - 232 + b, 30, cracked=True)
        for k in range(3): d.ellipse((828 + k * 26, 600 - 215 + b + k * 6, 840 + k * 26, 600 - 195 + b + k * 6 + (t * 20 % 15)), fill=(255, 210, 60, 255))
    return img

def f1_s4(t, dur):
    img = kitchen(t); d = ImageDraw.Draw(img)
    adult(d, 330, 620, t, "mom"); kid(d, 600, 600, t, "happy"); bin_robot(d, 900, 600, t, "oops")
    b = 6 * math.sin(t * 3); egg(d, 900, 600 - 232 + b, 30, cracked=True)
    if t > dur * 0.45:
        d.ellipse((140, 385, 280, 425), fill=(250, 250, 250, 255), outline=INK, width=3)
        egg(d, 185, 402, 14, cracked=True); egg(d, 235, 404, 14, cracked=True)
    return img

FUNNY1 = ("hai-bin-nau-an", [
    (5, title_card("Bin nấu ăn", "Phim hoạt hình hài · Robot Bin và bạn An", "Cho cả nhà", (255, 160, 60), (255, 210, 110)), []),
    (8, f1_s1, [(0, "An: Bin ơi, làm cho mình trứng ốp la nhé. Nhiều nhiều vào!"), (0.6, "Bin: Rõ! Nhiều nhiều vào!")]),
    (9, f1_s2, [(0, "Bin chiên một quả, hai quả, mười quả, năm mươi quả..."), (0.6, "An: Bin ơi, đủ rồi, đủ rồi!")]),
    (8, f1_s3, [(0, "Bin: Quả thứ một trăm sáu mươi, bay nào!"), (0.55, "Ối! Quả trứng rơi trúng ngay đầu Bin.")]),
    (10, f1_s4, [(0, "Bin: Bin chỉ làm đúng lời An nói thôi mà."), (0.45, "Mẹ: Lần sau nói rõ là hai quả nhé. Còn lại, cả nhà ăn trứng cả tuần!")]),
    (6, title_card("Hết", "Nhớ nói rõ ràng khi nhờ AI nhé!", "Cười một cái nào", (255, 160, 60), (255, 210, 110)), []),
])

# ================= Funny 2: Bin học nhảy =================
def disco(t, on=False):
    img = room(t, night=on, wall=(235, 225, 255)); d = ImageDraw.Draw(img)
    if on:
        for k in range(6):
            a = t * 2 + k
            x = 640 + 700 * math.cos(a); d.polygon([(640, 0), (x - 80, H), (x + 80, H)], fill=[(255, 80, 120, 60), (80, 200, 255, 60), (255, 230, 60, 60)][k % 3])
        d.ellipse((610, 10, 670, 70), fill=(220, 220, 230, 255), outline=INK, width=3)
    return img

def f2_s1(t, dur):
    img = disco(t); d = ImageDraw.Draw(img)
    tablet(d, 480, 150, 320, 220, lambda x, y, w, h: kid(d, x + w / 2, y + h - 5, t * 3, "happy", arm_up=True, scale=0.75))
    bin_robot(d, 900, 600, t); kid(d, 280, 600, t, "happy")
    return img

def f2_s2(t, dur):
    img = disco(t, on=True)
    lay = layer(); d = ImageDraw.Draw(lay)
    x = 640 + 180 * math.sin(t * 3)
    bin_robot(d, x, 620, t * 3, "happy", wave=True)
    ang = 25 * math.sin(t * 6)
    img = paste_rot(img, lay, ang, x, 500)
    d2 = ImageDraw.Draw(img); kid(d2, 200, 620, t, "happy", arm_up=True)
    return img

def f2_s3(t, dur):
    img = disco(t, on=True)
    lay = layer(); d = ImageDraw.Draw(lay)
    spin = (t / dur) ** 2 * 2000
    x = 640; y = 620 - abs(math.sin(t * 5)) * 120 * (t / dur)
    bin_robot(d, x, y, t, "happy", wave=True)
    img = paste_rot(img, lay, spin, x, y - 130)
    d2 = ImageDraw.Draw(img); kid(d2, 200, 620, t, "wow")
    for k in range(5):
        a = t * 8 + k * 1.2; d2.arc((x - 170 - k * 8, y - 300, x + 170 + k * 8, y + 40), math.degrees(a), math.degrees(a) + 40, fill=(255, 255, 255, 200), width=4)
    return img

def f2_s4(t, dur):
    img = disco(t); d = ImageDraw.Draw(img)
    lay = layer(); dl = ImageDraw.Draw(lay)
    bin_robot(dl, 760, 600, t, "happy")
    dl.rounded_rectangle((760 - 50, 600 - 212, 760 + 50, 600 - 143), 18, fill=(30, 40, 70, 255))
    dizzy_eyes(dl, 760, 600, t)
    stars_around(dl, 760, 600 - 300, t)
    img = paste_rot(img, lay, 12 * math.sin(t * 2.5), 760, 600)
    d = ImageDraw.Draw(img)
    kid(d, 330, 600, t, "happy", arm_up=True); kid(d, 520, 600, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", arm_up=True)
    return img

FUNNY2 = ("hai-bin-hoc-nhay", [
    (5, title_card("Bin học nhảy", "Phim hoạt hình hài · Robot Bin và bạn An", "Cho cả nhà", (180, 80, 220), (240, 130, 200)), []),
    (8, f2_s1, [(0, "An: Bin ơi, xem này, điệu nhảy mới đang hot lắm!"), (0.55, "Bin: Bin xem một lần là nhảy được ngay!")]),
    (8, f2_s2, [(0, "Bin bật đèn, mở nhạc, và bắt đầu nhảy."), (0.5, "Bin: Trái, phải, lắc, lắc!")]),
    (8, f2_s3, [(0, "Bin: Bây giờ là vòng xoay. Một vòng, mười vòng, một trăm vòng!"), (0.65, "An: Bin ơi, chậm thôi!")]),
    (10, f2_s4, [(0, "Bin: Bin vừa phát minh ra điệu nhảy mới."), (0.45, "Bin: Tên là, điệu robot chóng mặt!"), (0.75, "Cả nhà cùng nhảy theo, cười nghiêng ngả.")]),
    (6, title_card("Hết", "Làm gì cũng cần từ từ thôi!", "Cười một cái nào", (180, 80, 220), (240, 130, 200)), []),
])

# ================= Funny 3: Bin chơi trốn tìm =================
def lamp(d, x):
    d.rectangle((x - 6, 260, x + 6, 600), fill=(90, 90, 100, 255)); d.ellipse((x - 50, 590, x + 50, 615), fill=(90, 90, 100, 255))
    d.polygon([(x - 50, 260), (x + 50, 260), (x + 30, 200), (x - 30, 200)], fill=(255, 220, 140, 255), outline=INK)

def box(d, x, y, open_=False):
    d.polygon([(x - 110, y), (x + 110, y), (x + 110, y - 150), (x - 110, y - 150)], fill=(205, 160, 100, 255), outline=INK)
    d.line((x - 110, y - 120, x + 110, y - 120), fill=(170, 125, 70, 255), width=4)
    if open_:
        d.polygon([(x - 110, y - 150), (x - 170, y - 200), (x - 60, y - 200), (x, y - 150)], fill=(220, 175, 115, 255), outline=INK)
        d.polygon([(x + 110, y - 150), (x + 170, y - 200), (x + 60, y - 200), (x, y - 150)], fill=(220, 175, 115, 255), outline=INK)

def cat(d, x, y, t):
    d.ellipse((x - 55, y - 60, x + 55, y), fill=(255, 170, 80, 255))
    d.ellipse((x + 20, y - 100, x + 90, y - 40), fill=(255, 170, 80, 255))
    d.polygon([(x + 25, y - 85), (x + 32, y - 118), (x + 50, y - 95)], fill=(255, 170, 80, 255)); d.polygon([(x + 85, y - 85), (x + 78, y - 118), (x + 60, y - 95)], fill=(255, 170, 80, 255))
    d.ellipse((x + 38, y - 78, x + 46, y - 70), fill=INK); d.ellipse((x + 64, y - 78, x + 72, y - 70), fill=INK)
    d.line((x - 55, y - 30, x - 95, y - 60 + 10 * math.sin(t * 4)), fill=(255, 170, 80, 255), width=10)

def f3_s1(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    lamp(d, 760); bin_robot(d, 760, 600, t, "happy")
    lc = (255, 70, 70, 255) if int(t * 4) % 2 == 0 else (90, 230, 120, 255)
    d.ellipse((748, 600 - 272 + 6 * math.sin(t * 3), 772, 600 - 248 + 6 * math.sin(t * 3)), fill=lc, outline=INK, width=3)
    kid(d, 300, 600, t, "happy" if t > dur * 0.5 else "none", arm_up=t > dur * 0.5)
    return img

def f3_s2(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    bin_robot(d, 820, 600, t, "happy")
    n = min(100, int(t / (dur * 0.35) * 100))
    d.rounded_rectangle((520, 70, 1120, 200), 24, fill=(255, 255, 255, 255), outline=(30, 140, 230, 255), width=5)
    ctext(d, 820, 95, f"{n}!" if n < 100 else "100! Xong!", font(FB, 72), (30, 140, 230, 255))
    kid(d, 300, 600, t, "wow")
    return img

def f3_s3(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    cat(d, 300, 600, t)
    k = t / dur
    bx = 1100 - 540 * min(1, k * 1.4)
    if k < 0.7:
        lay = layer(); ImageDraw.Draw(lay).polygon([(bx - 70, 400), (bx - 420, 300), (bx - 420, 600)], fill=(255, 80, 80, 70))
        img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    bin_robot(d, bx, 600, t, "alert" if k > 0.6 else "happy")
    return img

def f3_s4(t, dur):
    img = room(t); d = ImageDraw.Draw(img)
    k = t / dur
    box(d, 560, 600, open_=k > 0.45)
    if k > 0.45:
        d.ellipse((515, 410, 605, 495), fill=SKIN, outline=INK, width=3); d.chord((513, 402, 607, 460), 180, 360, fill=(40, 30, 30, 255))
        d.line((537, 455, 551, 455), fill=INK, width=4); d.line((569, 455, 583, 455), fill=INK, width=4)
        for j in range(3):
            y = 380 - ((t * 30 + j * 30) % 90); d.text((620 + j * 26, y), "z", font=font(FB, 30 + j * 6), fill=(90, 90, 140, 230))
    bin_robot(d, 900, 600, t, "happy" if k > 0.45 else "alert", wave=k > 0.45)
    return img

FUNNY3 = ("hai-bin-choi-tron-tim", [
    (5, title_card("Bin chơi trốn tìm", "Phim hoạt hình hài · Robot Bin và bạn An", "Cho cả nhà", (60, 170, 220), (110, 220, 200)), []),
    (8, f3_s1, [(0, "Bin trốn sau cây đèn. Nhưng đèn trên đầu Bin cứ nhấp nháy."), (0.6, "An: Tìm thấy Bin rồi!")]),
    (8, f3_s2, [(0, "Đến lượt Bin đi tìm. Bin đếm nhanh như chớp."), (0.5, "An: Ơ, mình còn chưa kịp trốn mà!")]),
    (8, f3_s3, [(0, "Bin bật máy dò. Bin: Phát hiện vật thể ấm áp!"), (0.65, "Bin: Ơ, đây là con mèo.")]),
    (10, f3_s4, [(0, "Bin tìm khắp nhà, mở cả chiếc hộp giấy."), (0.5, "Bin: Tìm thấy An rồi! Nhưng An ngủ mất rồi.")]),
    (6, title_card("Hết", "Chơi trốn tìm với Bin thật vui!", "Cười một cái nào", (60, 170, 220), (110, 220, 200)), []),
])

def fun_bg(seed):
    def f(total):
        path = f"/tmp/fbg_{seed}.wav"; music(path, total, seed, beat=0.28); return voice.read_wav(path) * 0.9
    return f

if __name__ == "__main__":
    films = {"1": FUNNY1, "2": FUNNY2, "3": FUNNY3}
    if sys.argv[1] == "preview":
        for k, (name, scenes) in films.items():
            tiles = []
            for dur, fn, subs in scenes:
                for fr in (0.3, 0.8):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/fun{k}.png")
        print("ok"); sys.exit()
    outdir = sys.argv[1]
    titles = {"1": "Bin nấu ăn", "2": "Bin học nhảy", "3": "Bin chơi trốn tìm"}
    ends = {"1": "Hết rồi. Nhớ nói rõ ràng khi nhờ AI nhé!", "2": "Hết rồi. Làm gì cũng cần từ từ thôi!", "3": "Hết rồi. Chơi trốn tìm với Bin thật vui!"}
    for k in sys.argv[2:]:
        name, scenes = films[k]
        extra = {0: f"{titles[k]}. Phim hoạt hình hài.", len(scenes) - 1: ends[k]}
        voice.render_voiced(name, scenes, outdir, subtitle, fun_bg(int(k) * 7), extra)
