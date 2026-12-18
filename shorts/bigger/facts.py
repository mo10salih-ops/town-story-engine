# The Bigger Things Get, The Scarier Space Gets. Runs inside shorts/make_short.py.
LY = 9.461e12
LABEL = "SIZE"
START, EPS = 0.0017, 0.0
def FMT(v):
    if v < 1: return "%.1f m" % (v * 1000)
    if v < 1e6: return "{:,} km".format(int(round(v)))
    if v < 1e9: return "%.1f million km" % (v / 1e6)
    if v < 1e12: return "%.0f billion km" % (v / 1e9)
    ly = v / LY
    if ly < 1e8: return "{:,} light years".format(int(round(ly, -3 if ly > 1e4 else 0)))
    return "%.0f billion light years" % (ly / 1e9)
STOPS = [(T("twelve", "thousand"), 12742), (T("one", "hundred", "forty"), 139820), (T("one", "point", "four"), 1.39e6),
         (T("one", "billion"), 1.0e9), (T("nine", "billion"), 9e9), (T("one", "hundred", "thousand", "light"), 1e5 * LY), (T("ninety", "three"), 93e9 * LY)]
BG0, BG1 = ((15, 25, 60), (5, 8, 25)), ((10, 0, 25), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 0.9
YELLOW = {"earth", "jupiter", "sun", "betelgeuse", "solar", "system", "neptune", "four", "hours", "milky", "way", "galaxy",
          "universe", "stars", "sand", "blue", "dot", "thousand", "million", "billion"}
RED = {"scarier", "swallow", "tiny", "you"}
SFX = [[T("swallow"), "thud", 0.8], [T("you're"), "ding", 0.5]]

def tag(d, x, y, text, a):
    d.text((x, y), text, font=font(34), fill=(255, 255, 255, int(255 * a)), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))

def spiral(d, cx, cy, R, a, t, n=900):
    rs2 = np.random.RandomState(8)
    for i in range(n):
        arm = i % 2; u = rs2.uniform(0, 1) ** 0.7
        ang = arm * math.pi + u * 7.5 + rs2.normal(0, 0.25) + t * 0.05
        r = u * R
        x, y = cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.55
        circ(d, x, y, 2.5 + 2 * (1 - u), fill=(200 + int(55 * (1 - u)), 190, 255, int(220 * a)))
    glow(d, cx, cy, 60, (255, 230, 180), a, 2.5)

def facts(d, t):
    a = fade(t, -1, T("jupiter") - 0.2)
    if a: earth(d, W / 2, 820, 60 + 220 * ease((t - 0.3) / 1.5), a)
    pill(d, "OUR WHOLE WORLD", 1180, fade(t, T("whole") - 0.1, T("jupiter") - 0.2))
    a = fade(t, T("jupiter") - 0.3, T("sun") - 0.2)
    if a:
        planet(d, W / 2 - 60, 820, 330, (214, 170, 120), a, bands=[(-220, 30, (190, 140, 100)), (-110, 40, (235, 205, 165)), (0, 34, (180, 120, 80)), (120, 45, (230, 200, 160)), (230, 24, (190, 145, 105))],
               spots=[(120, 110, 40, (200, 100, 70))])
        earth(d, W / 2 + 380, 520, 30, a); tag(d, W / 2 + 380, 590, "EARTH", a)
    pill(d, "1,000+ EARTHS FIT INSIDE", 1180, fade(t, T("over") - 0.1, T("sun") - 0.2))
    a = fade(t, T("sun") - 0.3, T("betelgeuse") - 0.2)
    if a:
        glow(d, W / 2, 820, 360, (255, 190, 60), a, 1.4); circ(d, W / 2, 820, 360, fill=(255, 210, 80, int(255 * a)))
        earth(d, W / 2 + 420, 460, 6, a); tag(d, W / 2 + 330, 420, "EARTH", a)
    pill(d, "1,000,000+ EARTHS", 1180, fade(t, T("a", "million") - 0.1, T("betelgeuse") - 0.2))
    a = fade(t, T("betelgeuse") - 0.3, T("nine", "billion") - 0.2)
    if a:
        glow(d, W / 2, 1300, 900, (255, 80, 40), a, 1.2); circ(d, W / 2, 1300, 900, fill=(220, 70, 40, int(255 * a)))
        glow(d, W / 2, 520, 4, (255, 230, 120), a, 3); tag(d, W / 2, 470, "OUR SUN", a)
    pill(d, "SWALLOWS EARTH AND MARS", 1300, fade(t, T("swallow") - 0.1, T("nine", "billion") - 0.2), (239, 68, 68))
    a = fade(t, T("nine", "billion") - 0.3, T("one", "hundred", "thousand", "light") - 0.2)
    if a:
        glow(d, W / 2, 820, 14, (255, 220, 100), a, 2.5)
        for k, r in enumerate((40, 60, 85, 120, 210, 300, 380, 440)):
            d.ellipse([W / 2 - r, 820 - r * 0.5, W / 2 + r, 820 + r * 0.5], outline=(255, 255, 255, int(90 * a)), width=2)
            ang = t * (1.5 / (k + 1)) + k
            circ(d, W / 2 + math.cos(ang) * r, 820 + math.sin(ang) * r * 0.5, 5 + (k > 3) * 6, fill=(200, 220, 255, int(255 * a)))
    pill(d, "SUNLIGHT TAKES 4 HOURS TO NEPTUNE", 1180, fade(t, T("light", n=0) - 0.1, T("one", "hundred", "thousand", "light") - 0.2))
    a = fade(t, T("milky") - 0.4, T("ninety", "three") - 0.2)
    if a: spiral(d, W / 2, 820, 440, a, t)
    pill(d, "UP TO 400 BILLION STARS", 1180, fade(t, T("four", "hundred", "billion") - 0.1, T("ninety", "three") - 0.2))
    a = fade(t, T("ninety", "three") - 0.3, T("somewhere") - 0.2)
    if a:
        rs2 = np.random.RandomState(12)
        for _ in range(260):
            x, y = rs2.uniform(60, 1020), rs2.uniform(420, 1240)
            d.ellipse([x - 6, y - 3, x + 6, y + 3], fill=(190, 170, 255, int(rs2.uniform(120, 255) * a)))
    pill(d, "MORE STARS THAN GRAINS OF SAND", 1300, fade(t, T("sand") - 0.1, T("somewhere") - 0.2))
    a = fade(t, T("somewhere") - 0.3, DUR + 1)
    if a:
        circ(d, W / 2, 820, 4, fill=(120, 180, 255, int(255 * a)))
        if t > T("you're") - 0.2: circ(d, W / 2, 820, 60, outline=(250, 204, 21, int(255 * a)), width=6)
    pill(d, "YOU ARE HERE", 1000, fade(t, T("you're") - 0.1, DUR + 1), (250, 204, 21), 80)
