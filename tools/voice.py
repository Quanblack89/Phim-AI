"""Vietnamese voice-over with espeak-ng: per-character voices, scene time-stretching to fit lines, audio mixing."""
import os, re, subprocess, tempfile, wave, hashlib
import numpy as np

SR = 22050
CACHE = "/home/user/render/vcache"; os.makedirs(CACHE, exist_ok=True)

NARRATOR = (1.05, 1.25)
# (pitch factor, slowness) on the gentle female Piper voice vi_VN-vais1000-medium
VOICES = {
    "Bin": (1.12, 1.0), "An": (1.22, 1.0), "Mẹ": (1.07, 1.08), "Bố": (0.64, 1.0), "Cô giáo": (1.03, 1.08),
    "Người lạ": (0.66, 0.95), "Mai": (1.26, 1.0), "Minh": (1.18, 1.0),
    "LUMEN": (0.82, 1.05), "Trung tâm": (0.72, 0.95), "Ông Tư": (0.6, 1.1), "“Mẹ”": (1.07, 1.12), "Linh": (1.1, 1.02),
    "Bà Nga": (0.92, 1.15), "BOM": (1.1, 0.95), "Khoa": (0.64, 1.0), "Sinh viên": (1.08, 0.95),
    "Phiên bản mới": (1.0, 0.95), "Thông báo": (1.0, 1.0),
}

def split_speaker(text):
    if ":" in text:
        who, rest = text.split(":", 1)
        if who.strip() in VOICES: return who.strip(), rest.strip()
    return None, text

def speakable(s):
    s = s.replace("A.I.", "AI").replace("AI", "ây ai").replace("%", " phần trăm").replace("“", "").replace("”", "").replace("...", ", ")
    return s

def synth(text, voice):
    import ptts
    k, slow = voice
    key = hashlib.md5(f"piper2|{k}|{slow}|{text}".encode()).hexdigest()
    path = f"{CACHE}/{key}.wav"
    if not os.path.exists(path):
        parts = re.findall(r"[^,.!?;:]+[,.!?;:]*", speakable(text))
        pieces = []
        for ptxt in parts:
            ptxt = ptxt.strip()
            if not re.search(r"\w", ptxt): continue
            a, sr = ptts.say(ptxt, "vais1000-medium", length=slow * 1.22, noise=0.42, noise_w=0.6)
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz): a = a[max(0, nz[0] - 150): nz[-1] + 300]
            pieces.append(a)
            gap = 0.32 if ptxt.endswith((",", ";", ":")) else (0.65 if ptxt.endswith((".", "!", "?")) else 0.2)
            pieces.append(np.zeros(int(sr * gap), np.float32))
        a = np.concatenate(pieces[:-1]) if len(pieces) > 1 else pieces[0]
        raw = path + ".raw.wav"; write_wav(raw, (np.clip(a, -1, 1) * 32767).astype(np.int16))
        flt = f"asetrate={SR * k:.0f},aresample={SR},atempo={1 / k:.4f}" if abs(k - 1) > 1e-3 else "anull"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", flt + ",highpass=f=80,equalizer=f=3500:t=q:w=1.2:g=-3,equalizer=f=250:t=q:w=1:g=2", "-ar", str(SR), "-ac", "1", path], check=True)
        os.remove(raw)
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz): a = a[max(0, nz[0] - 200): nz[-1] + 600]
    return a

def plan(scenes, title_lines=None, extra=None):
    """scenes: [(dur, fn, subs)] with subs [(frac, text)]. extra: {scene_index: spoken text} for cards.
    Returns [(new_dur, fn, segments, clips)] where segments map new time -> (orig time, subtitle) and clips [(t_new, audio)]."""
    out = []
    for si, (dur, fn, subs) in enumerate(scenes):
        bounds = [s[0] * dur for s in subs]
        if not subs or bounds[0] > 0: bounds = [0.0] + bounds; texts = [None] + [s[1] for s in subs]
        else: texts = [s[1] for s in subs]
        bounds.append(dur)
        segs, clips, tnew = [], [], 0.0
        for i, txt in enumerate(texts):
            o0, o1 = bounds[i], bounds[i + 1]; L = o1 - o0
            spoken = txt
            if txt is None and extra and si in extra and i == 0: spoken = extra[si]
            audio = None
            if spoken:
                who, line = split_speaker(spoken)
                audio = synth(line, VOICES.get(who, NARRATOR))
                need = len(audio) / SR + 0.3 + (0.6 if i == len(texts) - 1 else 0.25)
                L2 = max(L, need)
            else: L2 = L
            segs.append((tnew, L2, o0, L, txt))
            if audio is not None: clips.append((tnew + 0.3, audio))
            tnew += L2
        out.append((tnew, fn, dur, segs, clips))
    return out

def frame_at(entry, t):
    newdur, fn, odur, segs, clips = entry
    for (s, L2, o0, L, txt) in segs:
        if t < s + L2 or (s, L2) == segs[-1][:2]:
            tv = o0 + min(1.0, (t - s) / L2) * L
            return fn(min(tv, odur - 1e-3), odur), txt

def mix(planned, bg, music_gain=0.45, duck=0.35):
    total = sum(p[0] for p in planned); n = int(total * SR) + SR
    voice = np.zeros(n, np.float32); t0 = 0.0
    for newdur, fn, odur, segs, clips in planned:
        for (tc, a) in clips:
            s = int((t0 + tc) * SR); voice[s:s + len(a)] += a[: n - s]
        t0 += newdur
    if bg is None: bg = np.zeros(n, np.float32)
    bg = np.resize(bg, n).astype(np.float32)
    env = np.convolve((np.abs(voice) > 0.01).astype(np.float32), np.ones(int(SR * 0.3)) / (SR * 0.3), "same")
    gain = music_gain * (1 - (1 - duck) * np.clip(env * 3, 0, 1))
    out = voice / max(1e-6, np.abs(voice).max()) * 0.85 + bg * gain
    out = np.clip(out, -1, 1)
    fd = int(SR * 2); out[-fd:] *= np.linspace(1, 0, fd)
    return (out * 32767).astype(np.int16), total

def write_wav(path, a):
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())

def read_wav(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        if w.getframerate() != SR: a = np.interp(np.arange(0, len(a), w.getframerate() / SR), np.arange(len(a)), a)
    return a

def render_voiced(name, scenes, outdir, subtitle_fn, bg_fn, extra=None, W=1280, H=720, FPS=24):
    from PIL import Image
    planned = plan(scenes, extra=extra)
    total = sum(p[0] for p in planned)
    bg = bg_fn(total)
    audio, _ = mix(planned, bg)
    wav = f"{outdir}/{name}.voice.wav"; write_wav(wav, audio)
    out = f"{outdir}/{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", "-shortest", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    black = Image.new("RGB", (W, H))
    for entry in planned:
        newdur = entry[0]
        for i in range(int(newdur * FPS)):
            t = i / FPS
            img, txt = frame_at(entry, t)
            img = subtitle_fn(img, txt).convert("RGB")
            fade = min(1, t / 0.5, (newdur - t) / 0.5)
            if fade < 1: img = Image.blend(black, img, max(0, fade))
            p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    print(out, round(total, 1), "s", p.returncode)
