import math, random, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import grad, lerp, ctext, font, FB, FR, kid, adult, SKIN, INK, W, H, music
import textwrap, voice

def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def soft_sub(img, text):
    if not text: return img
    lines = textwrap.wrap(text, 48); lh = 50; h = lh * len(lines) + 30; y0 = H - h - 26
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((90, y0, W - 90, y0 + h), 26, fill=(20, 18, 35, 165))
    for i, l in enumerate(lines): ctext(d, W / 2, y0 + 15 + i * lh, l, font(FB, 38), (255, 250, 240, 255))
    return Image.alpha_composite(img, lay)

def title(name, sub, c1, c2, deco):
    def draw(t, dur):
        img = grad(c1, c2); deco(img, t)
        d = ImageDraw.Draw(img)
        ctext(d, W / 2, 230, name, font(FB, 80), (255, 255, 255, 255))
        ctext(d, W / 2, 340, sub, font(FR, 34), (255, 255, 255, 230))
        return img
    return draw

def closing(lines, c1, c2, deco):
    def draw(t, dur):
        img = grad(c1, c2); deco(img, t); d = ImageDraw.Draw(img)
        for i, l in enumerate(lines):
            if t > 0.6 + i * 1.6: ctext(d, W / 2, 230 + i * 70, l, font(FB, 46 if i == 0 else 40), (255, 255, 255, 255))
        return img
    return draw

# ================= Life 1: Hạt mầm =================
def tree(d, x, y, g, t, seed=4):
    rnd = random.Random(seed)
    maxdepth = 7
    def br(x0, y0, ang, ln, dep):
        if dep > maxdepth: return
        frac = max(0.0, min(1.0, g * (maxdepth + 1) - dep))
        if frac <= 0: return
        sway = math.sin(t * 1.2 + dep) * 0.02 * dep
        a = ang + sway
        x1 = x0 + math.cos(a) * ln * frac; y1 = y0 - math.sin(a) * ln * frac
        w = max(2, int((maxdepth - dep + 1) * 3.2 * g))
        d.line((x0, y0, x1, y1), fill=(110, 75, 45, 255), width=w)
        if frac < 1: return
        if dep >= 4 and g > 0.55:
            r = 14 + 10 * g
            d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=rnd.choice([(80, 170, 80, 230), (100, 190, 90, 230), (60, 150, 70, 230)]))
        n = 2 if dep < 2 else rnd.choice([2, 2, 3])
        for k in range(n):
            spread = 0.45 + rnd.random() * 0.25
            na = a + spread * (k - (n - 1) / 2) * 1.4 + rnd.uniform(-0.1, 0.1)
            br(x1, y1, na, ln * rnd.uniform(0.68, 0.8), dep + 1)
    br(x, y, math.pi / 2, 140, 0)

def field(img, t, sky1, sky2, ground=(110, 170, 90)):
    d = ImageDraw.Draw(img)
    d.ellipse((-300, 470, 1580, 1000), fill=ground + (255,))
    return d

def l1_s1(t, dur):
    img = grad((140, 200, 255), (220, 240, 255)); d = field(img, t, None, None, (150, 110, 70))
    y = 100 + min(1, t / 3) * 380
    if t > 3.2: d.ellipse((590, 470, 690, 500), fill=(130, 95, 60, 255))
    d.ellipse((620, y - 14, 660, y + 14), fill=(120, 80, 40, 255))
    return img

def l1_s2(t, dur):
    img = grad((70, 80, 100), (130, 140, 160)); d = field(img, t, None, None, (120, 100, 70))
    lay = layer(); dl = ImageDraw.Draw(lay)
    for i in range(220):
        x = (i * 53 + t * 260) % (W + 40) - 20; yy = (i * 97 + t * 700) % H
        dl.line((x, yy, x - 8, yy + 26), fill=(200, 210, 230, 150), width=2)
    img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    g = 0.07 + 0.07 * (t / dur)
    tree(d, 640, 500, g, t)
    if int(t * 1.3) % 5 == 0: d.polygon([(900, 0), (860, 150), (900, 150), (850, 300), (930, 130), (890, 130), (950, 0)], fill=(255, 250, 200, 220))
    return img

