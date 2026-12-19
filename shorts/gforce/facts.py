# The More G Force, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "G FORCE"
START = 0.0
FMT = lambda v: "{:,} G".format(int(round(v)))
STOPS = [(T("one", "g"), 1), (T("five", "gs"), 5), (T("nine", "gs"), 9), (T("forty", "six"), 46), (T("two", "hundred", "fourteen"), 214), (T("one", "thousand"), 1000), (T("ten", "thousand"), 10400)]
BG0, BG1 = ((90, 100, 150), (40, 45, 80)), ((14, 4, 10), (3, 0, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (235, 235, 255), 0, False, False, False, 1.0
YELLOW = {"roller", "coasters", "fighter", "pilots", "stapp", "rocket", "sled", "kenny", "brack", "woodpecker", "mantis", "shrimp's", "punch", "glass"}
RED = {"scarier", "black", "burst", "boils", "crack"}
SFX = [[T("stopped") - 0.1, "thud", 0.9], [T("crash") - 0.1, "punch", 0.9], [T("boils") - 0.1, "ui_glitch", 0.7], [T("glass") - 0.1, "thud", 0.8]]

def facts(d, t):
    shake = min(1, math.log10(counter(t) + 1) / 4) * 6           # the picture shakes harder as the G force climbs
    sx = math.sin(t * 50) * shake
    a = seg(-1, t)
    if a: emo("🎢", 540, 840, 500 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: emo("🧍", 540, 860, 520, a); poly(d, [(-30, 0), (30, 0), (30, 80), (60, 80), (0, 150), (-60, 80), (-30, 80)], 850, 900, 1, (250, 204, 21, int(255 * a)))
    a = seg(1, t)
    if a: emo("🎢", 540 + sx, 860, 600, a, rot=10 * math.sin(t * 1.5))
    pill(d, "YOU WEIGH 5x MORE", 1380, fade(t, T("weigh") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        emo("🛩", 540 + sx, 860, 560, a, rot=-25)
        if t > T("black", "out") - 0.6:
            k = ease((t - T("black", "out") + 0.6) / 0.8)
            d.rectangle([0, 330, W, 1340], fill=(0, 0, 0, int(200 * a * k * (0.8 + 0.2 * math.sin(t * 4)))))
    pill(d, "THEY BLACK OUT", 1380, fade(t, T("black", "out") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        d.line([(0, 1050), (W, 1050)], fill=(160, 160, 170, int(255 * a)), width=10)
        ts = T("stopped"); k = ease((t - STOPS[3][0]) / max(0.5, ts - STOPS[3][0]))
        x = -200 + 760 * k
        d.rounded_rectangle([x - 150, 930, x + 150, 1040], radius=20, fill=(220, 60, 50, int(255 * a)))
        if t < ts: d.polygon([(x - 150, 950), (x - 340, 985), (x - 150, 1020)], fill=(255, 170, 40, int(255 * a)))
        emo("🧍", x + 40, 900, 140, a)
    pill(d, "THE BLOOD VESSELS IN HIS EYES BURST", 1380, fade(t, T("burst") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([880, 600, 1000, 1200], fill=(150, 150, 160, int(255 * a)))
        tc = T("crash"); k = ease((t - STOPS[4][0]) / max(0.5, tc - STOPS[4][0]))
        emo("🏎", 120 + 640 * k, 1100, 300, a)
        if t > tc: emo("💥", 860, 1060, 300 * (1 - ease((t - tc) / 1.5)) + 40, a * (1 - ease((t - tc - 1) / 1.0)))
    pill(d, "HE SURVIVED", 1380, fade(t, T("he", "did") - 0.2, STOPS[5][0] - 0.2), (130, 230, 120))
    a = seg(5, t)
    if a:
        d.rectangle([700, 330, 860, 1340], fill=(120, 80, 50, int(255 * a)))
        emo("🐦", 600 + 40 * abs(math.sin(t * 20)), 820, 260, a)
    pill(d, "20 TIMES EVERY SECOND", 1380, fade(t, T("twenty", "times") - 0.2, STOPS[6][0] - 0.2))
    a = seg(6, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 80, 120, int(150 * a)))
        emo("🦀", 820, 900, 260, a)
        p = (t * 0.8) % 1.0; hit = p > 0.8
        emo("🦐", 330 + (120 if hit else 0), 900, 380, a, flip=True)
        if hit:
            glow(d, 680, 900, 60, (255, 255, 255), a); circ(d, 680, 900, 30, fill=(255, 255, 255, int(255 * a)))
        if t > T("glass") - 0.2:
            for j in range(7):
                ang = j * 0.9; d.line([(540, 760), (540 + math.cos(ang) * 600, 760 + math.sin(ang) * 600)], fill=(255, 255, 255, int(200 * a)), width=5)
    pill(d, "THE WATER BOILS", 1380, fade(t, T("boils") - 0.2, T("glass") - 0.4), (239, 68, 68))
    pill(d, "IT CAN CRACK AQUARIUM GLASS", 1380, fade(t, T("glass") - 0.4, DUR + 1), (239, 68, 68))
