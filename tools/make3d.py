"""Pipeline: plan voice -> Blender render -> composite subtitles and cards -> mp4.
python3 make3d.py plan|compose STORY_JSON OUTDIR"""
import sys, json, os, subprocess
sys.path.insert(0, "/home/user/render")
from PIL import Image
import voice, kids
from kids import title_card, subtitle, music
import funny100  # registers speakers/voices
FPS = 24; W, H = 1280, 720
cmd, story_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
st = json.load(open(story_path)); os.makedirs(out, exist_ok=True)
Hn, h = funny100.HEROES[st["Hkey"]][:2]; Fn, f = funny100.HEROES[st["Fkey"]][:2]
ctx = dict(Hn=Hn, h=h, Fn=Fn, f=f)
# gentler voices: no heavy pitch shifting, slower and clearer
voice.NARRATOR = (1.0, 1.18); voice.VOICES[h] = (1.05, 1.1); voice.VOICES[f] = (0.95, 1.12)
scenes = [(4, None, [])] + [(s["dur"], None, [(0, s["narr"].format(**ctx)), (0.5, s["line"].format(**ctx))]) for s in st["scenes"]] + [(7, None, [])]
extra = {0: st["title"].format(**ctx) + ".", len(scenes) - 1: "Hết rồi. " + st["lesson"]}
planned = voice.plan(scenes, extra=extra)
if cmd == "plan":
    def bg(total):
        p = "/tmp/b3d_bg.wav"; music(p, total, 11, beat=0.34); return voice.read_wav(p) * 0.85
    audio, total = voice.mix(planned, bg(sum(p[0] for p in planned))); voice.write_wav(f"{out}/voice.wav", audio)
    def who(txt):
        if not txt or ":" not in txt: return None
        n = txt.split(":")[0]; return "H" if n == h else ("F" if n == f else None)
    plan = dict(fps=FPS, w=W, h=H, samples=st.get("samples", 12), H=st["H3d"], F=st["F3d"], set=st.get("set", "garden"), lanterns=st.get("lanterns", False), night=st.get("night", False),
                scenes=[dict(type=s["type"], o=s.get("o", {}), dur=p[0], segs=[(sg[0], sg[1], who(sg[4])) for sg in p[3]]) for s, p in zip(st["scenes"], planned[1:-1])])
    json.dump(plan, open(f"{out}/plan.json", "w"))
    print("intro", planned[0][0], "outro", planned[-1][0], "3d frames", int(sum(s["dur"] for s in plan["scenes"]) * FPS))
else:
    c1, c2 = st["c1"], st["c2"]
    from PIL import ImageFilter, ImageDraw
    from kids import ctext, font, FB
    import textwrap
    nfr = len([x for x in os.listdir(out) if x.startswith("f_")])
    def card(frame_path, big, small, tag):
        base = Image.open(frame_path).convert("RGBA") if os.path.exists(frame_path) else Image.new("RGBA", (W, H), (60, 80, 120, 255))
        base = base.filter(ImageFilter.GaussianBlur(7)); base = Image.alpha_composite(base, Image.new("RGBA", (W, H), (20, 20, 40, 120)))
        def f(t, dur):
            img = base.copy(); d = ImageDraw.Draw(img); k = min(1, t / 0.8)
            lines = textwrap.wrap(big, 22)
            y = 250 - 40 * len(lines) + (1 - k) * 30
            for i, ln in enumerate(lines):
                ctext(d, W / 2 + 3, y + i * 86 + 3, ln, font(FB, 74), (0, 0, 0, 160)); ctext(d, W / 2, y + i * 86, ln, font(FB, 74), (255, 255, 255, 255))
            yy = y + len(lines) * 86 + 24
            for i, ln in enumerate(textwrap.wrap(small, 40)): ctext(d, W / 2, yy + i * 46, ln, font(FB, 36), (255, 225, 150, 255))
            d.rounded_rectangle((W / 2 - 170, 600, W / 2 + 170, 652), 26, fill=tuple(c1) + (255,)); ctext(d, W / 2, 607, tag, font(FB, 28), (255, 255, 255, 255))
            return img
        return f
    cards = {0: card(f"{out}/f_0000.jpg", st["title"].format(**ctx), st["sub"], "Phim hoạt hình 3D"), len(planned) - 1: card(f"{out}/f_{max(0, nfr - 1):04d}.jpg", "Hết", st["lesson"], "Cảm ơn bạn đã xem")}
    dst = f"{out}/{st['slug']}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{out}/voice.wav",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", dst], stdin=subprocess.PIPE)
    black = Image.new("RGB", (W, H)); fidx = 0; cache = {}
    for si, entry in enumerate(planned):
        newdur, _, odur, segs, clips = entry
        for i in range(int(newdur * FPS)):
            t = i / FPS; txt = None
            for (s0, L2, o0, L, tx) in segs:
                if s0 <= t < s0 + L2: txt = tx
            if si in cards: img = cards[si](min(t, odur - 1e-3) * odur / newdur, odur)
            else:
                path = f"{out}/f_{fidx:04d}.jpg"; fidx += 1
                img = Image.open(path).convert("RGBA") if os.path.exists(path) else Image.new("RGBA", (W, H))
            if txt:
                if txt not in cache: L_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); subtitle(L_, txt); cache[txt] = L_
                img = Image.alpha_composite(img.convert("RGBA"), cache[txt])
            img = img.convert("RGB"); fade = min(1, t / 0.4, (newdur - t) / 0.4)
            if fade < 1: img = Image.blend(black, img, max(0, fade))
            p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait(); print(dst)
