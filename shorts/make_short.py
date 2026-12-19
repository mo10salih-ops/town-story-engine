# python shorts/make_short.py shorts/<name> [--sheet]      (run from the town-story-engine folder)
# One "the further you go, the creepier it gets" Short: a counter that ticks from stop to stop, a background that
# darkens as we go, drifting particles, simple shapes per fact, one-word captions, the voice and a dark drone.
# Each video folder holds script.txt, timings.json + audio/vo.wav (vo_prep) and facts.py: its stops, colours and
# drawings. facts.py runs inside this file's namespace, so it can use T, fade, ease, pill, poly, fish, ... directly.
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = os.path.abspath(sys.argv[1])
W, H, FPS = 1080, 1920, 30
tm = json.load(open(os.path.join(CLIP, "timings.json")))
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
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def fade(t, t0, t1, f=0.35): return max(0, min(1, (t - t0) / f, (t1 - t) / f))
def poly(d, pts, cx, cy, s, fill, flip=1): d.polygon([(cx + flip * x * s, cy + y * s) for x, y in pts], fill=fill)
def circ(d, cx, cy, r, **k): r = max(0, r); d.ellipse([cx - r, cy - r, cx + r, cy + r], **k)   # growing rings start below 0

def pill(d, text, cy, a, color=(250, 204, 21), size=64):
    if a <= 0: return
    f = font(size); w = d.textlength(text, font=f)
    if w > 940: f = font(size * 940 / w); size = size * 940 / w; w = d.textlength(text, font=f)
    pad = 30
    d.rounded_rectangle([W / 2 - w / 2 - pad, cy - size * 0.75, W / 2 + w / 2 + pad, cy + size * 0.85], radius=size, fill=(0, 0, 0, int(170 * a)))
    d.text((W / 2 - w / 2, cy - size * 0.6), text, font=f, fill=color + (int(255 * a),))

def fish(d, cx, cy, s, a, col=(170, 200, 210)):
    c = col + (int(230 * a),)
    d.ellipse([cx - 40 * s, cy - 16 * s, cx + 40 * s, cy + 16 * s], fill=c)
    poly(d, [(-35, 0), (-70, -22), (-70, 22)], cx, cy, s, c)

def glow(d, cx, cy, r, col, a, k=1.9):
    circ(d, cx, cy, r * k, fill=col + (int(35 * a),)); circ(d, cx, cy, r * (1 + k) / 2, fill=col + (int(60 * a),))

def planet(d, cx, cy, r, col, a, bands=(), spots=(), ring=None):
    """bands: (dy, half_height, colour) stripes; spots: (dx, dy, radius, colour); ring: colour of a flat ring"""
    if ring: d.arc([cx - 1.9 * r, cy - 0.45 * r, cx + 1.9 * r, cy + 0.45 * r], 180, 360, fill=ring + (int(255 * a),), width=int(r * 0.12))
    circ(d, cx, cy, r, fill=col + (int(255 * a),))
    for dy, h, c in bands:
        w = r * math.sqrt(max(0, 1 - (dy / r) ** 2)) * 0.98
        d.ellipse([cx - w, cy + dy - h, cx + w, cy + dy + h], fill=c + (int(255 * a),))
    for dx, dy, rr, c in spots: circ(d, cx + dx, cy + dy, rr, fill=c + (int(255 * a),))
    if ring: d.arc([cx - 1.9 * r, cy - 0.45 * r, cx + 1.9 * r, cy + 0.45 * r], 0, 180, fill=ring + (int(255 * a),), width=int(r * 0.12))

def earth(d, cx, cy, r, a):
    planet(d, cx, cy, r, (40, 110, 220), a, spots=[(-0.3 * r, -0.2 * r, 0.35 * r, (60, 170, 90)), (0.35 * r, 0.25 * r, 0.3 * r, (70, 180, 95))])

def iss(d, cx, cy, s, a):
    c, p = (220, 225, 235, int(255 * a)), (50, 80, 160, int(255 * a))
    d.rectangle([cx - 170 * s, cy - 7 * s, cx + 170 * s, cy + 7 * s], fill=c)
    for x in (-150, -105, 105, 150):
        d.rectangle([cx + (x - 18) * s, cy - 95 * s, cx + (x + 18) * s, cy - 12 * s], fill=p)
        d.rectangle([cx + (x - 18) * s, cy + 12 * s, cx + (x + 18) * s, cy + 95 * s], fill=p)
    d.rounded_rectangle([cx - 55 * s, cy - 22 * s, cx + 55 * s, cy + 22 * s], radius=int(15 * s), fill=c)

EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
_ec = {}
def emo(ch, cx, cy, size, a=1, flip=False, rot=0):
    """paste a colour emoji (single code point) centred at cx, cy, size px across"""
    if a <= 0 or size < 2: return
    if ch not in _ec:
        im = Image.new("RGBA", (200, 200)); ImageDraw.Draw(im).text((100, 100), ch, font=ImageFont.truetype(EMOJI, 109), embedded_color=True, anchor="mm")
        _ec[ch] = im.crop(im.getbbox())
    e = _ec[ch]; k = size / max(e.size); e = e.resize((max(1, int(e.width * k)), max(1, int(e.height * k))), Image.LANCZOS)
    if flip: e = e.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: e = e.rotate(rot, expand=True, resample=Image.BICUBIC)
    if a < 1: e.putalpha(e.getchannel("A").point(lambda v: int(v * a)))
    IM.paste(e, (int(cx - e.width / 2), int(cy - e.height / 2)), e)