def l1_s3(t, dur):
    k = t / dur
    sky = lerp((255, 200, 150), (140, 200, 255), min(1, k * 2))
    img = grad(sky, (230, 245, 255)); d = field(img, t, None, None)
    d.ellipse((1050, 80, 1150, 180), fill=(255, 220, 90, 255))
    tree(d, 640, 540, 0.15 + 0.55 * k, t)
    return img

def l1_s4(t, dur):
    img = grad((140, 200, 255), (230, 245, 255)); d = field(img, t, None, None)
    d.ellipse((1050, 70, 1150, 170), fill=(255, 220, 90, 255))
    lay = layer(); ImageDraw.Draw(lay).ellipse((380, 560, 900, 640), fill=(40, 80, 40, 80))
    img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    tree(d, 640, 600, 1.0, t)
    kid(d, 500, 650, t, "happy", scale=0.8); kid(d, 790, 650, t, "happy", shirt=(170, 90, 200, 255), hair="pigtails", scale=0.8)
    adult(d, 950, 660, t, "teacher")
    for k in range(3):
        bx = (t * 80 + k * 300) % (W + 200) - 100; by = 120 + 30 * math.sin(t * 3 + k)
        d.arc((bx - 18, by - 10, bx, by + 6), 200, 340, fill=INK, width=3); d.arc((bx, by - 10, bx + 18, by + 6), 200, 340, fill=INK, width=3)
    return img

def seed_deco(img, t):
    d = ImageDraw.Draw(img); d.ellipse((-300, 600, 1580, 1100), fill=(110, 170, 90, 255)); tree(d, 640, 720, 0.24, t)

LIFE1 = ("song-hat-mam", [
    (6, title("Hạt mầm", "Phim ngắn về ý nghĩa cuộc sống", (120, 190, 240), (200, 235, 255), seed_deco), []),
    (9, l1_s1, [(0, "Một hạt mầm nhỏ rơi xuống đất. Nó nhỏ bé, và chẳng ai để ý đến nó.")]),
    (11, l1_s2, [(0, "Rồi mưa bão kéo đến. Gió quật, nước xối, hạt mầm tưởng như không thể đứng vững."), (0.55, "Nhưng chính những ngày mưa ấy, đã giúp rễ của nó bám sâu hơn.")]),
    (11, l1_s3, [(0, "Ngày qua ngày, nó vươn lên từng chút một, về phía mặt trời."), (0.55, "Không vội vàng, không so sánh, chỉ lặng lẽ lớn lên.")]),
    (12, l1_s4, [(0, "Rồi một ngày, hạt mầm năm nào, đã thành một cây lớn."), (0.45, "Nó cho chim làm tổ, cho người ngồi nghỉ, cho trẻ em bóng mát để vui chơi.")]),
    (9, closing(["Khó khăn giúp ta lớn lên.", "Và ý nghĩa của việc lớn lên,", "là để có thể cho đi."], (60, 120, 90), (120, 180, 130), seed_deco), []),
])

# ================= Life 2: Chiếc đồng hồ của ông =================
def grandpa(d, x, y, t):
    adult(d, x, y, t, "dad")
    d.chord((x - 47, y - 342, x + 47, y - 270), 180, 360, fill=(235, 235, 235, 255))
    for dx in (-17, 17): d.ellipse((x + dx - 13, y - 300, x + dx + 13, y - 276), outline=INK, width=3)
    d.line((x - 30, y - 250, x + 30, y - 250), fill=(235, 235, 235, 255), width=6)

