import math, random, subprocess, sys, textwrap, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_fc = {}
def font(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]

_grad = {}
def grad(c1, c2):
    k = (c1, c2)
    if k not in _grad:
        t = np.linspace(0, 1, H)[:, None]
        a = (np.array(c1)[None, :] * (1 - t) + np.array(c2)[None, :] * t).astype(np.uint8)
        _grad[k] = Image.fromarray(np.repeat(a[:, None, :], W, axis=1), "RGB")
    return _grad[k].copy().convert("RGBA")

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))
def ctext(d, cx, y, text, f, fill):
    w = d.textlength(text, font=f); d.text((cx - w / 2, y), text, font=f, fill=fill)

SKIN = (250, 214, 178, 255)
INK = (40, 35, 55, 255)

# ---------- characters ----------
def bin_robot(d, x, y, t, mood="happy", wave=False, scale=1.0):
    s = scale; b = 6 * math.sin(t * 3)
    def R(a, bb, c, dd): return (x + a * s, y + bb * s + b, x + c * s, y + dd * s + b)
    d.ellipse(R(-50, -14, -20, 14), fill=(70, 80, 100, 255)); d.ellipse(R(20, -14, 50, 14), fill=(70, 80, 100, 255))
    d.rounded_rectangle(R(-58, -125, 58, -5), 28 * s, fill=(110, 195, 255, 255), outline=INK, width=4)
    d.rounded_rectangle(R(-30, -95, 30, -45), 10 * s, fill=(225, 245, 255, 255))
    hc = (255, 90, 110, 255) if mood == "alert" else (255, 200, 60, 255)
    d.ellipse(R(-10, -80, 10, -60), fill=hc)
    la = -30 + (40 * math.sin(t * 8) if wave else 0)
    ax, ay = x - 58 * s, y - 100 * s + b
    d.line((ax, ay, ax - 40 * s * math.cos(math.radians(la)), ay + 40 * s * math.sin(math.radians(la))), fill=INK, width=int(10 * s))
    d.line((x + 58 * s, ay, x + 90 * s, ay + 30 * s), fill=INK, width=int(10 * s))
    d.rounded_rectangle(R(-64, -225, 64, -130), 26 * s, fill=(240, 248, 255, 255), outline=INK, width=4)
    d.rounded_rectangle(R(-50, -212, 50, -143), 18 * s, fill=(30, 40, 70, 255))
    blink = (t % 3.2) < 0.15
    ec = (255, 110, 110, 255) if mood == "alert" else (110, 235, 255, 255)
    for dx in (-22, 22):
        if mood == "oops":
            d.arc(R(dx - 12, -195, dx + 12, -171), 200, 340, fill=ec, width=int(5 * s))
        elif blink:
            d.line(R(dx - 11, -182, dx + 11, -182), fill=ec, width=int(5 * s))
        else:
            r = 13 if mood == "alert" else 10
            d.ellipse(R(dx - r, -192 - (r - 10), dx + r, -172 + (r - 10)), fill=ec)
    if mood == "alert": d.ellipse(R(-9, -166, 9, -150), outline=ec, width=int(4 * s))
    elif mood == "oops":
        d.line(R(-14, -158, 14, -158), fill=ec, width=int(4 * s))
        d.ellipse(R(-46, -170, -32, -158), fill=(255, 140, 170, 255)); d.ellipse(R(32, -170, 46, -158), fill=(255, 140, 170, 255))
    else: d.arc(R(-20, -175, 20, -150), 20, 160, fill=ec, width=int(5 * s))
    d.line(R(0, -225, 0, -255), fill=INK, width=int(5 * s))
    lc = (255, 70, 70, 255) if mood == "alert" and int(t * 4) % 2 == 0 else ((255, 70, 70, 255) if mood == "alert" else (90, 230, 120, 255))
    d.ellipse(R(-12, -272, 12, -248), fill=lc, outline=INK, width=3)

