# The Shorter The Moment, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "HOW LONG IT LASTS"
START, EPS = 1.0, 1e-47
UNITS = [(1e-3, "MILLISECOND"), (1e-6, "MICROSECOND"), (1e-9, "NANOSECOND"), (1e-12, "PICOSECOND"), (1e-15, "FEMTOSECOND"), (1e-18, "ATTOSECOND"), (1e-21, "ZEPTOSECOND"), (1e-24, "YOCTOSECOND")]
def FMT(v):
    if v >= 0.01: return "%.2f SECONDS" % v
    if v < 1e-24: e = math.floor(math.log10(v)); return "%.1f x 10^%d SECONDS" % (v / 10 ** e, e)
    for u, name in UNITS:
        if v >= u: n = round(v / u); return "%d %s%s" % (n, name, "" if n == 1 else "S")
STOPS = [(T("one", "tenth"), 0.1), (T("five", "thousandths"), 0.005), (T("one", "billionth"), 1e-9), (T("one", "femtosecond"), 1e-15),
         (T("two", "hundred", "forty"), 2.47e-19), (T("the", "planck", "time"), 5.4e-44)]
BG0, BG1 = ((65, 45, 115), (25, 15, 62)), ((5, 0, 16), (0, 0, 4))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 220, 255), 0, False, False, False, 1.15
YELLOW = {"blink", "housefly's", "nanosecond", "ruler", "femtosecond", "lasers", "atoms", "molecule", "planck", "light"}
RED = {"weirder", "breaks", "shortest", "stop", "dark"}
SFX = [[T("ruler") - 0.1, "tick", 0.8], [T("breaks") - 0.1, "ui_glitch", 0.9]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("⏱", 540, 840, 520 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        emo("👁", 540, 840, 560, a)
        k = (t - STOPS[0][0]) % 1.6
        if k < 0.2:
            c = math.sin(math.pi * k / 0.2)
            d.rectangle([230, 650, 850, 650 + 380 * c], fill=(240, 195, 160, int(255 * a)))
    pill(d, "YOUR BRAIN HIDES IT", 1380, fade(t, T("brain") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        emo("🪰", 540, 860, 460, a, rot=12 * math.sin(t * 60))
        for s in (-1, 1): d.arc([540 - 320, 600, 540 + 320, 1120], 200 if s < 0 else 300, 240 if s < 0 else 340, fill=(255, 255, 255, int(120 * a)), width=6)
    pill(d, "200 FLAPS A SECOND", 1380, fade(t, T("two", "hundred") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rectangle([90, 900, 990, 1000], fill=(250, 210, 80, int(255 * a)))
        for i in range(31): d.line([(90 + i * 30, 900), (90 + i * 30, 940 if i % 5 else 960)], fill=(60, 50, 20, int(255 * a)), width=4)
        k = ((t - T("light", "travels")) % 2.0) / 1.2 if t > T("light", "travels") else 0
        x = 90 + 900 * min(1, k)
        d.line([(90, 820), (x, 820)], fill=(255, 255, 200, int(255 * a)), width=14); glow(d, x, 820, 20, (255, 255, 200), a)
    pill(d, "LIGHT ONLY GOES 30 CM", 1380, fade(t, T("light", "travels") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        for j in range(5):
            x, y = 300 + j * 120 + 25 * math.sin(t * 7 + j), 860 + (j % 2) * 120 + 20 * math.cos(t * 9 + j)
            circ(d, x, y, 50, fill=(120, 180, 255, int(255 * a))); circ(d, x - 14, y - 14, 14, fill=(220, 240, 255, int(255 * a)))
        d.line([(0, 700), (W, 700)], fill=(255, 60, 60, int(200 * a * (0.5 + 0.5 * math.sin(t * 30)))), width=8)
    pill(d, "FILMING ATOMS MOVE", 1380, fade(t, T("film") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        circ(d, 450, 860, 110, fill=(255, 120, 120, int(255 * a))); circ(d, 630, 860, 110, fill=(255, 120, 120, int(255 * a)))
        x = 100 + ((t - STOPS[4][0]) * 400) % 900
        d.line([(x - 120 + i * 10, 860 + 40 * math.sin(i)) for i in range(25)], fill=(255, 255, 160, int(255 * a)), width=8)
    pill(d, "SHORTEST TIME EVER MEASURED", 1380, fade(t, T("shortest", "time", "ever") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        rs2 = np.random.RandomState(int(t * 12))
        for _ in range(60):
            x, y = rs2.randint(0, 27) * 40, rs2.randint(8, 34) * 40
            d.rectangle([x, y, x + 40, y + 40], fill=(int(rs2.randint(80, 255)), 60, int(rs2.randint(120, 255)), int(140 * a)))
    pill(d, "PHYSICS BREAKS DOWN", 1380, fade(t, T("breaks") - 0.2, DUR + 1), (239, 68, 68))
