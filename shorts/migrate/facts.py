# The Further They Travel, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE TRAVELED"
START = 100.0
FMT = lambda v: big(v, " KM")
STOPS = [(T("four", "thousand", "eight"), 4800), (T("eight", "thousand"), 8000), (T("thirteen", "thousand"), 13560), (T("twenty", "thousand"), 2e4),
         (T("seventy", "thousand"), 7e4), (T("two", "point", "four"), 2.4e6)]
BG0, BG1 = ((60, 125, 175), (25, 62, 102)), ((6, 14, 32), (1, 3, 8))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 245, 255), 0, False, False, False, 1.05
YELLOW = {"monarch", "butterfly", "canada", "mexico", "humpback", "godwit", "alaska", "tasmania", "leatherback", "turtle", "arctic", "tern", "moon", "summers"}
RED = {"crazier", "nobody", "stopping", "three"}
SFX = [[T("three", "times") - 0.1, "sparkle", 0.8]]

def route(d, t, a, t0, dur, p0, p1, bend, ch, size=150, flip=False, n=40):
    """a dotted arc from p0 to p1; the emoji travels along it over dur seconds"""
    k = ease((t - t0) / dur)
    pts = [((1 - u) * p0[0] + u * p1[0] + bend * math.sin(math.pi * u), (1 - u) * p0[1] + u * p1[1]) for u in (i / n for i in range(n + 1))]
    for i, (x, y) in enumerate(pts):
        if i / n <= k: circ(d, x, y, 6, fill=(255, 255, 255, int(200 * a)))
    u = k; emo(ch, (1 - u) * p0[0] + u * p1[0] + bend * math.sin(math.pi * u), (1 - u) * p0[1] + u * p1[1], size, a, flip=flip)

def facts(d, t):
    a = seg(-1, t)
    if a: earth(d, 540, 820, 300 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        poly(d, [(-300, -400), (250, -420), (200, -50), (60, 200), (100, 450), (-80, 430), (-250, 50)], 540, 860, 1, (90, 160, 90, int(255 * a)))
        route(d, t, a, STOPS[0][0], 5, (450, 500), (620, 1250), -200, "🦋", 160)
    pill(d, "IT HAS NEVER BEEN THERE", 1380, fade(t, T("never", "been") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 80, 150, int(200 * a)))
        emo("🧊", 140, 1200, 180, a); emo("🏝", 930, 520, 200, a)
        route(d, t, a, STOPS[1][0], 5, (180, 1100), (880, 620), 150, "🐳", 200, flip=True)
    pill(d, "TO HAVE THEIR BABIES", 1380, fade(t, T("babies") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 70, 140, int(170 * a)))
        route(d, t, a, STOPS[2][0], 7, (120, 450), (950, 1250), 250, "🐦", 150)
    pill(d, "11 DAYS NONSTOP", 1380, fade(t, T("eleven", "days") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 80, 160, int(200 * a)))
        route(d, t, a, STOPS[3][0], 5, (100, 900), (880, 820), 120, "🐢", 170)
    pill(d, "ACROSS THE WHOLE PACIFIC", 1380, fade(t, T("entire") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        earth(d, 540, 860, 300, a)
        circ(d, 540, 560, 50, fill=(245, 250, 255, int(255 * a))); circ(d, 540, 1160, 50, fill=(245, 250, 255, int(255 * a)))
        ang = (t - STOPS[4][0]) * 1.2
        emo("🐦", 540 + math.sin(ang) * 380, 860 - math.cos(ang) * 380, 130, a)
        if t > T("two", "summers") - 0.3: emo("☀", 200, 520, 130, a); emo("☀", 880, 1200, 130, a)
    pill(d, "2 SUMMERS EVERY YEAR", 1380, fade(t, T("two", "summers") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        earth(d, 220, 1000, 140, a); circ(d, 880, 560, 70, fill=(215, 215, 220, int(255 * a)))
        k = (t - STOPS[5][0]) / 2.2; trip = min(3, k / 2)
        for j in range(int(trip) + 1): d.line([(300, 930 - j * 14), (820, 590 - j * 14)], fill=(255, 255, 255, int(140 * a)), width=4)
        u = k % 2; u = u if u < 1 else 2 - u
        emo("🐦", 300 + 520 * u, 930 - 340 * u, 110, a, flip=(k % 2) >= 1)
    pill(d, "TO THE MOON AND BACK x3", 1380, fade(t, T("three", "times") - 0.2, DUR + 1), (250, 204, 21))