def kid(d, x, y, t, mood="happy", shirt=(255, 140, 90, 255), hair="short", arm_up=False, scale=1.0, look=0):
    s = scale
    def P(a, b): return (x + a * s, y + b * s)
    d.rectangle((*P(-26, -70), *P(-6, 0)), fill=(60, 80, 140, 255)); d.rectangle((*P(6, -70), *P(26, 0)), fill=(60, 80, 140, 255))
    d.rounded_rectangle((*P(-32, -6), *P(-2, 6)), 5, fill=INK); d.rounded_rectangle((*P(2, -6), *P(32, 6)), 5, fill=INK)
    d.rounded_rectangle((*P(-42, -150), *P(42, -62)), 18 * s, fill=shirt, outline=INK, width=3)
    d.line((*P(-40, -138), *P(-62, -80)), fill=SKIN, width=int(14 * s))
    if arm_up:
        a = math.sin(t * 8) * 10
        d.line((*P(40, -138), *P(70, -200 + a)), fill=SKIN, width=int(14 * s))
    else:
        d.line((*P(40, -138), *P(62, -80)), fill=SKIN, width=int(14 * s))
    hc = (40, 30, 30, 255)
    if hair == "pigtails":
        d.ellipse((*P(-72, -240), *P(-40, -200)), fill=hc); d.ellipse((*P(40, -240), *P(72, -200)), fill=hc)
    d.ellipse((*P(-46, -250), *P(46, -150)), fill=SKIN, outline=INK, width=3)
    d.chord((*P(-48, -256), *P(48, -180)), 180, 360, fill=hc)
    if hair == "short": d.polygon([P(-40, -212), P(-10, -232), P(10, -214), P(40, -222), P(44, -205), P(-44, -205)], fill=hc)
    blink = ((t + x / 300) % 3.6) < 0.15
    for dx in (-17, 17):
        ex = dx + look
        if mood == "sleepy" or blink: d.line((*P(ex - 7, -195), *P(ex + 7, -195)), fill=INK, width=int(4 * s))
        else: d.ellipse((*P(ex - 6, -202), *P(ex + 6, -188)), fill=INK)
    d.ellipse((*P(-34, -184), *P(-22, -176)), fill=(255, 160, 160, 200)); d.ellipse((*P(22, -184), *P(34, -176)), fill=(255, 160, 160, 200))
    if mood == "happy": d.arc((*P(-16, -186), *P(16, -164)), 20, 160, fill=INK, width=int(4 * s))
    elif mood == "wow": d.ellipse((*P(-8, -178), *P(8, -162)), fill=INK)
    elif mood == "sad": d.arc((*P(-14, -172), *P(14, -156)), 200, 340, fill=INK, width=int(4 * s))
    else: d.line((*P(-10, -170), *P(10, -170)), fill=INK, width=int(4 * s))

def adult(d, x, y, t, kind="mom"):
    top = {"mom": (240, 110, 150, 255), "dad": (80, 140, 200, 255), "teacher": (120, 180, 120, 255)}[kind]
    d.rectangle((x - 30, y - 110, x - 8, y), fill=(70, 70, 90, 255)); d.rectangle((x + 8, y - 110, x + 30, y), fill=(70, 70, 90, 255))
    if kind == "mom": d.polygon([(x - 55, y - 60), (x + 55, y - 60), (x + 42, y - 230), (x - 42, y - 230)], fill=top, outline=INK)
    else: d.rounded_rectangle((x - 50, y - 235, x + 50, y - 100), 20, fill=top, outline=INK, width=3)
    d.line((x - 48, y - 220, x - 70, y - 140), fill=SKIN, width=16); d.line((x + 48, y - 220, x + 70, y - 140), fill=SKIN, width=16)
    hc = (50, 35, 30, 255)
    if kind == "mom": d.ellipse((x - 58, y - 350, x + 58, y - 230), fill=hc)
    d.ellipse((x - 45, y - 335, x + 45, y - 240), fill=SKIN, outline=INK, width=3)
    d.chord((x - 47, y - 342, x + 47, y - 270), 180, 360, fill=hc if kind != "teacher" else (120, 110, 110, 255))
    if kind == "teacher":
        for dx in (-17, 17): d.ellipse((x + dx - 13, y - 300, x + dx + 13, y - 276), outline=INK, width=3)
    blink = (t % 4) < 0.15
    for dx in (-17, 17):
        if blink: d.line((x + dx - 6, y - 288, x + dx + 6, y - 288), fill=INK, width=4)
        else: d.ellipse((x + dx - 5, y - 294, x + dx + 5, y - 282), fill=INK)
    d.arc((x - 15, y - 278, x + 15, y - 258), 20, 160, fill=INK, width=4)

