# python shorts/ocean_deep/make_ocean.py [--sheet]   (run from the town-story-engine folder)
# Draws the "deeper = creepier" ocean facts Short: dark gradient that sinks with depth, a depth counter, marine snow,
# simple silhouettes per fact, one-word captions. Voice: audio/vo.wav + timings.json (vo_prep). Music: a dark synth drone.
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
W, H, FPS = 1080, 1920, 30
tm = json.load(open(os.path.join(HERE, "timings.json")))
WORDS = [w.lower().strip('".,!?;:') for w in tm["words"]]
STARTS = [t[0] for t in tm["times"]]
DUR = tm["duration"] + 0.8
FONT = os.path.join(ROOT, "assets", "fonts", "Montserrat-900.ttf")
_fc = {}
def font(s):
    s = int(s)
    if s not in _fc: _fc[s] = ImageFont.truetype(FONT, s)
    return _fc[s]

def T(*seq, n=0):
    """start time of the n-th occurrence of these consecutive words"""
    hits = [i for i in range(len(WORDS) - len(seq) + 1) if tuple(WORDS[i:i + len(seq)]) == seq]
    return STARTS[hits[n]]

# ---------------------------------------------------------------- depth track (metres) and darkness
STOPS = [(T("two", "hundred"), 200), (T("one", "thousand"), 1000), (T("two", "thousand"), 2000),
         (T("four", "thousand"), 4000), (T("eleven", "thousand"), 10935)]
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def depth(t):
    m = 0.0
    for ts, v in STOPS:
        m = m + (v - m) * ease((t - ts + 0.6) / 1.3)
    return m
dark = lambda t: min(1, math.log10(1 + depth(t)) / math.log10(11000))
def fade(t, t0, t1, f=0.35): return max(0, min(1, (t - t0) / f, (t1 - t) / f))

# ---------------------------------------------------------------- background
yy = np.linspace(0, 1, H)[:, None, None]
def grad(top, bot): return (np.array(top)[None, None] * (1 - yy) + np.array(bot)[None, None] * yy) * np.ones((1, W, 1))
BG0, BG1 = grad((58, 160, 216), (8, 60, 104)), grad((2, 10, 20), (0, 0, 2))
rs = np.random.RandomState(3)
SNOW = [(rs.uniform(0, W), rs.uniform(0, H), rs.uniform(1.5, 5), rs.uniform(0.5, 1.6), rs.uniform(80, 200)) for _ in range(140)]
BUB = [(rs.uniform(150, 930), rs.uniform(900, 1900), rs.uniform(8, 26), rs.uniform(0.8, 1.4)) for _ in range(40)]

YELLOW = {"ocean", "creepier", "shark", "america", "greenland", "four", "hundred", "years", "washington", "squid", "eyes",
          "dinner", "plates", "lakes", "bottom", "bloop", "mariana", "trench", "thousand", "mars", "quarter", "sunlight", "loud"}
RED = {"pitch", "black", "forever", "toxic", "never", "crush", "creepiest", "found", "probably", "gone"}

def poly(d, pts, cx, cy, s, fill, flip=1):
    d.polygon([(cx + flip * x * s, cy + y * s) for x, y in pts], fill=fill)

def shark(d, cx, cy, s, a, t):
    col = (66, 86, 92, int(255 * a))
    sw = math.sin(t * 2.2) * 12
    poly(d, [(-200, 0), (-120, -35), (0, -55), (120, -42), (200, -12), (222, 6), (190, 26), (100, 40), (0, 46), (-120, 30)], cx, cy, s, col)
    poly(d, [(-10, -50), (35, -115), (65, -44)], cx, cy, s, col)
    poly(d, [(-190, 0), (-265, -75 + sw), (-238, 0), (-265, 62 + sw)], cx, cy, s, col)
    poly(d, [(40, 30), (-5, 95), (85, 36)], cx, cy, s, col)
    d.ellipse([cx + 165 * s - 7, cy - 12 * s - 7, cx + 165 * s + 7, cy - 12 * s + 7], fill=(150, 230, 210, int(200 * a)))

