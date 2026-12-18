# The Hotter It Gets, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "TEMPERATURE"
START = 20.0
def FMT(v):
    if v < 1e6: return "{:,} °C".format(int(round(v)))
    if v < 1e12: return "{:,} million °C".format(int(round(v / 1e6)))
    return "{:.1f} trillion °C".format(v / 1e12)
STOPS = [(T("fifty", "seven"), 56.7), (T("four", "hundred", "sixty"), 465), (T("one", "thousand", "two"), 1200),
         (T("five", "thousand", "five"), 5500), (T("thirty", "thousand"), 30000), (T("fifteen", "million"), 15e6), (T("five", "point", "five"), 5.5e12)]
BG0, BG1 = ((70, 34, 22), (28, 10, 8)), ((200, 70, 10), (90, 10, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 190, 110), 1, False, False, False, 0.85
YELLOW = {"death", "valley", "venus", "lead", "mercury", "lava", "sun", "lightning", "five", "times", "core", "atoms",
          "switzerland", "earth", "degrees", "million", "trillion", "hundred", "thousand"}
RED = {"scarier", "hottest", "hotter", "humans", "glows"}
SFX = [[T("lightning") - 0.1, "thud", 1.0], [T("humans"), "ui_glitch", 0.5]]

def sun(d, cx, cy, r, a, t):
    glow(d, cx, cy, r, (255, 190, 60), a, 1.7)
    circ(d, cx, cy, r, fill=(255, 214, 90, int(255 * a)))
    rs2 = np.random.RandomState(2)
    for _ in range(40):
        ang, rr = rs2.uniform(0, 2 * math.pi), r * math.sqrt(rs2.uniform(0, 0.85))
        circ(d, cx + math.cos(ang) * rr, cy + math.sin(ang) * rr, r * 0.06 * (1 + 0.3 * math.sin(t * 3 + ang * 5)), fill=(255, 170, 50, int(200 * a)))

def facts(d, t):
    a = fade(t, -1, T("fifty", "seven") - 0.1)
    if a:                                                          # thermometer filling up
        d.rounded_rectangle([W / 2 - 45, 450, W / 2 + 45, 1000], radius=45, outline=(255, 255, 255, int(255 * a)), width=10)
        lvl = 990 - 480 * ease(t / 2.5)
        d.rounded_rectangle([W / 2 - 25, lvl, W / 2 + 25, 1010], radius=25, fill=(239, 68, 68, int(255 * a)))
        circ(d, W / 2, 1040, 85, fill=(239, 68, 68, int(255 * a)), outline=(255, 255, 255, int(255 * a)), width=10)
    a = fade(t, T("fifty", "seven") - 0.3, T("four", "hundred", "sixty") - 0.2)
    if a:
        sun(d, W / 2 + 250, 560, 110, a, t)
        d.polygon([(0, 900), (W, 860), (W, 1300), (0, 1300)], fill=(214, 160, 100, int(255 * a)))
        for k in range(9):
            x = 80 + k * 115
            d.line([(x, 940), (x + 40, 1010), (x + 10, 1080), (x + 60, 1150)], fill=(150, 100, 60, int(255 * a)), width=6)
    pill(d, "DEATH VALLEY, USA", 1180, fade(t, T("death") - 0.1, T("four", "hundred", "sixty") - 0.2))
    a = fade(t, T("venus") - 0.3, T("one", "thousand", "two") - 0.2)
    if a:
        planet(d, W / 2, 820, 270, (230, 170, 70), a, bands=[(-150, 30, (245, 200, 110)), (-40, 40, (210, 140, 60)), (80, 34, (245, 195, 100)), (180, 24, (205, 135, 55))])
        if t > T("mercury") - 0.3: planet(d, 160, 560, 50, (150, 145, 140), a * ease((t - T("mercury") + 0.3) / 0.4))
    pill(d, "HOT ENOUGH TO MELT LEAD", 1180, fade(t, T("lead") - 0.1, T("mercury") - 0.2))
    pill(d, "HOTTER THAN MERCURY", 1180, fade(t, T("mercury") - 0.1, T("one", "thousand", "two") - 0.2))
    a = fade(t, T("lava") - 0.3, T("five", "thousand", "five") - 0.2)
    if a:
        d.polygon([(0, 700), (W, 650), (W, 1300), (0, 1300)], fill=(40, 28, 26, int(255 * a)))
        for k in range(7):
            x = 100 + k * 150 + math.sin(t * 0.8 + k) * 30; y = 760 + (k % 3) * 160 + t * 8 % 40
            glow(d, x, y, 60, (255, 120, 20), a, 1.8)
            d.ellipse([x - 110, y - 40, x + 110, y + 40], fill=(255, 110 + (k % 3) * 30, 20, int(255 * a)))
    pill(d, "IT GLOWS FROM THE HEAT", 1180, fade(t, T("glows") - 0.1, T("five", "thousand", "five") - 0.2))
    a = fade(t, T("surface") - 0.3, T("thirty", "thousand") - 0.2)
    if a: sun(d, W / 2, 820, 300, a, t)
    a = fade(t, T("lightning") - 0.3, T("fifteen", "million") - 0.2)
    if a:
        fl = max(0, 1 - ((t - T("lightning") + 0.1) % 1.6) / 0.25)
        if fl: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(110 * fl * a)))
        pts = [(560, 380), (430, 760), (560, 760), (420, 1120), (700, 650), (560, 650), (680, 380)]
        glow(d, 560, 750, 200, (200, 220, 255), a * (0.4 + 0.6 * fl))
        d.polygon(pts, fill=(255, 245, 160, int(255 * a)))
    pill(d, "5x HOTTER THAN THE SUN", 1180, fade(t, T("five", "times") - 0.1, T("every") - 0.3), (239, 68, 68))
    pill(d, "100 TIMES EVERY SECOND", 1180, fade(t, T("every") - 0.2, T("fifteen", "million") - 0.2))
    a = fade(t, T("core") - 0.3, T("five", "point", "five") - 0.2)
    if a:
        for r, c in ((330, (255, 170, 40)), (240, (255, 210, 80)), (150, (255, 240, 170)), (70, (255, 255, 255))):
            circ(d, W / 2, 820, r + 6 * math.sin(t * 3 + r), fill=c + (int(255 * a),))
    pill(d, "SMASHES ATOMS TOGETHER", 1180, fade(t, T("smash") - 0.1, T("five", "point", "five") - 0.2))
    a = fade(t, T("five", "point", "five") - 0.3, T("so", "the") - 0.2)
    if a:
        circ(d, W / 2, 820, 330, outline=(180, 200, 230, int(255 * a)), width=26)
        rs2 = np.random.RandomState(int(t * 4))
        for _ in range(40):
            ang, L = rs2.uniform(0, 2 * math.pi), rs2.uniform(100, 300)
            d.line([(W / 2, 820), (W / 2 + math.cos(ang) * L, 820 + math.sin(ang) * L)], fill=(rs2.randint(150, 255), rs2.randint(150, 255), 255, int(230 * a)), width=4)
        glow(d, W / 2, 820, 40, (255, 255, 255), a, 2.5)
    pill(d, "MADE BY HUMANS", 1180, fade(t, T("humans") - 0.1, T("so", "the") - 0.2), (239, 68, 68))
    a = fade(t, T("so", "the") - 0.3, DUR + 1)
    if a: glow(d, W / 2, 820, 260, (255, 120, 40), a); earth(d, W / 2, 820, 250, a)
    pill(d, "RIGHT HERE ON EARTH", 1180, a, (239, 68, 68))
