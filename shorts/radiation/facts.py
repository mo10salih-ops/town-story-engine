# The More Radiation, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "RADIATION (MICROSIEVERTS)"
START, EPS = 0.01, 0.001
FMT = lambda v: "%.1f" % v if v < 1 else big(v, " / HOUR" if v > 9e7 else "")
STOPS = [(T("zero", "point", "one"), 0.1), (T("forty", "microsieverts"), 40), (T("two", "thousand", "four"), 2400),
         (T("one", "hundred", "sixty"), 1.6e5), (T("five", "million"), 5e6), (T("one", "hundred", "million"), 1e8)]
BG0, BG1 = ((60, 110, 85), (20, 50, 35)), ((10, 22, 10), (0, 4, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (170, 255, 140), 0, False, False, True, 0.9
YELLOW = {"banana", "potassium", "flight", "space", "rocks", "air", "station", "flashes", "light", "elephant's", "foot", "chernobyl"}
RED = {"scarier", "die", "killed", "deadly", "hour"}
SFX = [[T("flashes") - 0.1, "sparkle", 0.6], [T("die") - 0.1, "thud", 0.8], [T("killed") - 0.1, "thud", 1.0]]

def facts(d, t):
    a = seg(-1, t)
    if a: glow(d, 540, 820, 260, (120, 255, 100), a); emo("☢", 540, 820, 520 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=t * 40)
    a = seg(0, t)
    if a: glow(d, 540, 850, 220, (150, 255, 120), a * 0.6); emo("🍌", 540, 850, 520, a, rot=8 * math.sin(t * 2))
    pill(d, "BANANAS ARE RADIOACTIVE", 1380, fade(t, T("radioactive") - 0.2, T("don't") - 0.1), (150, 255, 120))
    pill(d, "DON'T WORRY", 1380, fade(t, T("don't") - 0.1, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        for j in range(18):
            y = (j * 97 + t * 600) % 1200 + 300; x = (j * 173) % 1000 + 40
            d.line([(x, y - 40), (x, y)], fill=(170, 255, 140, int(180 * a)), width=4)
        emo("✈", 200 + (t - STOPS[1][0]) * 90, 900 - (t - STOPS[1][0]) * 20, 360, a)
    a = seg(2, t)
    if a:
        earth(d, 540, 900, 330, a)
        emo("⛰", 400, 800, 160, a); emo("☀", 850, 450, 160, a)
    pill(d, "EVERY YEAR, FROM NATURE", 1380, fade(t, T("every", "year") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        iss(d, 540, 520, 1.6, a)
        emo("👁", 540, 1000, 420, a)
        for j in range(6):
            if math.sin(t * 9 + j * 2.3) > 0.85: circ(d, 400 + j * 50, 950 + (j * 37) % 100, 18, fill=(255, 255, 255, int(255 * a)))
    pill(d, "FLASHES OF LIGHT", 1380, fade(t, T("flashes") - 0.2, STOPS[4][0] - 0.2), (150, 255, 120))
    a = seg(4, t)
    if a: glow(d, 540, 860, 250, (255, 60, 60), a); emo("💀", 540, 860, 480, a)
    pill(d, "MORE THAN HALF WOULD DIE", 1380, fade(t, T("die") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        d.rectangle([0, 1250, W, H], fill=(40, 35, 30, int(255 * a)))
        glow(d, 540, 1050, 260, (255, 140, 40), a * (0.7 + 0.3 * math.sin(t * 4)))
        poly(d, [(-260, 200), (-230, 0), (-160, -150), (-60, -230), (60, -210), (170, -120), (230, 20), (270, 200)], 540, 1050, 1, (70, 55, 40, int(255 * a)))
        for dx, dy, r in ((-120, -40, 50), (40, -110, 60), (120, 40, 55), (-30, 70, 45)): circ(d, 540 + dx, 1050 + dy, r, fill=(95, 75, 55, int(255 * a)))
    pill(d, "THE ELEPHANT'S FOOT", 1380, fade(t, T("elephant's") - 0.2, T("five", "minutes") - 0.2))
    pill(d, "5 MINUTES = DEATH", 1380, fade(t, T("five", "minutes") - 0.2, DUR + 1), (239, 68, 68))
