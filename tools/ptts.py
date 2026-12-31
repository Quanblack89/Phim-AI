import json, numpy as np, warnings
warnings.filterwarnings("ignore")
from piper import PiperVoice, SynthesisConfig
BASE = "/home/user/tts/sherpa"
_v = {}
def voice(m):
    if m not in _v:
        d = f"{BASE}/vits-piper-vi_VN-{m}"; _v[m] = PiperVoice.load(f"{d}/vi_VN-{m}.onnx", config_path=f"{d}/vi_VN-{m}.onnx.json")
    return _v[m]
def say(text, m, sid=None, length=1.0, noise=0.6, noise_w=0.8):
    v = voice(m)
    cfg = SynthesisConfig(speaker_id=sid, length_scale=length, noise_scale=noise, noise_w_scale=noise_w, sentence_silence=0.45)
    chunks = [c.audio_float_array for c in v.synthesize(text, syn_config=cfg)]
    return np.concatenate(chunks).astype(np.float32), v.config.sample_rate
def f0(a, sr):
    fr = int(sr * 0.04); vals = []
    for i in range(0, len(a) - fr, fr):
        x = a[i:i + fr]
        if np.sqrt((x ** 2).mean()) < 0.03: continue
        x = x - x.mean(); c = np.correlate(x, x, "full")[fr - 1:]
        lo, hi = int(sr / 400), int(sr / 70); k = lo + np.argmax(c[lo:hi])
        if c[k] > 0.3 * c[0]: vals.append(sr / k)
    return float(np.median(vals)) if vals else 0
