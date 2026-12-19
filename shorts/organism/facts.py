# The Bigger The Living Thing, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "WEIGHT (TONNES)"
START = 0.07
FMT = lambda v: "%.1f" % v if v < 10 else big(v)
STOPS = [(T("six", "tonnes"), 6), (T("one", "hundred", "fifty"), 150), (T("two", "thousand", "tonnes"), 2000), (T("six", "thousand"), 6000), (T("thirty", "five"), 35000)]
BG0, BG1 = ((110, 160, 120), (50, 90, 60)), ((14, 24, 12), (3, 6, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 255, 220), 0, False, False, False, 0.85
YELLOW = {"elephant", "whale", "tongue", "sherman", "sequoia", "pando", "utah", "fungus", "oregon", "roots", "invisible"}
RED = {"crazier", "biggest"}
SFX = [[T("pando") - 0.1, "sparkle", 0.6], [T("invisible") - 0.1, "ui_glitch", 0.7]]

def ground(d, a): d.rectangle([0, 1150, W, 1340], fill=(90, 70, 50, int(255 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🌳", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: ground(d, a); emo("🐘", 540, 920, 520, a)
    a = seg(1, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(30, 90, 160, int(200 * a)))
        emo("🐋", 540, 840, 900, a)
        if t > T("tongue") - 0.3: emo("🐘", 840, 1200, 160, a)
    pill(d, "ITS TONGUE WEIGHS AS MUCH AS AN ELEPHANT", 1380, fade(t, T("tongue") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        ground(d, a)
        d.polygon([(470, 1150), (500, 600), (580, 600), (610, 1150)], fill=(150, 80, 50, int(255 * a)))
        for cy, r in ((560, 200), (420, 160), (320, 110)): circ(d, 540, cy, r, fill=(40, 110, 50, int(255 * a)))
        emo("🧍", 700, 1110, 80, a)
    pill(d, "2,000+ YEARS OLD", 1380, fade(t, T("two", "thousand", "years") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        ground(d, a)
        for j in range(16):
            x = 40 + j * 66; d.line([(x, 1150), (x, 700 + (j * 37) % 120)], fill=(235, 230, 220, int(255 * a)), width=12)
            circ(d, x, 680 + (j * 37) % 120, 60, fill=(240, 190, 40, int(230 * a)))
        if t > T("connected") - 0.4:
            g = a * ease((t - T("connected") + 0.4) / 0.6)
            for j in range(15): d.line([(40 + j * 66, 1200), (106 + j * 66, 1200 + 30 * math.sin(j))], fill=(255, 230, 120, int(255 * g)), width=8)
    pill(d, "ONE LIVING THING", 1380, fade(t, T("one", "single") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([0, 900, W, 1340], fill=(70, 50, 35, int(255 * a)))
        for j in range(8): emo("🌲", 70 + j * 135, 840, 140, a)
        g = a * ease((t - STOPS[4][0]) / 3)
        rs2 = np.random.RandomState(6)
        for _ in range(90):
            x0, y0 = rs2.uniform(0, W), rs2.uniform(920, 1320)
            d.line([(x0, y0), (x0 + rs2.uniform(-80, 80), y0 + rs2.uniform(-40, 40))], fill=(255, 240, 200, int(200 * g)), width=4)
        if t > T("invisible") - 0.3: emo("🍄", 540, 1120, 160, a)
    pill(d, "~10 SQUARE KM UNDERGROUND", 1380, fade(t, T("ten", "square") - 0.2, T("invisible") - 0.4))
    pill(d, "ALMOST ALL OF IT IS INVISIBLE", 1380, fade(t, T("invisible") - 0.4, DUR + 1), (239, 68, 68))
