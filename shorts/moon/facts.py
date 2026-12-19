# The Closer You Get To The Moon, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE TO THE MOON"
START = 384400.0
FMT = lambda v: "{:,} KM".format(int(round(v)))
STOPS = [(T("three", "hundred", "eighty"), 384400), (T("one", "hundred", "thousand"), 1e5), (T("three", "thousand"), 3500), (T("one", "hundred", "ten"), 110), (T("and", "then", "zero"), 0)]
BG0, BG1 = ((30, 40, 80), (10, 14, 35)), ((2, 2, 6), (0, 0, 1))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (245, 245, 255), 0, False, False, False, 0.95
YELLOW = {"moon", "far", "side", "australia", "apollo", "michael", "collins", "gunpowder", "footprints", "mirrors", "lasers"}
RED = {"weirder", "alone", "drifting"}
SFX = [[T("alone") - 0.1, "ui_glitch", 0.6], [T("lasers") - 0.1, "sparkle", 0.7]]

def moon(d, x, y, r, a, lit=1.0):
    circ(d, x, y, r, fill=(200, 200, 205, int(255 * a)))
    for dx, dy, rr in ((-0.3, -0.25, 0.18), (0.35, 0.1, 0.22), (-0.1, 0.4, 0.12), (0.2, -0.45, 0.1), (-0.5, 0.15, 0.1)):
        circ(d, x + dx * r, y + dy * r, rr * r, fill=(160, 160, 168, int(255 * a)))
    if lit < 1: d.pieslice([x - r, y - r, x + r, y + r], 90, 270, fill=(30, 30, 40, int(200 * a * (1 - lit))))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🌕", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        earth(d, 220, 1150, 120, a); k = ease((t - STOPS[0][0]) / 6); moon(d, 760 + 80 * k, 600 - 60 * k, 70, a)
        d.line([(640, 700), (760, 620)], fill=(250, 204, 21, int(220 * a)), width=6)
    pill(d, "DRIFTING AWAY 4 CM A YEAR", 1380, fade(t, T("drifting") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a: moon(d, 540, 840, 300, a)
    pill(d, "THE FAR SIDE", 1380, fade(t, T("far", "side") - 0.2, T("dark", "side") - 0.2))
    pill(d, "IT'S NOT ACTUALLY DARK", 1380, fade(t, T("dark", "side") - 0.2, STOPS[2][0] - 0.2), (250, 204, 21))
    a = seg(2, t)
    if a:
        moon(d, 540, 840, 300, a)
        if t > T("australia") - 0.4:
            poly(d, [(-345, -60), (-250, -200), (-60, -230), (40, -300), (150, -170), (300, -120), (345, 60), (230, 200), (40, 170), (-120, 230), (-300, 120)], 540, 840, 1, (230, 130, 50, int(200 * a * ease((t - T("australia") + 0.4) / 0.5))))
    pill(d, "NARROWER THAN AUSTRALIA", 1380, fade(t, T("narrower") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.ellipse([-900, 1000, W + 900, 3800], fill=(170, 170, 176, int(255 * a)))
        ang = (t - STOPS[3][0]) * 0.35
        x = 540 + 700 * math.sin(ang); y = 900 - 120 * math.cos(ang)
        if math.cos(ang) > 0: poly(d, [(-40, 20), (40, 20), (20, -30), (-20, -30)], x, y, 1.4, (230, 230, 235, int(255 * a)))
        if t > T("lost") - 0.3:
            emo("📡", 900, 520, 150, a); d.line([(830, 450), (970, 590)], fill=(239, 68, 68, int(255 * a)), width=12)
    pill(d, "COMPLETELY ALONE", 1380, fade(t, T("alone") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([0, 1000, W, 1340], fill=(150, 150, 156, int(255 * a)))
        for cx, r in ((200, 70), (700, 110), (950, 50)): d.ellipse([cx - r, 1080, cx + r, 1080 + r * 0.35], fill=(120, 120, 126, int(255 * a)))
        earth(d, 820, 560, 70, a)
        if t > T("footprints") - 0.3:
            for j in range(4): emo("👣", 200 + j * 170, 1200 - j * 30, 110, a * ease((t - T("footprints") + 0.3 - j * 0.2) / 0.3), rot=-20)
        if t > T("mirrors") - 0.3:
            d.rectangle([440, 1050, 620, 1110], fill=(150, 210, 255, int(255 * a)))
            if math.sin(t * 6) > 0: d.line([(780, 330), (530, 1060)], fill=(255, 40, 40, int(230 * a)), width=8)
    pill(d, "THE DUST SMELLS LIKE GUNPOWDER", 1380, fade(t, T("gunpowder") - 0.4, T("footprints") - 0.2))
    pill(d, "FOOTPRINTS LAST MILLIONS OF YEARS", 1380, fade(t, T("footprints") - 0.2, T("mirrors") - 0.2))
    pill(d, "WE STILL FIRE LASERS AT THEM", 1380, fade(t, T("lasers") - 0.2, DUR + 1), (250, 204, 21))