def wall_clock(d, x, y, r, t, speed=1.0):
    d.ellipse((x - r - 10, y - r - 10, x + r + 10, y + r + 10), fill=(150, 100, 60, 255))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 235, 255), outline=INK, width=3)
    for k in range(12):
        a = k * math.pi / 6; d.line((x + 0.85 * r * math.cos(a), y + 0.85 * r * math.sin(a), x + 0.95 * r * math.cos(a), y + 0.95 * r * math.sin(a)), fill=INK, width=3)
    m = t * speed * 2 * math.pi / 6; hh = m / 12
    d.line((x, y, x + 0.75 * r * math.sin(m), y - 0.75 * r * math.cos(m)), fill=INK, width=4)
    d.line((x, y, x + 0.5 * r * math.sin(hh), y - 0.5 * r * math.cos(hh)), fill=INK, width=6)
    sw = 0.35 * math.sin(t * 3)
    px, py = x + 160 * math.sin(sw), y + r + 30 + 160 * math.cos(sw)
    d.line((x, y + r + 10, px, py), fill=(180, 140, 60, 255), width=4); d.ellipse((px - 18, py - 18, px + 18, py + 18), fill=(220, 180, 70, 255))

def warm_room(t, evening=True):
    img = grad((255, 220, 170) if evening else (255, 240, 210), (240, 180, 130) if evening else (250, 220, 180))
    d = ImageDraw.Draw(img); d.rectangle((0, 540, W, H), fill=(170, 110, 70, 255))
    return img, d

def l2_s1(t, dur):
    img, d = warm_room(t); wall_clock(d, 640, 170, 90, t)
    grandpa(d, 420, 600, t); kid(d, 860, 600, t, "wow", look=-6)
    return img

def l2_s2(t, dur):
    img, d = warm_room(t); wall_clock(d, 640, 170, 90, t, 8)
    grandpa(d, 420, 600, t); kid(d, 860, 600, t, "none", look=-6)
    lay = layer(); dl = ImageDraw.Draw(lay)
    for k in range(6):
        a = t * 0.8 + k; r = 140 + 25 * k
        dl.arc((640 - r, 170 - r, 640 + r, 170 + r), math.degrees(a), math.degrees(a) + 30, fill=(255, 255, 255, 120), width=4)
    return Image.alpha_composite(img, lay)

def l2_s3(t, dur):
    k = int(t / dur * 3)
    if k == 0:
        img, d = warm_room(t)
        d.rounded_rectangle((300, 420, 980, 460), 10, fill=(150, 95, 55, 255))
        for i, x in enumerate((420, 560, 700, 840)):
            d.ellipse((x - 40, 400, x + 40, 430), fill=(255, 255, 255, 255)); d.ellipse((x - 25, 395, x + 25, 418), fill=(250, 230, 160, 255))
        adult(d, 200, 620, t, "mom"); grandpa(d, 1080, 620, t); kid(d, 640, 560, t, "happy", scale=0.7)
        return img
    if k == 1:
        img = grad((255, 160, 110), (255, 210, 150)); d = ImageDraw.Draw(img)
        d.ellipse((560, 260, 720, 420), fill=(255, 230, 120, 255)); d.rectangle((0, 380, W, H), fill=(80, 110, 160, 255))
        for i in range(10): d.line((100 + i * 120, 430 + (i % 3) * 30, 160 + i * 120, 430 + (i % 3) * 30), fill=(255, 220, 160, 200), width=4)
        d.rectangle((0, 520, W, H), fill=(120, 150, 90, 255))
        grandpa(d, 520, 660, t); kid(d, 700, 660, t, "happy", arm_up=True)
        return img
    img = grad((120, 140, 190), (170, 190, 230)); d = ImageDraw.Draw(img)
    d.rectangle((0, 520, W, H), fill=(110, 160, 90, 255))
    for i in range(150):
        x = (i * 71 + t * 30) % W; y = (i * 47 + t * 120) % 520
        d.ellipse((x, y, x + 6, y + 6), fill=(255, 255, 255, 230))
    grandpa(d, 520, 660, t); kid(d, 720, 660, t, "happy")
    d.line((520, 400, 520, 300), fill=INK, width=4); d.chord((420, 250, 620, 360), 180, 360, fill=(220, 70, 70, 255))
    return img

