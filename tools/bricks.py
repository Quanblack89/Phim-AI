import math, sys
sys.path.insert(0, "/home/user/render")
from PIL import Image, ImageDraw
from kids import *
import kids, voice

C = {"red": (220, 50, 50), "blue": (40, 110, 210), "yellow": (250, 200, 30), "green": (60, 160, 70), "white": (240, 240, 240),
     "gray": (140, 145, 155), "black": (45, 45, 50), "glass": (150, 210, 245), "orange": (245, 140, 40), "dkgray": (90, 95, 105)}
CNAME = {"red": "đỏ", "blue": "xanh dương", "yellow": "vàng", "green": "xanh lá", "white": "trắng", "gray": "xám", "black": "đen", "glass": "trong suốt", "orange": "cam", "dkgray": "xám đậm"}

class Layout:
    def __init__(self, x0, base, U=34, HB=40): self.x0, self.base, self.U, self.HB = x0, base, U, HB

def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)

def draw_piece(d, L, p, dy=0, alpha=255):
    t, x, lv, w = p["t"], p["x"], p["lv"], p.get("w", 1)
    col = C[p["c"]]; U, HB = L.U, L.HB
    X = L.x0 + x * U; Y = L.base - (lv + 1) * HB + dy; Wd = w * U
    if t in ("b", "win", "tile"):
        d.rectangle((X, Y, X + Wd, Y + HB), fill=col + (alpha,), outline=shade(col, 0.6) + (alpha,), width=2)
        d.rectangle((X + 3, Y + 3, X + Wd - 3, Y + 8), fill=shade(col, 1.15) + (alpha,))
        if t == "win": d.rectangle((X + 6, Y + 8, X + Wd - 6, Y + HB - 6), fill=C["glass"] + (alpha,), outline=shade(col, 0.6) + (alpha,))
        if t != "tile":
            for k in range(int(w)): d.rectangle((X + k * U + U * 0.22, Y - HB * 0.18, X + k * U + U * 0.78, Y), fill=shade(col, 1.05) + (alpha,), outline=shade(col, 0.6) + (alpha,))
    elif t == "slope":
        if p.get("dir", "r") == "r": pts = [(X, Y), (X + U * 0.4, Y), (X + Wd, Y + HB), (X, Y + HB)]
        else: pts = [(X + Wd - U * 0.4, Y), (X + Wd, Y), (X + Wd, Y + HB), (X, Y + HB)]
        d.polygon(pts, fill=col + (alpha,), outline=shade(col, 0.6) + (alpha,))
        sx = X if p.get("dir", "r") == "r" else X + Wd - U * 0.4
        d.rectangle((sx + U * 0.05, Y - 7, sx + U * 0.35, Y), fill=shade(col, 1.05) + (alpha,))
    elif t == "cone":
        d.polygon([(X, Y + HB), (X + Wd, Y + HB), (X + Wd / 2, Y - HB * 0.8)], fill=col + (alpha,), outline=shade(col, 0.6) + (alpha,))
    elif t == "wheel":
        r = HB * 0.62; cx, cy = X + Wd / 2, Y + HB / 2 + 6
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C["black"] + (alpha,)); d.ellipse((cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5), fill=C["gray"] + (alpha,))
    elif t == "round":
        d.rounded_rectangle((X, Y, X + Wd, Y + HB), int(HB * 0.45), fill=col + (alpha,), outline=shade(col, 0.6) + (alpha,), width=2)
        for k in range(int(w)): d.rectangle((X + k * U + U * 0.22, Y - HB * 0.18, X + k * U + U * 0.78, Y), fill=shade(col, 1.05) + (alpha,))

def piece_label(p):
    names = {"b": "viên gạch", "win": "viên cửa sổ", "tile": "tấm phẳng", "slope": "viên dốc", "cone": "viên chóp nhọn", "wheel": "bánh xe", "round": "viên tròn"}
    n = names[p["t"]]
    if p["t"] in ("b", "win", "slope", "round") and float(p.get("w", 1)).is_integer(): n += f" {int(p.get('w', 1))} nút"
    return n + " " + CNAME[p["c"]]

