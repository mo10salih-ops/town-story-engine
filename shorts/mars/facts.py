# The Closer You Get To Mars, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE TO MARS"
START = 2.25e8
FMT = lambda v: big(v, " KM")
STOPS = [(T("two", "hundred", "twenty"), 2.25e8), (T("six", "thousand"), 6000), (T("twenty", "two"), 22), (T("and", "then", "zero"), 0)]
BG0, BG1 = ((60, 40, 50), (25, 14, 20)), ((60, 30, 20), (25, 10, 6))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 220, 200), 0, False, False, False, 0.9
YELLOW = {"mars", "rovers", "phobos", "rings", "olympus", "mons", "everest", "blue", "opportunity", "dust"}
RED = {"weirder", "torn", "falling", "dark", "low"}
SFX = [[T("torn") - 0.1, "thud", 0.7], [T("battery") - 0.1, "sad", 0.6]]

def mars(d, x, y, r, a):
    planet(d, x, y, r, (200, 90, 50), a, spots=[(-0.3 * r, -0.2 * r, 0.2 * r, (160, 70, 40)), (0.25 * r, 0.3 * r, 0.15 * r, (170, 75, 45)), (0, -0.85 * r, 0.12 * r, (245, 240, 235))])

def rover(d, x, y, s, a):
    d.rectangle([x - 90 * s, y - 50 * s, x + 90 * s, y], fill=(220, 220, 225, int(255 * a)))
    for dx in (-70, 0, 70): circ(d, x + dx * s, y + 15 * s, 22 * s, fill=(60, 60, 70, int(255 * a)))
    d.line([(x + 50 * s, y - 50 * s), (x + 50 * s, y - 120 * s)], fill=(200, 200, 205, int(255 * a)), width=int(8 * s))
    d.rectangle([x + 30 * s, y - 145 * s, x + 75 * s, y - 115 * s], fill=(200, 200, 205, int(255 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: mars(d, 540, 840, 280 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        earth(d, 180, 560, 80, a); mars(d, 880, 1100, 100, a)
        for j in range(8):
            u = ((t * 0.12) + j / 8) % 1.0; circ(d, 240 + 560 * u, 620 + 420 * u, 8, fill=(140, 220, 255, int(220 * a)))
        if t > T("drive") - 0.4: rover(d, 540, 1250, 1.2, a * ease((t - T("drive") + 0.4) / 0.5))
    pill(d, "12 MINUTES FOR ONE MESSAGE", 1380, fade(t, T("twelve") - 0.2, T("drive") - 0.2))
    pill(d, "ROVERS DRIVE THEMSELVES", 1380, fade(t, T("drive") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        mars(d, 540, 900, 260, a)
        tt = T("torn")
        if t < tt:
            ang = t * 1.2; r = 420 - 120 * ease((t - STOPS[1][0]) / max(1, tt - STOPS[1][0]))
            poly(d, [(-40, -10), (-20, -30), (25, -25), (45, 5), (20, 28), (-30, 22)], 540 + r * math.cos(ang), 900 + r * 0.35 * math.sin(ang), 1.2, (130, 115, 100, int(255 * a)))
        else:
            k = ease((t - tt) / 1.5)
            for j in range(60):
                ang = j * 0.105 + t * 0.5; circ(d, 540 + 330 * math.cos(ang), 900 + 330 * 0.3 * math.sin(ang), 5 + 3 * (1 - k), fill=(180, 160, 140, int(230 * a)))
    pill(d, "MARS MIGHT GET RINGS", 1380, fade(t, T("rings") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rectangle([0, 1200, W, 1340], fill=(170, 80, 45, int(255 * a)))
        d.polygon([(0, 1200), (180, 1120), (330, 760), (420, 700), (660, 700), (750, 760), (900, 1120), (W, 1200)], fill=(180, 95, 55, int(255 * a)))
        d.polygon([(940, 1200), (990, 1060), (1040, 1200)], fill=(240, 240, 245, int(255 * a)))
    pill(d, "2.5x TALLER THAN EVEREST", 1380, fade(t, T("two", "and", "a", "half") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.rectangle([0, 330, W, 1000], fill=(60, 110, 190, int(120 * a * fade(t, STOPS[3][0], T("dust", "storms"), 0.6))))
        glow(d, 540, 990, 60, (200, 230, 255), a); circ(d, 540, 990, 26, fill=(235, 245, 255, int(255 * a)))
        d.rectangle([0, 1000, W, 1340], fill=(170, 80, 45, int(255 * a)))
        haze = ease((t - T("dust", "storms") + 0.3) / 2.0) if t > T("dust", "storms") - 0.3 else 0
        rover(d, 540, 1180, 1.6, a * ease((t - T("opportunity") + 0.5) / 0.6) if t > T("opportunity") - 0.5 else 0)
        dark = ease((t - T("getting", "dark")) / 1.5) if t > T("getting", "dark") else 0
        d.rectangle([0, 330, W, 1340], fill=(150, 80, 40, int(150 * a * haze * (1 - dark * 0.5))))
        d.rectangle([0, 330, W, 1340], fill=(0, 0, 0, int(220 * a * dark)))
        if t > T("battery") - 0.3: emo("🪫", 860, 560, 150, a * (1 - dark * 0.7))
    pill(d, "BLUE SUNSETS", 1380, fade(t, T("blue") - 0.2, T("dust", "storms") - 0.2), (130, 200, 255))
    pill(d, "STORMS COVER THE WHOLE PLANET", 1380, fade(t, T("dust", "storms") - 0.2, T("battery") - 0.4), (239, 68, 68))
    pill(d, "MY BATTERY IS LOW...", 1380, fade(t, T("battery") - 0.4, T("getting", "dark") - 0.2), (239, 68, 68))
    pill(d, "...AND IT'S GETTING DARK", 1380, fade(t, T("getting", "dark") - 0.2, DUR + 1), (239, 68, 68))