# ---------- backgrounds and props ----------
random.seed(3)
CLOUDS = [(random.randint(0, W), random.randint(40, 200), random.randint(50, 90)) for _ in range(6)]
def room(t, night=False, wall=(255, 238, 205)):
    img = grad(wall if not night else (70, 70, 120), lerp(wall, (255, 210, 170), 0.5) if not night else (50, 50, 95))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 520, W, H), fill=(225, 180, 130, 255) if not night else (120, 95, 90, 255))
    for i in range(0, W, 80): d.line((i, 520, i - 60, H), fill=(205, 160, 115, 255) if not night else (105, 85, 80, 255), width=3)
    sky = (150, 210, 255, 255) if not night else (25, 30, 70, 255)
    d.rounded_rectangle((900, 90, 1180, 330), 12, fill=sky, outline=(255, 255, 255, 255), width=10)
    d.line((1040, 90, 1040, 330), fill=(255, 255, 255, 255), width=8); d.line((900, 210, 1180, 210), fill=(255, 255, 255, 255), width=8)
    if night:
        d.ellipse((1100, 110, 1150, 160), fill=(255, 245, 200, 255))
        for sx, sy in [(930, 130), (980, 260), (1070, 280), (1130, 250), (960, 180)]: d.ellipse((sx, sy, sx + 5, sy + 5), fill=(255, 255, 255, 255))
    else:
        d.ellipse((1110, 110, 1160, 160), fill=(255, 220, 80, 255))
        cx = 920 + (t * 15) % 240; d.ellipse((cx, 240, cx + 70, 275), fill=(255, 255, 255, 230))
    d.rounded_rectangle((110, 110, 270, 230), 8, fill=(255, 255, 255, 255), outline=(200, 150, 100, 255), width=8)
    d.polygon([(130, 210), (180, 150), (230, 210)], fill=(120, 200, 120, 255)); d.ellipse((215, 125, 245, 155), fill=(255, 200, 60, 255))
    return img

def park(t):
    img = grad((130, 205, 255), (210, 240, 255)); d = ImageDraw.Draw(img)
    cx, cy = 1120, 110
    for k in range(12):
        a = t * 0.6 + k * math.pi / 6
        d.line((cx + 60 * math.cos(a), cy + 60 * math.sin(a), cx + 90 * math.cos(a), cy + 90 * math.sin(a)), fill=(255, 210, 60, 255), width=6)
    d.ellipse((cx - 45, cy - 45, cx + 45, cy + 45), fill=(255, 215, 60, 255))
    for x, y, r in CLOUDS:
        xx = (x + t * 20) % (W + 200) - 100
        for dx in (0, r * 0.7, r * 1.4): d.ellipse((xx + dx - r / 2, y - r / 3, xx + dx + r / 2, y + r / 3), fill=(255, 255, 255, 240))
    d.ellipse((-200, 420, 700, 900), fill=(120, 200, 100, 255)); d.ellipse((500, 440, 1500, 920), fill=(100, 185, 90, 255))
    d.rectangle((0, 560, W, H), fill=(110, 195, 95, 255))
    for tx in (160, 1050):
        d.rectangle((tx - 14, 380, tx + 14, 560), fill=(140, 95, 60, 255)); d.ellipse((tx - 80, 260, tx + 80, 420), fill=(70, 160, 80, 255))
    return img

def tablet(d, x, y, w=300, h=200, fn=None):
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=(40, 40, 50, 255))
    d.rounded_rectangle((x + 12, y + 12, x + w - 12, y + h - 12), 10, fill=(245, 250, 255, 255))
    if fn: fn(x + 12, y + 12, w - 24, h - 24)

def bubble(d, x, y, w, text, who, col):
    lines = textwrap.wrap(text, int(w / 15))
    h = 56 + 34 * len(lines)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=(255, 255, 255, 255), outline=col, width=5)
    d.text((x + 20, y + 12), who, font=font(FB, 24), fill=col)
    for i, l in enumerate(lines): d.text((x + 20, y + 46 + i * 34), l, font=font(FR, 26), fill=INK)
    return h

# ---------- subtitles, cards, render ----------
SPEAKERS = {"Bin": (30, 140, 230, 255), "An": (230, 100, 40, 255), "Mẹ": (210, 60, 120, 255), "Bố": (40, 110, 180, 255),
            "Cô giáo": (60, 150, 70, 255), "Người lạ": (120, 120, 120, 255), "Mai": (170, 70, 190, 255), "Minh": (200, 120, 0, 255)}