def l2_s4(t, dur):
    img, d = warm_room(t, evening=False); wall_clock(d, 640, 170, 90, t)
    kid(d, 640, 600, t, "happy", scale=1.15)
    d.rounded_rectangle((860, 380, 1100, 470), 12, fill=(255, 255, 255, 255), outline=INK, width=3)
    d.text((880, 400), "Gọi ông", font=font(FB, 34), fill=(60, 150, 70, 255))
    return img

def clock_deco(img, t):
    d = ImageDraw.Draw(img); wall_clock(d, 640, 520, 70, t)

LIFE2 = ("song-dong-ho-cua-ong", [
    (6, title("Chiếc đồng hồ của ông", "Phim ngắn về ý nghĩa cuộc sống", (190, 120, 80), (240, 180, 120), clock_deco), []),
    (10, l2_s1, [(0, "An: Ông ơi, sao ông giữ chiếc đồng hồ cũ này lâu thế?"), (0.5, "Ông: Vì nó nhắc ông một điều quan trọng, cháu ạ.")]),
    (11, l2_s2, [(0, "Ông: Tiền mất có thể kiếm lại. Đồ hỏng có thể sửa lại."), (0.5, "Ông: Nhưng thời gian đã qua, thì không bao giờ quay lại.")]),
    (12, l2_s3, [(0, "Ông: Vậy nên hãy dành thời gian cho những người mình thương."), (0.4, "Một bữa cơm, một buổi chiều đi dạo, một cơn mưa cùng nhau."), (0.75, "Đó mới là những điều quý nhất.")]),
    (9, l2_s4, [(0, "Từ hôm đó, mỗi tối An đều gọi điện cho ông. Dù chỉ vài phút thôi.")]),
    (9, closing(["Thời gian là món quà quý nhất.", "Hãy trao nó cho", "những người mình thương."], (150, 90, 60), (210, 150, 100), clock_deco), []),
])

# ================= Life 3: Ngọn nến =================
def candle(lay, x, y, lit, t, h=120, part="all"):
    d = ImageDraw.Draw(lay)
    if lit > 0 and part in ("all", "glow"):
        for r, a in ((110, 18), (75, 30), (45, 50)):
            rr = r * lit; d.ellipse((x - rr, y - h - 20 - rr, x + rr, y - h - 20 + rr), fill=(255, 200, 90, int(a * lit)))
    if part == "glow": return
    d.rounded_rectangle((x - 22, y - h, x + 22, y), 8, fill=(250, 245, 230, 255))
    d.line((x, y - h, x, y - h - 12), fill=INK, width=3)
    if lit > 0:
        f = 1 + 0.12 * math.sin(t * 9 + x)
        fh = 34 * lit * f; fw = 11 * lit
        d.ellipse((x - fw, y - h - 12 - fh, x + fw, y - h - 6), fill=(255, 170, 50, 255))
        d.ellipse((x - fw * 0.5, y - h - 12 - fh * 0.6, x + fw * 0.5, y - h - 8), fill=(255, 245, 180, 255))

def dark(t, glow=0.0):
    return grad(lerp((15, 12, 30), (60, 40, 50), glow), lerp((30, 25, 50), (110, 70, 60), glow))

def l3_s1(t, dur):
    img = dark(t); lay = layer(); candle(lay, 640, 520, min(1, t / 1.5), t)
    return Image.alpha_composite(img, lay)

def l3_s2(t, dur):
    img = dark(t, 0.1); lay = layer()
    k = t / dur
    for part in ("glow", "body"):
        candle(lay, 520, 520, 1, t, part=part); candle(lay, 760, 520, max(0, min(1, (k - 0.35) * 4)), t, part=part)
    d = ImageDraw.Draw(lay)
    if k < 0.45:
        x = 520 + (700 - 520) * min(1, k / 0.35); y = 360
        d.line((x - 60, y + 40, x + 20, y - 10), fill=(230, 220, 200, 255), width=6)
    return Image.alpha_composite(img, lay)