NAMES = [(1e27, "OCTILLION"), (1e24, "SEPTILLION"), (1e21, "SEXTILLION"), (1e18, "QUINTILLION"), (1e15, "QUADRILLION"),
         (1e12, "TRILLION"), (1e9, "BILLION"), (1e6, "MILLION")]
def big(v, unit=""):
    """2,500 / 2.69 MILLION / 20 QUADRILLION"""
    for n, w in NAMES:
        if v >= n: return "%s %s%s" % (("%.3g" % (v / n)), w, unit)
    return "{:,}".format(int(round(v))) + unit

def seg(i, t):
    """visibility of scene i: from just before stop i to just before stop i+1 (-1 = the intro, before the first stop)"""
    t0 = -1 if i < 0 else STOPS[i][0] - 0.3
    return fade(t, t0, STOPS[i + 1][0] - 0.2 if i + 1 < len(STOPS) else DUR + 1)

# ---------------------------------------------------------------- theme defaults (facts.py overrides any of them)
LABEL = "DEPTH"
FMT = lambda v: "{:,} m".format(int(round(v)))
START, EPS = 0.0, 1.0                     # counter start; it eases between stops in log10(v + EPS)
BG0 = ((58, 160, 216), (8, 60, 104))      # (top, bottom) at the start ...
BG1 = ((2, 10, 20), (0, 0, 2))            # ... and at the last stop
DOTS = (220, 235, 240)                    # drifting particles (marine snow / stars / dust)
RISE = 1                                  # +1 particles drift up (we sink), -1 down (we rise), 0 twinkle in place
STREAK = 0                                # > 0: particles are speed lines this long
RAYS = SURFACE = True                     # ocean only: light rays + the water surface in the hook
PING = True                               # sonar pings in the music
PITCH = 1.0                               # music pitch
YELLOW, RED, SFX, STOPS = set(), set(), [], []
def facts(d, t): pass
exec(open(os.path.join(CLIP, "facts.py")).read())

def counter(t):
    g = lambda v: math.log10(v + EPS)
    x = g(START)
    for ts, v in STOPS:
        x = x + (g(v) - x) * ease((t - ts + 0.6) / 1.3)
    return 10 ** x - EPS
def prog(t): return sum(ease((t - ts + 0.6) / 1.3) for ts, _ in STOPS) / len(STOPS)

yy = np.linspace(0, 1, H)[:, None, None]
def grad(tb): return (np.array(tb[0])[None, None] * (1 - yy) + np.array(tb[1])[None, None] * yy) * np.ones((1, W, 1))
G0, G1 = grad(BG0), grad(BG1)
rs = np.random.RandomState(3)
SNOW = [(rs.uniform(0, W), rs.uniform(0, H), rs.uniform(1.5, 5), rs.uniform(0.5, 1.6), rs.uniform(80, 200), rs.uniform(0, 6)) for _ in range(140)]
BUB = [(rs.uniform(150, 930), rs.uniform(900, 1900), rs.uniform(8, 26), rs.uniform(0.8, 1.4)) for _ in range(40)]
RAYS_OUT = [(rs.uniform(0, 2 * math.pi), rs.uniform(0.6, 1.4)) for _ in range(70)]

