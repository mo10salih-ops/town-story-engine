# The More There Are, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "HOW MANY"
START = 1e6
FMT = lambda v: big(v) if v < 1e30 else "1 WITH %d ZEROS" % round(math.log10(v))
STOPS = [(T("eight", "billion"), 8e9), (T("three", "trillion"), 3e12), (T("twenty", "quadrillion"), 2e16), (T("seven", "and", "a", "half"), 7.5e18),
         (T("a", "septillion"), 1e24), (T("seven", "octillion"), 7e27), (T("a", "one", "with"), 1e80)]
BG0, BG1 = ((45, 75, 130), (15, 25, 65)), ((3, 3, 12), (0, 0, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (235, 240, 255), 0, False, False, False, 1.0
YELLOW = {"people", "trees", "galaxy", "ants", "sand", "stars", "universe", "atoms", "body", "you", "zeros"}
RED = {"crazier", "empty", "more"}
SFX = [[T("galaxy") - 0.1, "sparkle", 0.6], [T("empty") - 0.1, "ui_glitch", 0.6]]

def grid(ch, a, t, t0, n0, n1, y0=420, y1=1300):
    """a grid of emojis that shrinks from n0 to n1 per row (zooming out)"""
    n = int(n0 + (n1 - n0) * ease((t - t0) / 3.0)); s = W / n
    for r in range(int((y1 - y0) / s)):
        for c in range(n): emo(ch, s * (c + 0.5), y0 + s * (r + 0.5), s * 0.9, a)

def galaxy(d, cx, cy, R, a, t, n=500):
    for i in range(n):
        k = i / n; ang = k * 12 + (i % 2) * math.pi + t * 0.2; r = R * k
        circ(d, cx + math.cos(ang) * r + (i * 37 % 21 - 10), cy + math.sin(ang) * r * 0.45 + (i * 53 % 17 - 8), 3, fill=(255, 250, 230, int(200 * a)))
    glow(d, cx, cy, 50, (255, 240, 200), a)

def facts(d, t):
    a = seg(-1, t)
    if a: earth(d, 540, 820, 300 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: grid("🧍", a, t, STOPS[0][0], 4, 12)
    a = seg(1, t)
    if a:
        if t < T("stars", "in", "our") - 0.2: grid("🌳", a, t, STOPS[1][0], 5, 14)
        else: galaxy(d, 540, 820, 420, a, t)
    pill(d, "~400 TREES PER PERSON", 1380, fade(t, T("almost", "four") - 0.2, T("stars", "in", "our") - 0.2))
    pill(d, "MORE TREES THAN STARS IN OUR GALAXY", 1380, fade(t, T("stars", "in", "our") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        for j in range(60):
            emo("🐜", (j * 83 + t * 120) % 1240 - 80, 440 + (j * 131) % 860, 70, a, rot=-90)
        emo("🧍", 540, 860, 300, a)
    pill(d, "2.5 MILLION ANTS PER PERSON", 1380, fade(t, T("two", "and", "a", "half") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.rectangle([0, 950, W, 1330], fill=(235, 205, 140, int(255 * a))); d.rectangle([0, 820, W, 950], fill=(40, 140, 200, int(255 * a)))
        rs2 = np.random.RandomState(4)
        for _ in range(400): circ(d, rs2.uniform(0, W), rs2.uniform(960, 1330), 3, fill=(180, 150, 90, int(255 * a)))
        emo("🏖", 540, 650, 260, a)
    a = seg(4, t)
    if a:
        rs2 = np.random.RandomState(5)
        for _ in range(300): circ(d, rs2.uniform(0, W), rs2.uniform(330, 1340), rs2.uniform(1.5, 4), fill=(255, 255, 255, int(rs2.uniform(120, 255) * a)))
        galaxy(d, 300, 650, 150, a, t, 150); galaxy(d, 780, 1050, 180, a, t, 180)
    pill(d, "MORE STARS THAN GRAINS OF SAND", 1380, fade(t, T("even", "more") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        emo("🧍", 540, 860, 820, a)
        for j in range(80): circ(d, 470 + (j * 37) % 140, 520 + (j * 71) % 700, 4, fill=(255, 255, 255, int(160 * a * (0.5 + 0.5 * math.sin(t * 6 + j)))))
        emo("⚛", 820, 560, 150, a, rot=t * 60)
    pill(d, "MORE ATOMS IN YOU THAN STARS", 1380, fade(t, T("more", "atoms") - 0.2, STOPS[6][0] - 0.2), (239, 68, 68))
    a = seg(6, t)
    if a:
        z = ease((t - STOPS[6][0]) / 4.0)
        for i in range(6): galaxy(d, 540 + (i - 2.5) * 300 * (1 - z * 0.8), 820 + ((i * 2) % 3 - 1) * 260 * (1 - z * 0.8), 120 * (1 - z * 0.8), a, t, 120)
    pill(d, "ALMOST ALL EMPTY SPACE", 1380, fade(t, T("empty") - 0.2, DUR + 1), (239, 68, 68))