def squid(d, cx, cy, s, a, t):
    col = (120, 30, 40, int(235 * a))
    poly(d, [(-300, 0), (-260, -40), (-120, -70), (40, -60), (70, 0), (40, 60), (-120, 70), (-260, 40)], cx, cy, s, col)
    poly(d, [(-300, 0), (-360, -60), (-330, 0), (-360, 60)], cx, cy, s, col)
    for k in range(8):
        y0 = -45 + k * 13
        pts = [(cx + (60 + j * 30) * s, cy + (y0 + math.sin(t * 2 + j * 0.6 + k) * (6 + j * 2.5) + (y0 * j * 0.08)) * s) for j in range(10 if k in (3, 4) else 7)]
        d.line(pts, fill=col, width=max(3, int(12 * s)))
    r = 34 * s
    glow = int(180 * a * (0.75 + 0.25 * math.sin(t * 3)))
    d.ellipse([cx - r * 1.8, cy - 10 * s - r * 1.8, cx + r * 1.8, cy - 10 * s + r * 1.8], fill=(120, 200, 255, glow // 5))
    d.ellipse([cx - r, cy - 10 * s - r, cx + r, cy - 10 * s + r], fill=(220, 240, 255, int(255 * a)))
    d.ellipse([cx - r * 0.5, cy - 10 * s - r * 0.5, cx + r * 0.5, cy - 10 * s + r * 0.5], fill=(10, 10, 20, int(255 * a)))

def fish(d, cx, cy, s, a, col=(170, 200, 210)):
    c = col + (int(230 * a),)
    d.ellipse([cx - 40 * s, cy - 16 * s, cx + 40 * s, cy + 16 * s], fill=c)
    poly(d, [(-35, 0), (-70, -22), (-70, 22)], cx, cy, s, c)

def pill(d, text, cy, a, color=(250, 204, 21), size=64):
    if a <= 0: return
    f = font(size); w = d.textlength(text, font=f); pad = 30
    d.rounded_rectangle([W / 2 - w / 2 - pad, cy - size * 0.75, W / 2 + w / 2 + pad, cy + size * 0.85], radius=size, fill=(0, 0, 0, int(170 * a)))
    d.text((W / 2 - w / 2, cy - size * 0.6), text, font=f, fill=color + (int(255 * a),))

def frame(t):
    dk = dark(t)
    bg = (BG0 * (1 - dk) + BG1 * dk).astype(np.uint8)
    im = Image.fromarray(bg).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # light rays near the surface
    ra = int(45 * (1 - dk) ** 2)
    if ra > 2:
        for k in range(5):
            x0 = 120 + k * 210 + math.sin(t * 0.6 + k) * 40
            d.polygon([(x0, -10), (x0 + 70, -10), (x0 + 260, H), (x0 + 60, H)], fill=(220, 245, 255, ra))
    # hook: the surface rushes up as we go under, bubbles burst
    if t < 1.2:
        ys = 760 - 900 * ease(t / 1.0)
        d.polygon([(0, -10), (W, -10)] + [(x, ys + math.sin(x / 70 + t * 6) * 22) for x in range(W, -1, -40)], fill=(200, 236, 255, 235))
    if t < 2.2:
        for x, y, r, sp in BUB:
            by = y - (t * 900 * sp) ** 1.05; bx = x + math.sin(t * 8 + y) * 10
            if -50 < by < H:
                d.ellipse([bx - r, by - r, bx + r, by + r], outline=(230, 250, 255, int(200 * (1 - t / 2.2))), width=3)
    # marine snow rises past us faster while we sink
    S = 40 * t + 2600 * dk
    for x, y, r, sp, al in SNOW:
        py = (y - S * sp) % H
        d.ellipse([x - r, py - r, x + r, py + r], fill=(220, 235, 240, int(al * (0.45 + 0.55 * min(1, dk + 0.3)))))
    # ---- the facts
    a = fade(t, T("shark") - 0.3, T("one", "thousand") - 0.2)
    if a: shark(d, -300 + (t - T("shark") + 0.3) * 120, 820, 2.0, a, t)
    pill(d, "UP TO ~400 YEARS", 1160, fade(t, T("four", "hundred"), T("one", "thousand") - 0.2))
    pill(d, "BORN BEFORE 1776?", 1270, fade(t, T("washington") - 0.2, T("one", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("squid") - 0.3, T("two", "thousand") - 0.2)
    if a: squid(d, 560 - (t - T("squid")) * 25, 820, 1.25, a, t)
    pill(d, "EYES = DINNER PLATES", 1160, fade(t, T("plates") - 0.3, T("two", "thousand") - 0.2))
    a = fade(t, T("lakes") - 0.4, T("four", "thousand") - 0.2)
    if a:
        d.polygon([(0, 1080), (300, 1040), (700, 1060), (W, 1030), (W, H), (0, H)], fill=(22, 18, 16, int(255 * a)))
        sh = math.sin(t * 2) * 6
        d.ellipse([170, 1040 + sh, 910, 1170 - sh], fill=(40, 170, 170, int(200 * a)))
        d.ellipse([260, 1070, 820, 1110], fill=(140, 240, 230, int(80 * a)))
        tn = T("never")
        fa = a * (1 if t < tn + 0.4 else max(0, 1 - (t - tn - 0.4) / 0.4))
        if fa: fish(d, 120 + min(1, (t - T("salty") + 0.2) / 2.5) * 420, 900 + max(0, t - tn) * 260, 2.2, fa)
    pill(d, "NEVER SWIMS OUT", 1300, fade(t, T("never"), T("four", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("microphones") - 0.3, T("eleven", "thousand") - 0.4)
    if a:
        tb = T("bloop")
        for k in range(6):
            r = ((t * 260 + k * 140) % 840)
            d.ellipse([W / 2 - r, 820 - r, W / 2 + r, 820 + r], outline=(120, 200, 255, int(160 * a * (1 - r / 840))), width=6)
        amp = 30 + (160 if tb - 0.1 < t < tb + 0.9 else 0) * math.exp(-max(0, t - tb) * 2)
        d.line([(x, 820 + math.sin(x / 24 + t * 14) * amp * math.sin(x / W * math.pi)) for x in range(0, W + 1, 12)], fill=(200, 235, 255, int(230 * a)), width=6)
    pill(d, "THE BLOOP · 1997", 1160, fade(t, T("bloop") - 0.1, T("eleven", "thousand") - 0.4), size=74)
    a = fade(t, T("eleven", "thousand") - 0.2, T("creepiest") - 0.3)
    if a:
        d.polygon([(0, 700), (330, 760), (470, 1450), (610, 1450), (750, 760), (W, 700), (W, H), (0, H)], fill=(12, 14, 18, int(255 * a)))
        pill(d, "MARIANA TRENCH", 560, a, (200, 230, 255), 60)
    pill(d, "1,000x PRESSURE", 1160, fade(t, T("pressure"), T("crush") - 0.15))
    a = fade(t, T("crush") - 0.4, T("things") - 0.1)
    if a:
        sq = 1 - 0.55 * ease((t - T("crush")) / 0.25)
        h = 300 * sq; cx = W / 2
        d.rounded_rectangle([cx - 95, 1000 - h, cx + 95, 1000], radius=26, fill=(200, 205, 215, int(255 * a)))
        d.rectangle([cx - 95, 1000 - h * 0.65, cx + 95, 1000 - h * 0.35], fill=(220, 38, 38, int(255 * a)))
    a = fade(t, T("things") - 0.2, T("creepiest") - 0.3)
    if a: fish(d, 300 + (t - T("things")) * 160, 1250, 1.3, a, (150, 255, 220))
    a = fade(t, T("mapped") - 0.3, T("mars") - 0.1)
    if a:
        d.rounded_rectangle([140, 780, 940, 880], radius=24, outline=(255, 255, 255, int(220 * a)), width=6)
        d.rounded_rectangle([152, 792, 152 + 776 * 0.25 * ease((t - T("mapped")) / 0.8), 868], radius=18, fill=(250, 204, 21, int(255 * a)))
        pill(d, "ONLY ~25% MAPPED", 1000, a)
    a = fade(t, T("mars") - 0.15, T("found") - 0.6)
    if a:
        r = 230
        d.ellipse([W / 2 - r, 820 - r, W / 2 + r, 820 + r], fill=(196, 88, 52, int(255 * a)))
        for ox, oy, cr in ((-80, -60, 40), (70, 40, 55), (-30, 110, 28), (110, -110, 24)):
            d.ellipse([W / 2 + ox - cr, 820 + oy - cr, W / 2 + ox + cr, 820 + oy + cr], fill=(150, 62, 38, int(255 * a)))
    # ending: something opens its eye in the dark
    te = T("found") - 0.9
    if t > te:
        op = ease((t - te) / 0.6) * (1 - 0.9 * max(0, math.sin((t - te - 1.6) * 6)) * (te + 1.6 < t < te + 1.6 + math.pi / 6))
        ew, eh = 300, 120 * op
        if eh > 1:
            d.ellipse([W / 2 - ew - 60, 820 - eh - 60, W / 2 + ew + 60, 820 + eh + 60], fill=(255, 200, 40, 30))
            d.chord([W / 2 - ew, 820 - eh, W / 2 + ew, 820 + eh], 0, 360, fill=(240, 190, 30, 255))
            d.ellipse([W / 2 - 22, 820 - min(eh, 110), W / 2 + 22, 820 + min(eh, 110)], fill=(5, 5, 5, 255))
    # depth counter + gauge
    m = depth(t)
    d.text((W / 2, 120), "DEPTH", font=font(40), fill=(200, 230, 255, 200), anchor="mm")
    d.text((W / 2, 200), "{:,} m".format(int(round(m))), font=font(96), fill=(255, 255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.line([(1020, 320), (1020, 1500)], fill=(255, 255, 255, 90), width=4)
    gy = 320 + 1180 * min(1, math.log10(1 + m) / math.log10(11000))
    d.polygon([(1000, gy), (980, gy - 14), (980, gy + 14)], fill=(250, 204, 21, 255))
    # one-word caption, popping in
    k = max([i for i, s in enumerate(STARTS) if s <= t], default=-1)
    if k >= 0 and t < (STARTS[k + 1] if k + 1 < len(STARTS) else tm["duration"]) and t - STARTS[k] < 1.2:
        w = WORDS[k]; col = (239, 68, 68) if w in RED else (250, 204, 21) if w in YELLOW else (255, 255, 255)
        sz = 120 * (1 + 0.22 * (1 - ease((t - STARTS[k]) / 0.09)))
        txt = tm["words"][k].strip('".,!?;:').upper(); sz *= min(1, 960 / d.textlength(txt, font=font(sz)))   # long words fit the width
        d.text((W / 2, 1520), txt, font=font(sz), fill=col + (255,), anchor="mm", stroke_width=int(sz / 9), stroke_fill=(0, 0, 0, 255))
    im.alpha_composite(lay)
    return im.convert("RGB")

def music(path, dur, sr=48000):
    t = np.arange(int(dur * sr)) / sr
    x = np.zeros_like(t)
    for f, g, lfo in ((36.7, 0.5, 0.05), (73.4, 0.35, 0.07), (110.0, 0.22, 0.09), (87.3, 0.18, 0.06), (146.8, 0.1, 0.11)):
        x += g * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * lfo * t))
    n = np.random.RandomState(1).randn(len(t)); n = np.convolve(n, np.ones(400) / 400, "same")
    x += n * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.03 * t))
    for p in np.arange(2.0, dur, 7.5):                       # a sonar ping with an echo
        for e, g in ((0, 0.35), (0.45, 0.12)):
            i = int((p + e) * sr); L = min(int(1.6 * sr), len(t) - i)
            if L > 0: x[i:i + L] += g * np.sin(2 * np.pi * 1180 * t[:L]) * np.exp(-t[:L] * 3.5)
    x = x / np.abs(x).max() * 0.8
    w = wave.open(path, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == "__main__":
    assert len(STOPS) == 5 and all(a[0] < b[0] for a, b in zip(STOPS, STOPS[1:])), STOPS   # word lookups landed in order
    if "--sheet" in sys.argv:                                  # quick check: one frame every 3 s
        ims = [frame(t).resize((216, 384)) for t in np.arange(0.3, DUR, 3.0)]
        sheet = Image.new("RGB", (216 * 8, 384 * math.ceil(len(ims) / 8)))
        for i, f in enumerate(ims): sheet.paste(f, ((i % 8) * 216, (i // 8) * 384))
        sheet.save(os.path.join(HERE, "sheet.jpg")); print("sheet", len(ims)); sys.exit()
    music(os.path.join(HERE, "audio", "music.wav"), DUR + 1)
    sfx = [[0, "whoosh", 0.9]] + [[ts - 0.5, "whoosh", 0.5] for ts, _ in STOPS] + [[T("bloop"), "thud", 0.9], [T("crush"), "thud", 0.8], [T("found") - 0.9, "ui_glitch", 0.5]]
    json.dump(sfx, open(os.path.join(HERE, "sfx.json"), "w"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % DUR], cwd=HERE, check=True, env=dict(os.environ, MUSIC_DB="16"))
    silent = os.path.join(HERE, "silent.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", silent], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(HERE, "audio", "final_audio.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(HERE, "out.mp4")], check=True)
    print("done ->", os.path.join(HERE, "out.mp4"))
