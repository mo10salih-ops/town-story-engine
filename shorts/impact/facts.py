# The Bigger The Asteroid, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "ASTEROID SIZE"
START = 0.1
FMT = lambda v: "%.1f M" % v if v < 10 else "%d M" % round(v) if v < 1000 else "{:,} KM".format(int(round(v / 1000)))
STOPS = [(T("one", "meter"), 1), (T("twenty", "meters"), 20), (T("fifty", "meters"), 50), (T("one", "kilometer"), 1000), (T("ten", "kilometers"), 1e4), (T("six", "thousand"), 6e6)]
BG0, BG1 = ((35, 42, 85), (12, 14, 36)), ((5, 3, 12), (0, 0, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (240, 240, 255), 0, False, False, False, 0.9
YELLOW = {"fireballs", "chelyabinsk", "russia", "tunguska", "siberia", "london", "dinosaurs", "theia", "moon", "trees"}
RED = {"scarier", "exploded", "injured", "disaster", "smashed", "flattened", "bombs"}
SFX = [[T("exploded") - 0.1, "thud", 0.9], [T("flattened") - 0.1, "thud", 0.8], [T("ended") - 0.1, "thud", 1.0], [T("smashed", n=1) - 0.1, "thud", 1.0], [T("moon") - 0.1, "sparkle", 0.7]]

def rock(d, x, y, r, a, trail=True):
    if trail: d.polygon([(x - r * 0.6, y - r * 0.6), (x - r * 5, y - r * 6), (x + r * 0.6, y - r * 0.1)], fill=(255, 150, 40, int(190 * a)))
    circ(d, x, y, r, fill=(120, 100, 90, int(255 * a))); circ(d, x - r * 0.3, y - r * 0.2, r * 0.25, fill=(90, 75, 70, int(255 * a)))

def skyline(d, a, lit=True):
    for j in range(11):
        h = 160 + (j * 97) % 260; x = j * 100
        d.rectangle([x, 1330 - h, x + 90, 1330], fill=(35, 38, 60, int(255 * a)))
        if lit:
            for r in range(int(h // 50)): d.rectangle([x + 15, 1330 - h + 15 + r * 50, x + 35, 1330 - h + 35 + r * 50], fill=(250, 215, 110, int(220 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: k = ease(t / 1.5); emo("☄", 900 - 700 * k, 300 + 900 * k, 380, a, rot=0)
    a = seg(0, t)
    if a:
        skyline(d, a)
        for j in range(3):
            p = ((t - STOPS[0][0]) * 0.5 + j / 3) % 1.0
            emo("🌠", 1000 - 900 * p, 350 + 500 * p + j * 90, 140, a * (1 - p))
    a = seg(1, t)
    if a:
        skyline(d, a)
        te = T("exploded")
        if t < te: rock(d, 900 - 500 * ease((t - STOPS[1][0]) / (te - STOPS[1][0])), 300 + 300 * ease((t - STOPS[1][0]) / (te - STOPS[1][0])), 30, a)
        else:
            f = max(0, 1 - (t - te) / 1.2); glow(d, 400, 600, 120 + 200 * (1 - f), (255, 250, 220), a * f)
            d.rectangle([0, 0, W, H], fill=(255, 255, 240, int(150 * a * f * f)))
            if t > T("shockwave"):
                for j in range(30): circ(d, (j * 61) % 1050 + 15, 1000 + (j * 43) % 300 + (t - T("shockwave")) * 120 * (j % 3), 6, fill=(200, 230, 255, int(200 * a)))
    pill(d, "~1,500 PEOPLE INJURED", 1380, fade(t, T("injured") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        tf = T("flattened")
        for j in range(24):
            x, y = 60 + (j % 8) * 135, 820 + (j // 8) * 170
            k = ease((t - tf - abs(x - 540) / 1600) / 0.4)
            emo("🌲", x, y, 150, a, rot=(-90 if x > 540 else 90) * k)
        if t > tf - 0.3: glow(d, 540, 700, 80, (255, 220, 160), a * fade(t, tf - 0.3, tf + 1.0))
    pill(d, "80 MILLION TREES FLATTENED", 1380, fade(t, T("eighty", "million") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        earth(d, 540, 1000, 300, a)
        k = ease((t - STOPS[3][0]) / 6)
        rock(d, 950 - 250 * k, 350 + 200 * k, 40, a)
    pill(d, "1 EVERY 500,000 YEARS", 1380, fade(t, T("luckily") - 0.2, STOPS[4][0] - 0.2), (130, 230, 120))
    a = seg(4, t)
    if a:
        d.rectangle([0, 1180, W, H], fill=(90, 130, 60, int(255 * a)))
        emo("🦖", 300, 1080, 240, a); emo("🦕", 760, 1070, 260, a, flip=True)
        te = T("ended")
        if t < te: k = ease((t - STOPS[4][0]) / (te - STOPS[4][0])); rock(d, 1000 - 450 * k, 300 + 800 * k, 70, a)
        else: f = max(0, 1 - (t - te) / 1.5); d.rectangle([0, 0, W, H], fill=(255, 220, 150, int(230 * a * f)))
    pill(d, "BILLIONS OF ATOMIC BOMBS", 1380, fade(t, T("billions") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        ts = T("smashed", n=1)
        if t < ts:
            k = ease((t - STOPS[5][0]) / (ts - STOPS[5][0]))
            planet(d, 380, 860, 260, (200, 80, 40), a, spots=[(-60, 40, 50, (255, 140, 50)), (80, -70, 40, (255, 160, 60))])
            planet(d, 1100 - 420 * k, 640 + 120 * k, 140, (150, 140, 130), a)
        else:
            k = ease((t - ts) / 2.5)
            for j in range(40):
                ang = j * 0.157 + t * 0.6; r = 300 + 120 * k + (j % 5) * 12
                circ(d, 540 + math.cos(ang) * r, 860 + math.sin(ang) * r * 0.35, 10, fill=(190, 170, 150, int(255 * a * (1 - ease((t - T("became")) / 1.5)))))
            planet(d, 540, 860, 270, (210, 90, 45), a, spots=[(-60, 40, 50, (255, 140, 50))])
            if t > T("became") - 0.3:
                ang = t * 0.8; circ(d, 540 + math.cos(ang) * 420, 860 + math.sin(ang) * 150, 60, fill=(220, 220, 225, int(255 * a * ease((t - T("became") + 0.3) / 0.8))))
    pill(d, "THAT'S HOW WE GOT THE MOON", 1380, fade(t, T("became") - 0.2, DUR + 1))
