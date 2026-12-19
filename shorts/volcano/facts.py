# The Bigger The Eruption, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "ERUPTION SIZE"
START = 0.05
FMT = lambda v: ("%.1f" % v if v < 10 else big(v)) + " CUBIC KM"
STOPS = [(T("one", "cubic"), 1), (T("ten", "cubic"), 10), (T("one", "hundred", "fifty"), 150), (T("two", "thousand", "eight"), 2800), (T("millions", "of"), 3e6)]
BG0, BG1 = ((150, 115, 95), (80, 52, 42)), ((28, 6, 0), (6, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (170, 160, 150), -1, False, False, False, 0.8
YELLOW = {"saint", "helens", "pinatubo", "tambora", "toba", "yellowstone", "siberian", "traps", "summer", "june", "supervolcano", "states"}
RED = {"scarier", "great", "dying", "disappeared", "forever", "died"}
SFX = [[T("slid") - 0.1, "thud", 0.8], [T("blasted") - 0.1, "punch", 0.8], [T("great", "dying") - 0.1, "thud", 1.0]]

def volcano(d, a, side=False, h=1.0):
    pts = [(-560, 0), (-140, -380 * h), (-40, -350 * h), (60, -380 * h), (560, 0)] if not side else [(-560, 0), (-140, -380 * h), (40, -260 * h), (200, -150 * h), (560, 0)]
    poly(d, pts, 540, 1330, 1, (95, 75, 65, int(255 * a)))

def plume(d, a, t, size, col=(110, 105, 100), top=None):
    r0 = 60 + size; top = 940 - size * 1.4 if top is None else top
    for j in range(5):                                         # lava running down from the crater
        d.line([(540 + (j - 2) * 25, 960), (540 + (j - 2) * 120, 1330)], fill=(255, 110 + j * 20, 30, int(230 * a)), width=18)
    glow(d, 540, 960, 70, (255, 140, 40), a)
    for j in range(9):                                         # puffs: a dark body with a lighter top-left side
        k = j / 8; x = 540 + math.sin(t * 1.5 + j) * size * 0.3 * k; y = 950 - (950 - top) * k; r = r0 * (0.4 + 0.8 * k)
        circ(d, x, y, r, fill=tuple(c - 30 for c in col) + (int(240 * a),))
        circ(d, x - r * 0.25, y - r * 0.25, r * 0.7, fill=tuple(c + 25 for c in col) + (int(200 * a),))
    for j in range(8):                                         # rocks flying out
        p = ((t * 0.7 + j * 0.13) % 1.0); ang = -math.pi / 2 + (j - 3.5) * 0.3
        circ(d, 540 + math.cos(ang) * 700 * p, 960 + math.sin(ang) * 700 * p + 900 * p * p, 10, fill=(40, 30, 25, int(255 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🌋", 540, 860, 600 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: volcano(d, a, side=True); plume(d, a, t, 140 * ease((t - STOPS[0][0] + 0.3) / 1.5))
    pill(d, "ASH FELL ACROSS 11 STATES", 1380, fade(t, T("eleven") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        volcano(d, a); plume(d, a, t, 220)
        emo("🌍", 850, 420, 170, a); emo("🌡", 950, 560, 130, a)
    pill(d, "THE WHOLE PLANET COOLED", 1380, fade(t, T("whole", "planet") - 0.2, STOPS[2][0] - 0.2), (130, 200, 255))
    a = seg(2, t)
    if a:
        volcano(d, a); plume(d, a, t, 300)
        if t > T("summer"):
            for j in range(16): emo("❄", (j * 137) % 1000 + 40, (j * 211 + (t - T("summer")) * 160) % 1200 + 300, 70, a)
    pill(d, "THE YEAR WITHOUT A SUMMER", 1380, fade(t, T("summer") - 0.2, STOPS[3][0] - 0.2), (130, 200, 255))
    a = seg(3, t)
    if a:
        volcano(d, a, h=0.7); plume(d, a, t, 420, (95, 90, 88), top=330)
        for x in (180, 900): emo("🧍", x, 1290, 60, a)
    pill(d, "SUPERVOLCANO", 1380, fade(t, T("supervolcano") - 0.2, T("yellowstone") - 0.2), (239, 68, 68))
    pill(d, "YELLOWSTONE, USA", 1380, fade(t, T("yellowstone") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        k = ease((t - STOPS[4][0]) / 4)
        d.rectangle([0, 1330 - 500 * k, W, H], fill=(200, 60, 20, int(255 * a)))
        for j in range(12): circ(d, (j * 97 + t * 40) % W, 1330 - 500 * k + math.sin(t * 2 + j) * 15, 60, fill=(255, 140, 40, int(200 * a)))
        if t < T("great", "dying"):
            for j in range(5): emo("🐟", 200 + j * 170, 620 + (j % 2) * 120, 130, a)
        else:
            for j in range(5): emo("🐟" if j == 2 else "💀", 200 + j * 170, 620 + (j % 2) * 120, 130, a)
    pill(d, "THE GREAT DYING", 1250, fade(t, T("great", "dying") - 0.2, DUR + 1), (239, 68, 68))
    pill(d, "9 OUT OF 10 SEA CREATURES GONE", 1380, fade(t, T("nine", "out") - 0.2, DUR + 1), (239, 68, 68))