def frame(t):
    global IM
    dk = prog(t)
    IM = im = Image.fromarray((G0 * (1 - dk) + G1 * dk).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")                             # RGBA on an RGB image blends each shape over what is below
    ra = int(45 * (1 - dk) ** 2) if RAYS else 0
    if ra > 2:
        for k in range(5):
            x0 = 120 + k * 210 + math.sin(t * 0.6 + k) * 40
            d.polygon([(x0, -10), (x0 + 70, -10), (x0 + 260, H), (x0 + 60, H)], fill=(220, 245, 255, ra))
    # hook: the water surface rushes up and bubbles burst (ocean), or a warp burst of streaks (everything else)
    if SURFACE and t < 1.2:
        ys = 760 - 900 * ease(t / 1.0)
        d.polygon([(0, -10), (W, -10)] + [(x, ys + math.sin(x / 70 + t * 6) * 22) for x in range(W, -1, -40)], fill=(200, 236, 255, 235))
    if SURFACE and t < 2.2:
        for x, y, r, sp in BUB:
            by = y - (t * 900 * sp) ** 1.05; bx = x + math.sin(t * 8 + y) * 10
            if -50 < by < H: circ(d, bx, by, r, outline=(230, 250, 255, int(200 * (1 - t / 2.2))), width=3)
    if not SURFACE and t < 1.6:
        for ang, sp in RAYS_OUT:
            r0 = (t * 1400 * sp) ** 1.1; r1 = r0 + 60 + 200 * t * sp
            d.line([(W / 2 + math.cos(ang) * r0, 820 + math.sin(ang) * r0), (W / 2 + math.cos(ang) * r1, 820 + math.sin(ang) * r1)],
                   fill=DOTS + (int(230 * (1 - t / 1.6)),), width=5)
    S = 40 * t + 2600 * dk
    for x, y, r, sp, al, ph in SNOW:
        py = (y - RISE * S * sp) % H
        tw = 1 if RISE else 0.55 + 0.45 * math.sin(t * 2.5 + ph)
        c = DOTS + (int(al * tw * (0.45 + 0.55 * min(1, dk + 0.3))),)
        if STREAK: d.line([(x, py), (x, py + RISE * STREAK * sp)], fill=c, width=int(r))     # speed lines
        else: circ(d, x, py, r, fill=c)
    facts(d, t)
    # counter + progress gauge
    d.text((W / 2, 120), LABEL, font=font(40), fill=(200, 230, 255, 200), anchor="mm")
    txt = FMT(counter(t)); sz = 96 * min(1, 1000 / d.textlength(FMT(counter(t)), font=font(96)))
    d.text((W / 2, 200), txt, font=font(sz), fill=(255, 255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.line([(1020, 320), (1020, 1500)], fill=(255, 255, 255, 90), width=4)
    gy = 320 + 1180 * dk
    d.polygon([(1000, gy), (980, gy - 14), (980, gy + 14)], fill=(250, 204, 21, 255))
    # one-word caption, popping in
    k = max([i for i, s in enumerate(STARTS) if s <= t], default=-1)
    if k >= 0 and t < (STARTS[k + 1] if k + 1 < len(STARTS) else tm["duration"]) and t - STARTS[k] < 1.2:
        w = WORDS[k]; col = (239, 68, 68) if w in RED else (250, 204, 21) if w in YELLOW else (255, 255, 255)
        sz = 120 * (1 + 0.22 * (1 - ease((t - STARTS[k]) / 0.09)))
        txt = tm["words"][k].strip('".,!?;:').upper(); sz *= min(1, 960 / d.textlength(txt, font=font(sz)))   # long words fit the width
        d.text((W / 2, 1520), txt, font=font(sz), fill=col + (255,), anchor="mm", stroke_width=int(sz / 9), stroke_fill=(0, 0, 0, 255))
    return im

def music(path, dur, sr=48000):
    t = np.arange(int(dur * sr)) / sr
    x = np.zeros_like(t)
    for f, g, lfo in ((36.7, 0.5, 0.05), (73.4, 0.35, 0.07), (110.0, 0.22, 0.09), (87.3, 0.18, 0.06), (146.8, 0.1, 0.11)):
        x += g * np.sin(2 * np.pi * f * PITCH * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * lfo * t))
    n = np.random.RandomState(1).randn(len(t)); n = np.convolve(n, np.ones(400) / 400, "same")
    x += n * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.03 * t))
    for p in np.arange(2.0, dur, 7.5):                       # a sonar ping with an echo (or a soft high chime)
        for e, g in ((0, 0.35), (0.45, 0.12)):
            i = int((p + e) * sr); L = min(int(1.6 * sr), len(t) - i)
            if L > 0: x[i:i + L] += g * np.sin(2 * np.pi * (1180 if PING else 880 * PITCH) * t[:L]) * np.exp(-t[:L] * 3.5) * (1 if PING else 0.5)
    x = x / np.abs(x).max() * 0.8
    w = wave.open(path, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

if __name__ == "__main__":
    assert STOPS and all(a[0] < b[0] for a, b in zip(STOPS, STOPS[1:])), STOPS     # word lookups landed in order
    if "--sheet" in sys.argv:                                  # quick check: one frame every 3 s
        for ts, v in STOPS: i = STARTS.index(ts); print("stop %5.1fs %-12s <- %s" % (ts, FMT(v), " ".join(WORDS[i:i + 4])))
        at = sys.argv[sys.argv.index("--sheet") + 1:]          # optional: --sheet 12.5,30 checks those seconds
        ims = [frame(t).resize((216, 384)) for t in ([float(x) for x in at[0].split(",")] if at else np.arange(0.3, DUR, 3.0))]
        sheet = Image.new("RGB", (216 * 8, 384 * math.ceil(len(ims) / 8)))
        for i, f in enumerate(ims): sheet.paste(f, ((i % 8) * 216, (i // 8) * 384))
        sheet.save(os.path.join(CLIP, "sheet.jpg")); print("sheet", len(ims)); sys.exit()
    music(os.path.join(CLIP, "audio", "music.wav"), DUR + 1)
    json.dump([[0, "whoosh", 0.9]] + [[ts - 0.5, "whoosh", 0.5] for ts, _ in STOPS] + SFX, open(os.path.join(CLIP, "sfx.json"), "w"))
    subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % DUR], cwd=CLIP, check=True, env=dict(os.environ, MUSIC_DB="16"))
    silent = os.path.join(CLIP, "silent.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", silent], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(CLIP, "audio", "final_audio.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(CLIP, "out.mp4")], check=True)
    print("done ->", os.path.join(CLIP, "out.mp4"))