def l3_s3(t, dur):
    k = t / dur
    img = dark(t, 0.4 * k); lay = layer()
    xs = [160 + i * 120 for i in range(9)]
    for part in ("glow", "body"):
        for i, x in enumerate(xs):
            lit = max(0, min(1, (k * 11 - abs(i - 4)) / 1.5))
            candle(lay, x, 540 - (i % 2) * 40, lit, t, 100, part)
    return Image.alpha_composite(img, lay)

def l3_s4(t, dur):
    img = dark(t, 0.6); lay = layer()
    for part in ("glow", "body"):
        for i in range(17):
            x = 100 + (i % 9) * 135 + (i // 9) * 67; y = 360 + (i // 9) * 130
            candle(lay, x, y, 1, t, 80, part)
    img = Image.alpha_composite(img, lay); d = ImageDraw.Draw(img)
    for i in range(40):
        sx = (i * 131) % W; sy = (i * 67) % 260
        a = int(120 + 120 * math.sin(t * 2 + i)); d.ellipse((sx, sy, sx + 4, sy + 4), fill=(255, 255, 230, max(0, a)))
    return img

def candle_deco(img, t):
    lay = layer(); candle(lay, 640, 640, 1, t, 90); img.alpha_composite(lay)

LIFE3 = ("song-ngon-nen", [
    (6, title("Ngọn nến", "Phim ngắn về ý nghĩa cuộc sống", (25, 20, 45), (70, 50, 70), candle_deco), []),
    (9, l3_s1, [(0, "Trong bóng tối, có một ngọn nến nhỏ. Ánh sáng của nó yếu ớt, nhưng ấm áp.")]),
    (11, l3_s2, [(0, "Rồi ngọn nến chia lửa cho một ngọn nến khác."), (0.5, "Lạ thay, ánh sáng của nó không hề mất đi. Căn phòng chỉ sáng hơn mà thôi.")]),
    (11, l3_s3, [(0, "Ngọn nến thứ hai thắp ngọn thứ ba, rồi thứ tư, thứ năm."), (0.5, "Từng chút một, bóng tối lùi dần.")]),
    (11, l3_s4, [(0, "Lòng tốt cũng vậy. Một lời hỏi thăm, một cái nắm tay, một nụ cười."), (0.5, "Cho đi không làm ta nghèo đi, mà làm thế giới ấm áp hơn.")]),
    (9, closing(["Hãy là một ngọn nến.", "Thắp sáng cho người khác,", "và ta cũng sáng hơn."], (40, 30, 60), (110, 70, 70), candle_deco), []),
])

def calm_bg(seed):
    def f(total):
        path = f"/tmp/lbg_{seed}.wav"; music(path, total, seed, beat=0.7); return voice.read_wav(path) * 0.75
    return f

FILMS = {"1": LIFE1, "2": LIFE2, "3": LIFE3}
EXTRA = {
    "1": ("Hạt mầm. Một câu chuyện về ý nghĩa cuộc sống.", "Khó khăn giúp ta lớn lên. Và ý nghĩa của việc lớn lên, là để có thể cho đi."),
    "2": ("Chiếc đồng hồ của ông. Một câu chuyện về ý nghĩa cuộc sống.", "Thời gian là món quà quý nhất. Hãy trao nó, cho những người mình thương."),
    "3": ("Ngọn nến. Một câu chuyện về ý nghĩa cuộc sống.", "Hãy là một ngọn nến. Thắp sáng cho người khác, và ta cũng sáng hơn."),
}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for k, (name, scenes) in FILMS.items():
            tiles = []
            for dur, fn, subs in scenes:
                for fr in (0.3, 0.85):
                    tt = dur * fr; img = fn(tt, dur); cur = None
                    for st, txt in subs:
                        if tt >= st * dur: cur = txt
                    tiles.append(soft_sub(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/life{k}.png")
        print("ok"); sys.exit()
    for k in sys.argv[2:]:
        name, scenes = FILMS[k]; a, b = EXTRA[k]
        voice.render_voiced(name, scenes, sys.argv[1], soft_sub, calm_bg(int(k) * 13), {0: a, len(scenes) - 1: b})
