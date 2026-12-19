# The Slower It Gets, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "SPEED"
START = 5000.0
def FMT(v):                                         # v is metres per hour
    if v >= 100: return "%.2f KM PER HOUR" % (v / 1000)
    if v >= 1: return "%.1f MM PER SECOND" % (v / 3.6)
    if v * 24 >= 0.1: return "%.1f M PER DAY" % (v * 24)
    if v * 72000 >= 0.5: return "%.1f CM PER MONTH" % (v * 72000)
    return "%.1f CM PER YEAR" % (v * 876600)
STOPS = [(T("a", "quarter"), 250), (T("about", "one", "millimeter"), 3.6), (T("less", "than", "a", "meter"), 0.03),
         (T("one", "centimeter", "a", "month"), 1.4e-5), (T("two", "and", "a", "half"), 2.85e-6)]
BG0, BG1 = ((95, 145, 115), (40, 82, 62)), ((14, 26, 22), (3, 7, 6))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 255, 230), 0, False, False, False, 0.95
YELLOW = {"sloth", "snail", "glacier", "hair", "continents", "fingernails", "green", "valleys", "america", "europe"}
RED = {"weirder", "crash"}
SFX = [[T("crash") - 0.1, "thud", 0.8]]

def land(d, x, y, s, a, col=(90, 160, 80)):
    poly(d, [(-120, -200), (60, -220), (140, -80), (90, 60), (130, 200), (0, 260), (-60, 120), (-140, 0)], x, y, s, col + (int(255 * a),))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("⏳", 540, 840, 500 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=180 * ease((t - 1.5) / 0.6))
    a = seg(0, t)
    if a:
        d.line([(0, 640), (W, 600)], fill=(110, 75, 45, int(255 * a)), width=40)
        x = 300 + (t - STOPS[0][0]) * 25
        emo("🦥", x, 780, 380, a)
        for j in range(8): circ(d, x - 90 + (j * 37) % 180, 740 + (j * 53) % 130, 9, fill=(80, 200, 90, int(200 * a)))
    pill(d, "PLANTS GROW IN ITS FUR", 1380, fade(t, T("tiny", "plants") - 0.2, STOPS[1][0] - 0.2), (120, 230, 120))
    a = seg(1, t)
    if a:
        d.rectangle([0, 1150, W, H], fill=(110, 85, 60, int(255 * a)))
        x = 360 + (t - STOPS[1][0]) * 12
        d.line([(80, 1140), (x - 80, 1140)], fill=(220, 240, 255, int(150 * a)), width=12)
        emo("🐌", x, 1060, 300, a)
    pill(d, "2 WEEKS TO GO 1 KM", 1380, fade(t, T("two", "weeks") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        poly(d, [(-540, 500), (-540, -200), (-300, -500), (-150, -250), (0, -100), (150, -250), (300, -520), (540, -180), (540, 500)], 540, 1000, 1, (120, 115, 125, int(255 * a)))
        poly(d, [(-200, 500), (-140, 0), (-60, -160), (60, -160), (140, 0), (200, 500)], 540, 1000, 1, (215, 235, 250, int(255 * a)))
        for x0, y0 in ((-300, -500), (300, -520)): poly(d, [(-80, 90), (0, 0), (80, 90)], 540 + x0, 1000 + y0, 1, (245, 250, 255, int(255 * a)))
    pill(d, "STRONG ENOUGH TO CARVE VALLEYS", 1380, fade(t, T("carve") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("👱", 540, 850, 520, a)
        g = (t - STOPS[3][0]) * 6
        for j in range(9): d.line([(380 + j * 40, 700), (370 + j * 40 - 10 * math.sin(j), 940 + g + (j % 3) * 15)], fill=(240, 200, 80, int(255 * a)), width=10)
    pill(d, "GROWING RIGHT NOW", 1380, fade(t, T("growing") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        tp, tc = T("two", "hundred", "million"), T("crash")
        gap = 260 + (t - STOPS[4][0]) * 6 if t < tp else 0 if t < tc - 1.5 else 300 * (1 - ease((t - tc + 1.5) / 1.5))
        d.rectangle([0, 520, W, 1300], fill=(40, 100, 180, int(220 * a)))
        land(d, 540 - gap / 2 - 110, 900, 1.1, a); land(d, 540 + gap / 2 + 110, 900, 1.1, a, (150, 170, 80))
        if t < tp: emo("💅", 540, 1180, 140, a)
    pill(d, "AS FAST AS YOUR NAILS GROW", 1380, fade(t, T("fingernails") - 0.2, T("two", "hundred", "million") - 0.2))
    pill(d, "PANGAEA", 1380, fade(t, T("giant", "continent") - 0.2, T("crash") - 1.6))
    pill(d, "THEY'LL CRASH BACK TOGETHER", 1380, fade(t, T("crash") - 1.6, DUR + 1), (239, 68, 68))
