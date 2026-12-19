# The Faster The Heartbeat, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "HEARTBEATS PER MINUTE"
START = 0.0
FMT = lambda v: "{:,}".format(int(round(v)))
STOPS = [(T("zero"), 0), (T("two", "beats"), 2), (T("seventy"), 70), (T("six", "hundred"), 600), (T("one", "thousand", "two"), 1260), (T("one", "thousand", "five"), 1500)]
BG0, BG1 = ((140, 52, 72), (70, 22, 36)), ((32, 0, 8), (6, 0, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 200, 210), 0, False, False, False, 1.0
YELLOW = {"frog", "whale", "you", "mouse", "hummingbird", "etruscan", "shrew", "spring", "night", "billion"}
RED = {"weirder", "stops", "starve", "freezes"}
SFX = [[T("stops") - 0.1, "thud", 0.7], [T("comes", "back") - 0.1, "boing", 0.6]]
PH = [0.0]

def beat(t):                      # a pulse 0..1 at the current heart rate (whole beats only, so it never stutters backwards)
    bpm = 72 if t < STOPS[0][0] else counter(t)
    p = (t * bpm / 60) % 1.0
    return math.exp(-p * 9) if bpm > 0.5 else 0

def ecg(d, t, a):
    bpm = counter(t); pts = []
    for x in range(0, W + 1, 8):
        tt = t - (W - x) / 400.0
        p = (tt * bpm / 60) % 1.0 if bpm > 0.5 else 0.5
        y = -160 if 0.02 < p < 0.04 else 60 if 0.04 <= p < 0.06 else 0
        pts.append((x, 1250 + y))
    d.line(pts, fill=(120, 255, 150, int(220 * a)), width=6)

def facts(d, t):
    ecg(d, t, 1)
    emo("❤", 900, 420, 120 * (1 + 0.3 * beat(t)), 1)
    a = seg(-1, t)
    if a: emo("❤", 540, 820, 460 * (1 + 0.15 * beat(t)), a)
    a = seg(0, t)
    if a:
        k = ease((t - T("thaws") + 0.2) / 1.0) if t > T("thaws") - 0.2 else 0
        emo("🐸", 540, 840 - 120 * max(0, math.sin((t - T("comes", "back")) * 6)) * (t > T("comes", "back")), 420, a)
        d.rounded_rectangle([260, 580, 820, 1100], radius=50, fill=(190, 230, 255, int(150 * a * (1 - k))), outline=(240, 250, 255, int(220 * a * (1 - k))), width=8)
    pill(d, "FROZEN SOLID", 1380, fade(t, T("freezes") - 0.2, T("thaws") - 0.2), (130, 200, 255))
    pill(d, "BACK TO LIFE", 1380, fade(t, T("thaws") - 0.2, STOPS[1][0] - 0.2), (130, 230, 120))
    a = seg(1, t)
    if a: emo("🐋", 540, 760 + (t - STOPS[1][0]) * 40, 560, a, rot=-20)
    pill(d, "TWICE A MINUTE", 1380, fade(t, T("twice") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a: emo("🧍", 540, 820, 560, a)
    pill(d, "3 BILLION BEATS IN A LIFETIME", 1380, fade(t, T("three", "billion") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a: emo("🐭", 540, 840, 440, a)
    pill(d, "10 BEATS EVERY SECOND", 1380, fade(t, T("ten", "beats") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        night = ease((t - T("at", "night") + 0.2) / 0.6)
        d.rectangle([0, 330, W, 1340], fill=(10, 15, 50, int(170 * a * night)))
        if night > 0: emo("🌙", 820, 500, 180, a * night)
        emo("🐦", 520, 840, 380, a, rot=8 * math.sin(t * 40) * (1 - night))
    pill(d, "SLOWS DOWN EVERY NIGHT", 1380, fade(t, T("at", "night") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a: emo("🐁", 540 + math.sin(t * 17) * 10, 860, 420, a)
    pill(d, "25 BEATS EVERY SECOND", 1380, fade(t, T("twenty", "five") - 0.2, T("starve") - 0.2), (239, 68, 68))
    pill(d, "COULD STARVE IN HOURS", 1380, fade(t, T("starve") - 0.2, DUR + 1), (239, 68, 68))
