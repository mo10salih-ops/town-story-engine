# The Bigger The Country, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "AREA (SQUARE KM)"
START = 0.05
FMT = lambda v: "%.2f" % v if v < 1 else "%.1f" % v if v < 10 else big(v)
STOPS = [(T("zero", "point", "four"), 0.44), (T("two", "square"), 2.0), (T("three", "hundred", "seventy"), 3.78e5), (T("nine", "point", "six"), 9.6e6),
         (T("ten", "million"), 1e7), (T("seventeen", "million"), 1.71e7), (T("thirty", "million"), 3.04e7)]
BG0, BG1 = ((70, 130, 190), (30, 70, 120)), ((10, 22, 40), (2, 5, 12))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 245, 255), 0, False, False, False, 1.05
YELLOW = {"vatican", "monaco", "japan", "islands", "china", "canada", "lakes", "russia", "pluto", "africa", "clock"}
RED = {"crazier", "crowded", "smaller"}
SFX = [[T("pluto") - 0.1, "sparkle", 0.7], [T("africa") - 0.1, "thud", 0.8]]

def blob(d, x, y, s, a, col, seed):
    r = np.random.RandomState(seed); n = 14
    pts = [(math.cos(2 * math.pi * i / n) * (1 + r.uniform(-0.25, 0.25)), math.sin(2 * math.pi * i / n) * (1 + r.uniform(-0.25, 0.25))) for i in range(n)]
    poly(d, pts, x, y, s, col + (int(255 * a),))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🗺", 540, 840, 500 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: blob(d, 540, 860, 160, a, (230, 220, 180), 1); emo("🚶", 360 + ((t - STOPS[0][0]) * 60) % 360, 860, 120, a)
    pill(d, "WALK ACROSS IN 20 MINUTES", 1380, fade(t, T("walk") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        blob(d, 540, 860, 260, a, (220, 200, 160), 2)
        for j in range(60): d.rectangle([380 + (j % 10) * 32, 720 + (j // 10) * 45, 400 + (j % 10) * 32, 760 + (j // 10) * 45], fill=(120 + (j * 37) % 120, 120, 150, int(255 * a)))
    pill(d, "THE MOST CROWDED COUNTRY", 1380, fade(t, T("crowded") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(30, 90, 170, int(200 * a)))
        for j in range(4): blob(d, 300 + j * 150, 1050 - j * 150, 70 + j * 10, a, (90, 170, 90), 10 + j)
        for j in range(40): circ(d, 120 + (j * 97) % 860, 450 + (j * 151) % 820, 6, fill=(110, 180, 100, int(255 * a)))
    pill(d, "14,000+ ISLANDS", 1380, fade(t, T("fourteen") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        blob(d, 540, 880, 360, a, (220, 90, 70), 4)
        emo("🕐", 540, 860, 260, a)
    pill(d, "5 TIME ZONES WIDE, ONE CLOCK", 1380, fade(t, T("one", "clock") - 1.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        blob(d, 540, 880, 380, a, (200, 60, 60), 5)
        for j in range(30): d.ellipse([260 + (j * 83) % 560, 620 + (j * 61) % 500, 300 + (j * 83) % 560, 645 + (j * 61) % 500], fill=(60, 140, 230, int(255 * a)))
    pill(d, "MORE LAKES THAN THE REST OF THE WORLD", 1380, fade(t, T("lakes") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        blob(d, 470, 900, 400, a, (90, 120, 200), 6)
        if t > T("pluto") - 0.4: circ(d, 860, 560, 130, fill=(215, 190, 160, int(255 * a * ease((t - T("pluto") + 0.4) / 0.5))))
    pill(d, "11 TIME ZONES", 1380, fade(t, T("eleven") - 0.2, T("pluto") - 0.4))
    pill(d, "BIGGER THAN PLUTO'S SURFACE", 1380, fade(t, T("pluto") - 0.4, STOPS[6][0] - 0.2), (239, 68, 68))
    a = seg(6, t)
    if a:
        poly(d, [(-200, -380), (60, -400), (300, -250), (380, -60), (240, 80), (180, 300), (60, 430), (-40, 300), (-120, 60), (-330, -40), (-360, -230)], 540, 860, 1, (230, 160, 60, int(255 * a)))
        if t > T("fit") - 0.3:
            for j, c in enumerate(((60, 110, 220), (220, 70, 60), (90, 170, 90), (150, 90, 200))):
                blob(d, 420 + (j % 2) * 220, 700 + (j // 2) * 230, 95, a * ease((t - T("fit") + 0.3 - j * 0.25) / 0.4), c, 20 + j)
    pill(d, "USA + CHINA + INDIA + EUROPE FIT", 1380, fade(t, T("fit") - 0.2, T("most", "maps") - 0.2))
    pill(d, "MAPS MAKE AFRICA LOOK SMALLER", 1380, fade(t, T("most", "maps") - 0.2, DUR + 1), (239, 68, 68))