def baseplate(d, L, width):
    d.rectangle((L.x0 - L.U, L.base, L.x0 + (width + 1) * L.U, L.base + 22), fill=(80, 170, 90, 255), outline=(50, 120, 60, 255), width=2)
    for k in range(width + 2): d.rectangle((L.x0 - L.U + k * L.U + L.U * 0.25, L.base - 5, L.x0 - L.U + k * L.U + L.U * 0.75, L.base), fill=(95, 185, 105, 255))

def table_bg():
    img = grad((235, 240, 250), (210, 220, 240)); d = ImageDraw.Draw(img)
    d.rectangle((0, 500, W, H), fill=(205, 165, 120, 255))
    for k in range(0, W, 90): d.line((k, 500, k - 40, H), fill=(190, 150, 105, 255), width=2)
    return img

def panel(d, title, items):
    d.rounded_rectangle((870, 40, 1250, 470), 24, fill=(255, 255, 255, 240), outline=(30, 140, 230, 255), width=5)
    ctext(d, 1060, 58, title, font(FB, 36), (30, 140, 230, 255))
    for i, (txt, p) in enumerate(items[:6]):
        y = 120 + i * 56
        sw = C[p["c"]]; d.rounded_rectangle((892, y, 932, y + 36), 6, fill=sw + (255,), outline=shade(sw, 0.6) + (255,), width=2)
        lines = textwrap.wrap(txt, 24)
        for j, l in enumerate(lines[:2]): d.text((945, y - 2 + j * 24), l, font=font(FB, 21), fill=INK)

def group_parts(pieces):
    out = {}
    for p in pieces:
        key = piece_label(p); out.setdefault(key, [0, p]); out[key][0] += 1
    return [(f"{n} x {k}", p) for k, (n, p) in out.items()]

