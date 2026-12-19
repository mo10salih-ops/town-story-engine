# The Faster The Wind, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "WIND SPEED"
START = 10.0
FMT = lambda v: big(v, " KM/H")
STOPS = [(T("one", "hundred", "twenty"), 120), (T("two", "hundred", "ninety"), 295), (T("four", "hundred", "eight"), 408),
         (T("four", "hundred", "eighty"), 480), (T("two", "thousand"), 2100), (T("one", "point", "four"), 1.4e6)]
BG0, BG1 = ((120, 140, 165), (55, 65, 85)), ((6, 8, 28), (0, 0, 6))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 235, 245), 0, False, False, False, 0.85
YELLOW = {"hurricane", "dorian", "bahamas", "gust", "australia", "tornado", "oklahoma", "neptune", "solar", "wind", "magnetic", "shield", "glow"}
RED = {"scarier", "smashing", "fastest", "strongest"}
SFX = [[T("rip") - 0.1, "thud", 0.6], [T("tornado") - 0.1, "whoosh", 0.9], [T("glow") - 0.1, "sparkle", 0.8]]
rw = np.random.RandomState(7)
WL = [(rw.uniform(300, 1350), rw.uniform(0, 1400), rw.uniform(60, 240), rw.uniform(0.6, 1.4)) for _ in range(28)]

def facts(d, t):
    sp = 120 + 260 * math.log10(max(10, counter(t)))           # wind lines speed up with the counter
    for y, x0, L, k in WL:
        x = (x0 + t * sp * k) % 1500 - 250
        d.line([(x, y), (x + L * (0.6 + sp / 1400), y)], fill=(255, 255, 255, 70), width=4)
    emo("🌪", 540 + math.sin(t * 5) * 30, 820, 620 * (0.6 + 0.4 * ease(t / 0.6)), seg(-1, t))
    a = seg(0, t)
    if a:
        emo("🏠", 380, 1060, 380, a)
        k = ease((t - T("rip")) / 1.2)
        poly(d, [(-150, 0), (0, -90), (150, 0)], 380 + k * 700, 900 - k * 500, 1, (200, 60, 50, int(255 * a * (1 - k * 0.5))))
        emo("🌳", 820, 1020, 360, a, rot=-12 - 10 * math.sin(t * 6))
    a = seg(1, t)
    if a:
        emo("🏝", 300, 1200, 170, a); emo("🏝", 760, 1150, 140, a)
        emo("🌀", 540, 820, 600, a, rot=t * 140)
    pill(d, "STUCK FOR MORE THAN A DAY", 1380, fade(t, T("more", "than", "a", "day") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        emo("🌬", 300, 820, 420, a)
        emo("🌳", 820, 1000, 260 * (1 + 0.05 * math.sin(t * 9)), a, rot=-35)
    pill(d, "STRONGEST GUST EVER MEASURED", 1380, fade(t, T("gust") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🌪", 540 + math.sin(t * 3) * 60, 860, 760, a)
        for j, ch in enumerate("🐄🚗🌳"):
            ang = t * 4 + j * 2.1
            emo(ch, 540 + math.cos(ang) * 300, 700 + math.sin(ang) * 120 - j * 60, 120, a, rot=t * 200 + j * 90)
    pill(d, "FASTEST WINDS EVER ON EARTH", 1380, fade(t, T("fastest", "winds") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        circ(d, 150, 420, 10, fill=(255, 250, 220, int(255 * a))); glow(d, 150, 420, 14, (255, 240, 180), a)
        planet(d, 560, 860, 320, (60, 110, 230), a, bands=[(-120, 30, (80, 140, 240)), (60, 40, (50, 90, 200)), (180, 25, (90, 150, 245))])
        for j in range(6):
            x = (j * 260 + t * 900) % 1300 - 200; y = 700 + j * 50
            d.line([(x, y), (x + 140, y)], fill=(235, 245, 255, int(220 * a)), width=10)
    pill(d, "FASTEST WINDS OF ANY PLANET", 1380, fade(t, T("any", "planet") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        glow(d, -60, 820, 330, (255, 200, 60), a); circ(d, -60, 820, 330, fill=(255, 210, 70, int(255 * a)))
        ex, ey = 820, 820
        for j in range(40):                                  # particles stream right and bend around the shield
            x = 300 + ((j * 53 + t * 700) % 700); y0 = 520 + (j * 37) % 600
            dy = y0 - ey; bend = max(0, 1 - abs(x - (ex - 160)) / 260) * (1 if dy >= 0 else -1) * 140 if x < ex else (1 if dy >= 0 else -1) * 140
            if abs(dy) < 230 and x > ex - 260: y0 += bend
            circ(d, x, y0, 5, fill=(255, 230, 150, int(200 * a)))
        for r in (200, 240):
            d.arc([ex - r, ey - r, ex + r, ey + r], 110, 250, fill=(90, 220, 255, int(200 * a)), width=8)
        earth(d, ex, ey, 100, a)
        g = a * ease((t - T("glow") + 0.2) / 0.8)
        if g:
            for j in range(5):
                d.arc([ex - 120 - j * 8, ey - 170 - j * 8, ex + 120 + j * 8, ey - 40], 200, 340, fill=(80, 255, 140, int(150 * g)), width=10)
    pill(d, "EARTH'S INVISIBLE SHIELD", 1380, fade(t, T("invisible") - 0.2, DUR + 1), (90, 220, 255))
