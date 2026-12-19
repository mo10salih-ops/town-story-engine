# The Longer It Lasts, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "STILL GOING AFTER"
START = 1.0
FMT = lambda v: "{:,} YEARS".format(int(round(v)))
STOPS = [(T("fifty", "five"), 55), (T("sixty", "four"), 64), (T("ninety", "nine"), 99), (T("one", "hundred", "twenty"), 125), (T("one", "hundred", "eighty"), 186), (T("six", "thousand"), 6000)]
BG0, BG1 = ((110, 80, 70), (55, 35, 30)), ((24, 6, 2), (6, 1, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 200, 150), 1, False, False, False, 0.9
YELLOW = {"door", "hell", "turkmenistan", "centralia", "pitch", "drop", "bulb", "california", "oxford", "bell", "burning", "mountain", "australia", "pyramids"}
RED = {"weirder", "burning", "nobody"}
SFX = [[T("bell") - 0.1, "ding", 0.6], [T("pyramids") - 0.1, "thud", 0.8]]

def smoke(d, t, a, x, y):
    for j in range(6):
        p = ((t * 0.3) + j / 6) % 1.0; circ(d, x + math.sin(t + j) * 30, y - 400 * p, 30 + 60 * p, fill=(130, 125, 120, int(120 * a * (1 - p))))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🔥", 540, 840, 460 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        d.rectangle([0, 900, W, 1340], fill=(190, 160, 110, int(255 * a)))
        d.ellipse([180, 900, 900, 1120], fill=(255, 120, 30, int(255 * a))); glow(d, 540, 1000, 200, (255, 160, 60), a)
        for j in range(6): emo("🔥", 260 + j * 110, 990 + (j % 2) * 30, 120 + 30 * math.sin(t * 7 + j), a)
    pill(d, "STILL BURNING", 1380, fade(t, T("still", "burning") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a:
        d.rectangle([0, 1000, W, 1340], fill=(70, 70, 75, int(255 * a)))
        d.line([(100, 1100), (300, 1140), (420, 1090), (600, 1160), (800, 1110)], fill=(255, 120, 40, int(255 * a)), width=8)
        smoke(d, t, a, 300, 1100); smoke(d, t + 1.5, a, 650, 1130); emo("🏚", 860, 880, 260, a)
    pill(d, "ALMOST EVERYONE MOVED AWAY", 1380, fade(t, T("moved") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.polygon([(380, 520), (700, 520), (560, 840), (520, 840)], fill=(200, 220, 235, int(160 * a)))
        d.rectangle([380, 470, 700, 520], fill=(30, 25, 20, int(255 * a)))
        k = (t - STOPS[2][0]) / 9.0; d.ellipse([515, 830, 565, 870 + 90 * k], fill=(20, 15, 10, int(255 * a)))
        emo("⏱", 860, 1100, 150, a)
    pill(d, "ONLY 9 DROPS. NEVER SEEN.", 1380, fade(t, T("nine", "drops") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a: glow(d, 540, 780, 180, (255, 230, 140), a * (0.7 + 0.3 * math.sin(t * 3))); emo("💡", 540, 840, 420, a)
    pill(d, "STILL GLOWING", 1380, fade(t, T("still", "glowing") - 0.2, STOPS[4][0] - 0.2), (250, 204, 21))
    a = seg(4, t)
    if a: emo("🔔", 540, 840, 440, a, rot=18 * math.sin(t * 9)); emo("🔋", 860, 1150, 150, a)
    pill(d, "NOBODY KNOWS WHAT'S INSIDE", 1380, fade(t, T("nobody", "knows") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        poly(d, [(-540, 300), (-200, -150), (0, -260), (220, -120), (540, 300)], 540, 1040, 1, (100, 85, 70, int(255 * a)))
        d.line([(200, 1250), (400, 1220), (600, 1270), (880, 1230)], fill=(255, 110, 30, int(255 * a)), width=14)
        smoke(d, t, a, 540, 800)
        if t > T("pyramids") - 0.4: d.polygon([(780, 1340), (900, 1180), (1020, 1340)], fill=(220, 190, 120, int(255 * a)))
    pill(d, "BURNING FOR 6,000 YEARS", 1380, fade(t, T("about", "six") - 0.2, DUR + 1), (239, 68, 68))