def model_scenes(model):
    L = model["layout"]; steps = model["steps"]; width = model["width"]
    allp = [p for s in steps for p in s["pieces"]]
    scenes = []
    def parts_scene(t, dur):
        img = table_bg(); d = ImageDraw.Draw(img); baseplate(d, L, width)
        items = group_parts(allp)
        d.rounded_rectangle((90, 40, 1190, 470), 24, fill=(255, 255, 255, 235), outline=(250, 160, 40, 255), width=5)
        ctext(d, 640, 58, "Chuẩn bị các viên gạch", font(FB, 38), (230, 130, 20, 255))
        for i, (txt, p) in enumerate(items[:12]):
            col, row = i % 2, i // 2
            x = 130 + col * 540; y = 125 + row * 55
            if t < 0.4 + i * 0.35: continue
            sw = C[p["c"]]; d.rounded_rectangle((x, y, x + 44, y + 38), 6, fill=sw + (255,), outline=shade(sw, 0.6) + (255,), width=2)
            d.text((x + 58, y + 4), txt, font=font(FB, 26), fill=INK)
        return img
    scenes.append((9, parts_scene, [(0, "Trước tiên, mình chuẩn bị đủ các viên gạch nhé. Hãy xếp gạch theo màu để dễ tìm.")]))
    for si, s in enumerate(steps):
        def step_scene(t, dur, si=si, s=s):
            img = table_bg(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            baseplate(d, L, width)
            for prev in steps[:si]:
                for p in prev["pieces"]: draw_piece(d, L, p)
            n = len(s["pieces"])
            for j, p in enumerate(s["pieces"]):
                start = 0.8 + j * (dur * 0.55 / max(1, n)); k = max(0.0, min(1.0, (t - start) / 0.7))
                if k <= 0: continue
                dy = -(1 - k) ** 2 * 260
                draw_piece(d, L, p, dy=dy)
                if k < 1:
                    X = L.x0 + (p["x"] + p.get("w", 1) / 2) * L.U; Y = L.base - (p["lv"] + 1) * L.HB - 40
                    d.polygon([(X - 14, Y - 30), (X + 14, Y - 30), (X, Y - 8)], fill=(255, 90, 60, 255))
            panel(d, f"Bước {si + 1}/{len(steps)}", group_parts(s["pieces"]))
            return Image.alpha_composite(img, lay)
        scenes.append((s.get("dur", 8), step_scene, [(0, f"Bước {si + 1}. {s['say']}")]))
    def done_scene(t, dur):
        img = table_bg(); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        baseplate(d, L, width)
        for s in steps:
            for p in s["pieces"]: draw_piece(d, L, p, dy=-abs(math.sin(t * 2)) * 10 if t > dur * 0.4 else 0)
        for k in range(6):
            a = t * 2 + k * 1.05; sx, sy = L.x0 + width * L.U / 2 + 300 * math.cos(a), 250 + 120 * math.sin(a)
            d.polygon([(sx, sy - 14), (sx + 4, sy - 4), (sx + 14, sy), (sx + 4, sy + 4), (sx, sy + 14), (sx - 4, sy + 4), (sx - 14, sy), (sx - 4, sy - 4)], fill=(255, 210, 60, 255))
        return Image.alpha_composite(img, lay)
    scenes.append((9, done_scene, [(0, model["done"]), (0.5, model["play"])]))
    return scenes

def P(t, x, lv, w=1, c="red", **kw): return dict(t=t, x=x, lv=lv, w=w, c=c, **kw)

MODELS = {
 "car": dict(width=8, layout=Layout(190, 470, U=56, HB=58), done="Xong rồi! Chiếc ô tô màu đỏ đã sẵn sàng.", play="Mẹo chơi: đẩy xe chạy trên sàn, hoặc lắp thêm một người lái nhỏ.", steps=[
    dict(say="Đặt hai viên gạch bốn nút màu xám nằm ngang, làm khung xe.", pieces=[P("b", 0, 1, 4, "gray"), P("b", 4, 1, 4, "gray")]),
    dict(say="Gắn bốn bánh xe màu đen ở dưới khung, hai bánh trước, hai bánh sau.", pieces=[P("wheel", 0.5, 0, 1, "black"), P("wheel", 1.5, 0, 1, "black"), P("wheel", 5.5, 0, 1, "black"), P("wheel", 6.5, 0, 1, "black")]),
    dict(say="Xếp thân xe màu đỏ lên trên khung. Nhớ ấn chặt cho các nút khớp vào nhau.", pieces=[P("b", 0, 2, 4, "red"), P("b", 4, 2, 4, "red")]),
    dict(say="Đặt hai viên cửa sổ ở giữa, và hai viên dốc màu đỏ ở đầu xe và đuôi xe.", pieces=[P("slope", 0, 3, 2, "red", dir="l"), P("win", 2, 3, 2, "white"), P("win", 4, 3, 2, "white"), P("slope", 6, 3, 2, "red", dir="r")]),
    dict(say="Lợp nóc xe bằng một viên gạch bốn nút màu đỏ.", pieces=[P("b", 2, 4, 4, "red")]),
    dict(say="Cuối cùng, gắn đèn pha vàng ở phía trước và đèn đỏ ở phía sau.", pieces=[P("tile", 7.5, 2.3, 0.5, "yellow"), P("tile", 0, 2.3, 0.5, "orange")]),
 ]),
 "train": dict(width=10, layout=Layout(120, 470, U=56, HB=52), done="Xong rồi! Đầu tàu hỏa đã sẵn sàng lăn bánh.", play="Mẹo chơi: lắp thêm vài toa phía sau, mỗi toa một màu, rồi kéo cả đoàn tàu.", steps=[
    dict(say="Đặt khung tàu: hai viên gạch năm nút màu đen nối dài nhau.", pieces=[P("b", 0, 1, 5, "black"), P("b", 5, 1, 5, "black")]),
    dict(say="Gắn ba cặp bánh xe ở dưới khung tàu.", pieces=[P("wheel", 1, 0, 1, "black"), P("wheel", 4.5, 0, 1, "black"), P("wheel", 8, 0, 1, "black")]),
    dict(say="Xây buồng lái màu xanh dương ở phía sau, cao ba tầng gạch.", pieces=[P("b", 0, 2, 3, "blue"), P("win", 0, 3, 3, "blue"), P("b", 0, 4, 3, "blue")]),
    dict(say="Xây nồi hơi màu đỏ ở phía trước, hai tầng gạch.", pieces=[P("b", 3, 2, 7, "red"), P("round", 3, 3, 7, "red")]),
    dict(say="Đặt ống khói màu đen ở đầu tàu, cao hai viên.", pieces=[P("b", 7, 4, 1, "black"), P("b", 7, 5, 1, "black")]),
    dict(say="Lợp mái buồng lái bằng tấm phẳng màu đen, và gắn đèn vàng phía trước.", pieces=[P("tile", -0.3, 5, 3.6, "black"), P("tile", 9.6, 2.3, 0.5, "yellow")]),
 ]),
 "ship": dict(width=10, layout=Layout(120, 470, U=56, HB=48), done="Xong rồi! Con tàu thủy đã sẵn sàng ra khơi.", play="Mẹo chơi: tưởng tượng tấm đế là bến cảng, và chở các khối gạch nhỏ làm hàng hóa.", steps=[
    dict(say="Làm đáy tàu: một viên gạch sáu nút màu xanh dương ở giữa, hai viên dốc ở mũi và đuôi.", pieces=[P("slope", 0, 0, 2, "blue", dir="l"), P("b", 2, 0, 6, "blue"), P("slope", 8, 0, 2, "blue", dir="r")]),
    dict(say="Xây thân tàu màu đỏ, dài mười nút.", pieces=[P("b", 0, 1, 5, "red"), P("b", 5, 1, 5, "red")]),
    dict(say="Thêm một hàng gạch trắng làm mạn tàu.", pieces=[P("b", 0, 2, 5, "white"), P("b", 5, 2, 5, "white")]),
    dict(say="Xây cabin màu trắng có cửa sổ, ở giữa thân tàu.", pieces=[P("win", 3, 3, 4, "white"), P("b", 3, 4, 4, "white")]),
    dict(say="Đặt hai ống khói màu vàng trên nóc cabin.", pieces=[P("b", 3.5, 5, 1, "yellow"), P("b", 3.5, 6, 1, "yellow"), P("b", 5.5, 5, 1, "yellow"), P("b", 5.5, 6, 1, "yellow")]),
    dict(say="Cuối cùng, gắn cột cờ nhỏ ở mũi tàu.", pieces=[P("b", 8.6, 3, 0.4, "gray"), P("b", 8.6, 4, 0.4, "gray"), P("tile", 9, 4.3, 0.8, "red")]),
 ]),
 "plane": dict(width=12, layout=Layout(100, 470, U=52, HB=58), done="Xong rồi! Chiếc máy bay đã sẵn sàng cất cánh.", play="Mẹo chơi: cầm máy bay giơ cao, chạy vòng quanh phòng, rồi hạ cánh xuống tấm đế.", steps=[
    dict(say="Gắn hai bánh xe ở phía dưới, làm càng hạ cánh.", pieces=[P("wheel", 3, 0, 1, "black"), P("wheel", 8, 0, 1, "black")]),
    dict(say="Đặt thân máy bay màu trắng, dài mười nút.", pieces=[P("b", 1, 1, 5, "white"), P("b", 6, 1, 5, "white")]),
    dict(say="Thêm tầng thân thứ hai, có các viên cửa sổ.", pieces=[P("b", 1, 2, 2, "white"), P("win", 3, 2, 2, "white"), P("win", 5, 2, 2, "white"), P("win", 7, 2, 2, "white"), P("b", 9, 2, 2, "white")]),
    dict(say="Gắn mũi máy bay bằng viên dốc màu xanh ở phía trước.", pieces=[P("slope", 11, 1, 1, "blue", dir="r"), P("slope", 11, 2, 1, "blue", dir="r")]),
    dict(say="Gắn cánh lớn màu xanh ở giữa thân máy bay.", pieces=[P("tile", 3, 1.6, 6, "blue")]),
    dict(say="Xây cánh đuôi màu đỏ ở phía sau, dựng cao lên.", pieces=[P("b", 0, 1, 1, "white"), P("b", 0, 2, 1, "red"), P("b", 0, 3, 2, "red"), P("slope", 0, 4, 2, "red", dir="r")]),
 ]),
 "rocket": dict(width=4, layout=Layout(390, 475, U=52, HB=42), done="Xong rồi! Tên lửa đã đứng thẳng, sẵn sàng phóng.", play="Mẹo chơi: đếm ngược ba, hai, một, rồi nhấc tên lửa bay lên thật cao.", steps=[
    dict(say="Làm chân đế: hai viên dốc màu đỏ làm cánh, và một viên gạch xám ở giữa.", pieces=[P("slope", -1, 0, 2, "red", dir="l"), P("b", 1, 0, 2, "gray"), P("slope", 3, 0, 2, "red", dir="r")]),
    dict(say="Xếp thân tên lửa màu trắng, cao ba tầng.", pieces=[P("b", 1, 1, 2, "white"), P("b", 1, 2, 2, "white"), P("b", 1, 3, 2, "white")]),
    dict(say="Thêm một viên màu xanh dương làm vạch trang trí.", pieces=[P("b", 1, 4, 2, "blue")]),
    dict(say="Đặt cửa sổ nhỏ để phi hành gia nhìn ra ngoài.", pieces=[P("win", 1, 5, 2, "white")]),
    dict(say="Xếp thêm hai tầng thân màu trắng.", pieces=[P("b", 1, 6, 2, "white"), P("b", 1, 7, 2, "white")]),
    dict(say="Cuối cùng, đặt chóp nhọn màu đỏ trên đỉnh tên lửa.", pieces=[P("cone", 1, 8, 2, "red")]),
 ]),
}
NAMES = {"car": ("lap-gach-o-to", "Lắp ô tô bằng gạch xếp hình"), "train": ("lap-gach-tau-hoa", "Lắp tàu hỏa bằng gạch xếp hình"),
         "ship": ("lap-gach-tau-thuy", "Lắp tàu thủy bằng gạch xếp hình"), "plane": ("lap-gach-may-bay", "Lắp máy bay bằng gạch xếp hình"),
         "rocket": ("lap-gach-ten-lua", "Lắp tên lửa bằng gạch xếp hình")}

def build_film(key):
    slug, title = NAMES[key]; m = MODELS[key]
    tc = title_card(title.replace(" bằng gạch xếp hình", ""), "Hướng dẫn lắp gạch xếp hình · Mô hình tự thiết kế", "Từ 4 đến 12 tuổi", (250, 140, 40), (255, 200, 90))
    scenes = [(6, tc, [])] + model_scenes(m)
    return slug, title, scenes

# ---------- intro: how to play safely ----------
def intro_bg(): return table_bg()
def i_s1(t, dur):
    img = intro_bg(); d = ImageDraw.Draw(img)
    kid(d, 230, 620, t, "happy", arm_up=True)
    for k, c in enumerate(["red", "blue", "yellow", "green", "white", "orange"]):
        for j in range(3):
            x = 420 + k * 120 + (j % 2) * 30; y = 470 - j * 45 - int(5 * math.sin(t * 3 + k))
            L = Layout(x, y + 40, U=30, HB=36); draw_piece(d, L, P("b", 0, 0, 2, c))
    return img
def i_s2(t, dur):
    img = intro_bg(); d = ImageDraw.Draw(img)
    for k, c in enumerate(["red", "blue", "yellow", "green"]):
        bx = 140 + k * 280
        d.rounded_rectangle((bx, 330, bx + 220, 470), 20, fill=C[c] + (90,), outline=shade(C[c], 0.6) + (255,), width=4)
        n = min(4, int(t / dur * 6))
        for j in range(n): draw_piece(d, Layout(bx + 20 + (j % 2) * 95, 450 - (j // 2) * 45, U=40, HB=36), P("b", 0, 0, 2, c))
    return img
def i_s3(t, dur):
    img = intro_bg(); d = ImageDraw.Draw(img)
    L = Layout(500, 440, U=60, HB=70)
    draw_piece(d, L, P("b", 0, 0, 4, "blue"))
    k = min(1, t / (dur * 0.5)); draw_piece(d, L, P("b", 1, 1, 2, "red"), dy=-(1 - k) * 150)
    if k >= 1 and int(t * 4) % 2 == 0: ctext(d, 800, 150, "Tách!", font(FB, 64), (230, 80, 40, 255))
    d.line((640, 120, 640, 200), fill=INK, width=6); d.polygon([(625, 200), (655, 200), (640, 225)], fill=INK)
    return img
def i_s4(t, dur):
    img = intro_bg(); d = ImageDraw.Draw(img)
    d.rounded_rectangle((300, 90, 980, 210), 24, fill=(255, 255, 255, 255), outline=(230, 60, 60, 255), width=6)
    ctext(d, 640, 105, "Không cho gạch nhỏ vào miệng", font(FB, 34), (220, 50, 50, 255)); ctext(d, 640, 155, "Cất gạch xa em bé dưới 3 tuổi", font(FB, 30), INK)
    kid(d, 450, 620, t, "none", scale=0.9); adult(d, 800, 640, t, "mom")
    return img
def i_s5(t, dur):
    img = intro_bg(); d = ImageDraw.Draw(img)
    d.rounded_rectangle((760, 330, 1100, 480), 16, fill=(250, 200, 80, 255), outline=INK, width=4); ctext(d, 930, 380, "Hộp gạch", font(FB, 34), INK)
    left = max(0, 6 - int(t / dur * 8))
    for j in range(left): draw_piece(d, Layout(160 + j * 90, 480, U=34, HB=36), P("b", 0, 0, 2, ["red", "blue", "yellow", "green", "white", "orange"][j]))
    kid(d, 640, 640, t, "happy", arm_up=t > dur * 0.6, scale=0.85)
    return img

INTRO = ("lap-gach-cach-choi-an-toan", "Cách chơi gạch xếp hình", [
    (6, title_card("Cách chơi gạch xếp hình", "Hướng dẫn lắp gạch xếp hình · Bạn An", "Từ 4 đến 12 tuổi", (250, 140, 40), (255, 200, 90)), []),
    (9, i_s1, [(0, "Gạch xếp hình có rất nhiều màu, nhiều kích cỡ."), (0.5, "Trên mỗi viên có những cái nút tròn nhỏ để gắn vào nhau.")]),
    (9, i_s2, [(0, "Trước khi chơi, hãy chia gạch theo màu vào từng hộp."), (0.5, "Như vậy, lúc lắp sẽ tìm gạch nhanh hơn nhiều.")]),
    (9, i_s3, [(0, "Đặt các nút của viên trên khớp với viên dưới, rồi ấn xuống thật chặt."), (0.55, "Nghe tách một cái là đã khớp rồi đó.")]),
    (9, i_s4, [(0, "Không bao giờ cho gạch nhỏ vào miệng nhé."), (0.5, "Và cất gạch xa các em bé dưới ba tuổi.")]),
    (9, i_s5, [(0, "Chơi xong, mình cùng nhặt gạch cất vào hộp."), (0.55, "Phòng gọn gàng, lần sau chơi tiếp thật vui!")]),
    (12, lesson_card(["Chia gạch theo màu cho dễ tìm.", "Khớp nút rồi ấn chặt để mô hình chắc chắn.", "Không cho gạch vào miệng, chơi xong cất gọn."], (250, 140, 40), (255, 200, 90)), []),
])
INTRO_POINTS = ["Chia gạch theo màu cho dễ tìm.", "Khớp nút rồi ấn chặt để mô hình chắc chắn.", "Không cho gạch vào miệng, chơi xong cất gọn."]

def bg(seed):
    def f(total):
        path = f"/tmp/bbg_{seed}.wav"; music(path, total, seed, beat=0.4); return voice.read_wav(path) * 0.7
    return f

ORDER = ["intro", "car", "train", "ship", "plane", "rocket"]
if __name__ == "__main__":
    if sys.argv[1] == "preview":
        for key in ORDER:
            if key == "intro": slug, title, scenes = INTRO
            else: slug, title, scenes = build_film(key)
            tiles = []
            for dur, fn, subs in scenes[1:]:
                tt = dur * 0.9; img = fn(tt, dur); cur = None
                for st, txt in subs:
                    if tt >= st * dur: cur = txt
                tiles.append(subtitle(img, cur).convert("RGB").resize((480, 270)))
            sheet = Image.new("RGB", (1440, 270 * ((len(tiles) + 2) // 3)))
            for i, im in enumerate(tiles): sheet.paste(im, ((i % 3) * 480, (i // 3) * 270))
            sheet.save(f"/home/user/render/frames/brick_{key}.png")
        print("ok"); sys.exit()
    for key in sys.argv[2:]:
        if key == "intro":
            slug, title, scenes = INTRO; p = INTRO_POINTS
            extra = {0: f"{title}.", len(scenes) - 1: f"Điều cần nhớ. Một. {p[0]} Hai. {p[1]} Ba. {p[2]}"}
        else:
            slug, title, scenes = build_film(key); extra = {0: f"{title}. Mình cùng lắp từng bước nhé."}
        voice.render_voiced(slug, scenes, sys.argv[1], subtitle, bg(ORDER.index(key) * 31 + 3), extra)