def subtitle(img, text):
    if not text: return img
    who = None
    if ":" in text and text.split(":")[0] in SPEAKERS: who, text = text.split(":", 1); text = text.strip()
    lines = textwrap.wrap(text, 46)
    lh = 52; h = lh * len(lines) + 30 + (40 if who else 0); y0 = H - h - 22
    d = ImageDraw.Draw(img)
    col = SPEAKERS.get(who, (90, 80, 110, 255))
    d.rounded_rectangle((70, y0, W - 70, y0 + h), 24, fill=(255, 255, 255, 235), outline=col, width=6)
    yy = y0 + 14
    if who: ctext(d, W / 2, yy, who, font(FB, 30), col); yy += 40
    for i, l in enumerate(lines): ctext(d, W / 2, yy + i * lh, l, font(FB, 40), INK)
    return img

def title_card(title, sub, age, c1, c2, shirt=(255, 140, 90, 255)):
    def draw(t, dur):
        img = grad(c1, c2); d = ImageDraw.Draw(img)
        for k in range(16):
            x = (k * 83 + t * 30) % W; y = 420 + (k * 53) % 280
            d.ellipse((x, y, x + 14, y + 14), fill=(255, 255, 255, 110))
        ctext(d, W / 2, 150, title, font(FB, 78), (255, 255, 255, 255))
        ctext(d, W / 2, 260, sub, font(FR, 34), (255, 255, 255, 255))
        d.rounded_rectangle((W / 2 - 190, 320, W / 2 + 190, 372), 26, fill=(255, 255, 255, 255))
        ctext(d, W / 2, 330, age, font(FB, 28), c1 + (255,))
        bin_robot(d, 430, 660, t, wave=True); kid(d, 850, 650, t, arm_up=True, shirt=shirt)
        return img
    return draw

def lesson_card(points, c1, c2):
    def draw(t, dur):
        img = grad(c1, c2); d = ImageDraw.Draw(img)
        ctext(d, W / 2 - 120, 50, "Điều cần nhớ", font(FB, 64), (255, 255, 255, 255))
        cols = [(255, 120, 90, 255), (60, 170, 255, 255), (90, 200, 110, 255)]
        for i, p in enumerate(points):
            show = t > 0.8 + i * 1.2
            if not show: continue
            y = 170 + i * 165
            d.rounded_rectangle((60, y, 1000, y + 140), 24, fill=(255, 255, 255, 240))
            d.ellipse((80, y + 30, 160, y + 110), fill=cols[i]); ctext(d, 120, y + 40, str(i + 1), font(FB, 52), (255, 255, 255, 255))
            for j, l in enumerate(textwrap.wrap(p, 37)): d.text((185, y + 22 + j * 48), l, font=font(FB, 38), fill=INK)
        bin_robot(d, 1140, 640, t, wave=True)
        return img
    return draw

def music(path, dur, seed):
    sr = 22050; n = int(sr * dur); out = np.zeros(n)
    rng = random.Random(seed)
    scale = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3, 587.3, 659.3]
    beat = 0.42; i = 0; t = 0.0; idx = 3
    while t < dur:
        idx = max(0, min(len(scale) - 1, idx + rng.choice([-2, -1, 1, 1, 2, 0])))
        f = scale[idx]; L = int(sr * beat * rng.choice([1, 1, 2])); s0 = int(t * sr)
        tt = np.arange(min(L, n - s0)) / sr
        env = np.exp(-tt * 4.0)
        out[s0:s0 + len(tt)] += 0.22 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        if i % 4 == 0:
            bf = scale[[0, 3, 4, 3][(i // 4) % 4]] / 2; LL = int(sr * beat * 4); tb = np.arange(min(LL, n - s0)) / sr
            out[s0:s0 + len(tb)] += 0.18 * np.exp(-tb * 1.2) * np.sin(2 * np.pi * bf * tb)
        t += L / sr; i += 1
    fade = int(sr * 2.5); out[:fade] *= np.linspace(0, 1, fade); out[-fade:] *= np.linspace(1, 0, fade)
    out = (out / max(1e-6, np.abs(out).max()) * 0.35 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())

def render(film, outdir, seed):
    name, scenes = film
    total = sum(s[0] for s in scenes)
    wav = f"{outdir}/{name}.wav"; music(wav, total, seed)
    out = f"{outdir}/{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-shortest", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    black = Image.new("RGB", (W, H))
    for dur, fn, subs in scenes:
        for i in range(int(dur * FPS)):
            t = i / FPS
            img = fn(t, dur)
            cur = None
            for st, txt in subs:
                if t >= st * dur: cur = txt
            img = subtitle(img, cur).convert("RGB")
            fade = min(1, t / 0.5, (dur - t) / 0.5)
            if fade < 1: img = Image.blend(black, img, max(0, fade))
            p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    print(out, total, "s", p.returncode)
