# Fold A Paper 103 Times. Runs inside shorts/make_short.py.
LABEL = "THICKNESS"
START, EPS = 1e-4, 1e-6
LY = 9.461e15
FMT = lambda v: "%.1f MM" % (v * 1000) if v < 0.01 else "%.1f CM" % (v * 100) if v < 1 else "%d M" % round(v) if v < 1000 else big(v / 1000, " KM") if v < LY else big(v / LY, " LIGHT YEARS")
STOPS = [(T("one", "fold"), 2e-4), (T("seven", "folds"), 0.0128), (T("twenty", "three"), 839), (T("thirty", "folds"), 1.07e5), (T("forty", "two"), 4.4e8),
         (T("fifty", "one"), 2.25e11), (T("eighty", "one"), 2.418e20), (T("one", "hundred", "three"), 1.014e27)]
FOLDS = [1, 7, 23, 30, 42, 51, 81, 103]
BG0, BG1 = ((120, 150, 200), (60, 85, 130)), ((4, 4, 14), (0, 0, 3))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (240, 240, 255), 0, False, False, False, 1.05
YELLOW = {"notebook", "record", "building", "space", "moon", "sun", "galaxy", "universe", "doubling", "twelve"}
RED = {"crazier", "stuck", "entire"}
SFX = [[T("space") - 0.1, "rise", 0.6], [T("universe") - 0.1, "sparkle", 0.9]]

def column(d, x, y0, y1, a, w=60):
    d.rectangle([x - w / 2, y1, x + w / 2, y0], fill=(250, 250, 245, int(255 * a)))
    for y in range(int(y1), int(y0), 14): d.line([(x - w / 2, y), (x + w / 2, y)], fill=(200, 200, 210, int(160 * a)), width=2)

def facts(d, t):
    k = max([i for i, (ts, _) in enumerate(STOPS) if t >= ts - 0.3], default=-1)
    if k >= 0: d.text((W / 2, 285), "%d FOLD%s" % (FOLDS[k], "" if FOLDS[k] == 1 else "S"), font=font(52), fill=(250, 204, 21, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, 255))
    a = seg(-1, t)
    if a: emo("📄", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: d.rectangle([240, 900, 840, 940], fill=(250, 250, 245, int(255 * a))); d.line([(240, 920), (840, 920)], fill=(190, 190, 200, int(255 * a)), width=3)
    a = seg(1, t)
    if a:
        column(d, 540, 1000, 880, a, 500); emo("📓", 540, 650, 260, a)
    pill(d, "WORLD RECORD: 12 FOLDS", 1380, fade(t, T("record") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        d.polygon([(760, 1300), (790, 560), (805, 420), (820, 560), (850, 1300)], fill=(60, 70, 100, int(255 * a)))
        column(d, 400, 1300, 1300 - 900 * ease((t - STOPS[2][0] + 0.3) / 1.5), a)
    pill(d, "TALLER THAN THE TALLEST BUILDING", 1380, fade(t, T("tallest") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.ellipse([-500, 1150, W + 500, 2600], fill=(60, 130, 210, int(255 * a)))
        d.line([(0, 700), (W, 700)], fill=(140, 200, 255, int(120 * a)), width=4)
        column(d, 540, 1160, 1160 - 700 * ease((t - STOPS[3][0] + 0.3) / 1.5), a, 30)
    pill(d, "YOU'VE REACHED SPACE", 1380, fade(t, T("reached") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        earth(d, 300, 1150, 120, a); circ(d, 760, 560, 50, fill=(215, 215, 220, int(255 * a)))
        k2 = ease((t - STOPS[4][0] + 0.3) / 2.0); d.line([(300, 1030), (300 + 600 * k2, 1030 - 600 * k2)], fill=(255, 255, 245, int(255 * a)), width=12)
    pill(d, "PAST THE MOON", 1380, fade(t, T("past", "the", "moon") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        glow(d, 820, 560, 140, (255, 210, 80), a); circ(d, 820, 560, 140, fill=(255, 215, 80, int(255 * a))); earth(d, 160, 1250, 40, a)
        k2 = ease((t - STOPS[5][0] + 0.3) / 2.0); d.line([(160, 1210), (160 + 900 * k2, 1210 - 900 * k2)], fill=(255, 255, 245, int(255 * a)), width=8)
    pill(d, "PAST THE SUN", 1380, fade(t, T("past", "the", "sun") - 0.2, STOPS[6][0] - 0.2))
    a = seg(6, t)
    if a:
        for i in range(500):
            kk = i / 500; ang = kk * 12 + (i % 2) * math.pi; r = 420 * kk
            circ(d, 540 + math.cos(ang) * r, 840 + math.sin(ang) * r * 0.5, 3, fill=(255, 250, 230, int(200 * a)))
        glow(d, 540, 840, 50, (255, 240, 200), a)
        k2 = ease((t - STOPS[6][0] + 0.3) / 2.0); d.line([(950, 1000), (950 - 400 * k2, 1000 - 155 * k2)], fill=(255, 255, 245, int(255 * a)), width=6)
    pill(d, "ALMOST TO THE GALAXY'S CENTER", 1380, fade(t, T("center") - 0.2, STOPS[7][0] - 0.2))
    a = seg(7, t)
    if a:
        rs2 = np.random.RandomState(2)
        for _ in range(140): glow(d, rs2.uniform(0, W), rs2.uniform(340, 1330), rs2.uniform(4, 12), (255, 230, 200), a)
        column(d, 540, 1340, 340, a, 24)
    pill(d, "THICKER THAN THE UNIVERSE", 1380, fade(t, T("observable") - 0.2, T("all", "from") - 0.2), (239, 68, 68))
    pill(d, "THE POWER OF DOUBLING", 1380, fade(t, T("all", "from") - 0.2, DUR + 1), (250, 204, 21))
