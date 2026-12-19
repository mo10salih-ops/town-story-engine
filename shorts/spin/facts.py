# The Faster It Spins, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "SPINS PER MINUTE"
START, EPS = 0.0001, 1e-5
FMT = lambda v: "%.4f" % v if v < 1 else "%.1f" % v if v < 10 else big(v)
STOPS = [(T("once", "a", "day"), 1 / 1440), (T("three", "hundred", "eight"), 308), (T("one", "thousand", "four"), 1400), (T("fifteen", "thousand"), 15000),
         (T("forty", "three"), 43000), (T("four", "hundred", "thousand"), 4e5), (T("more", "than", "sixty"), 6e10)]
BG0, BG1 = ((55, 65, 125), (22, 26, 62)), ((5, 5, 22), (0, 0, 4))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 235, 255), 0, False, False, False, 1.1
YELLOW = {"earth", "equator", "skater", "washing", "machine", "formula", "engine", "pulsar", "dentist's", "drill", "laser", "particle"}
RED = {"crazier", "faster", "fastest"}
SFX = [[T("dentist's") - 0.1, "ui_glitch", 0.6], [T("faster", "than", "the") - 0.1, "thud", 0.8]]

def blur(d, cx, cy, r, a, n=3):
    for k in range(n): d.arc([cx - r - k * 18, cy - r - k * 18, cx + r + k * 18, cy + r + k * 18], (k * 90 + 0) % 360, (k * 90 + 120) % 360, fill=(255, 255, 255, int(160 * a)), width=6)

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🌀", 540, 820, 500 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=t * 200)
    a = seg(0, t)
    if a:
        emo("🌍", 540, 820, 520, a)
        d.arc([220, 640, 860, 1000], 20, 160, fill=(255, 230, 120, int(230 * a)), width=10)
        poly(d, [(0, -22), (40, 0), (0, 22)], 260, 920, 1, (255, 230, 120, int(230 * a)), flip=-1)
    pill(d, "1,670 KM/H AT THE EQUATOR", 1380, fade(t, T("equator") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        d.ellipse([140, 1180, 940, 1320], fill=(210, 235, 250, int(255 * a)))
        emo("🧍", 540, 960, 460, a, flip=int(t * 10) % 2 == 0); blur(d, 540, 960, 170, a)
    pill(d, "5 SPINS EVERY SECOND", 1380, fade(t, T("five", "spins") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rounded_rectangle([250, 480, 830, 1250], radius=30, fill=(240, 242, 246, int(255 * a)))
        circ(d, 540, 880, 230, fill=(150, 160, 175, int(255 * a))); circ(d, 540, 880, 190, fill=(60, 90, 140, int(255 * a)))
        for j, c in enumerate(((230, 70, 70), (250, 200, 60), (70, 170, 90), (240, 240, 240))):
            ang = t * 14 + j * 1.57; circ(d, 540 + math.cos(ang) * 110, 880 + math.sin(ang) * 110, 50, fill=c + (int(255 * a),))
    pill(d, "THAT'S WHY CLOTHES COME OUT DRY", 1380, fade(t, T("clothes") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🏎", 540, 900, 560, a)
        for j in range(6): d.line([(40, 820 + j * 30), (180 + (j * 47 + t * 900) % 120, 820 + j * 30)], fill=(255, 255, 255, int(140 * a)), width=6)
    pill(d, "250 TIMES EVERY SECOND", 1380, fade(t, T("two", "hundred", "fifty") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        ang = t * 17
        for s in (1, -1): d.polygon([(540, 820), (540 + s * 900 * math.cos(ang - 0.08), 820 + s * 900 * math.sin(ang - 0.08)), (540 + s * 900 * math.cos(ang + 0.08), 820 + s * 900 * math.sin(ang + 0.08))], fill=(200, 230, 255, int(110 * a)))
        glow(d, 540, 820, 90, (180, 220, 255), a); circ(d, 540, 820, 90, fill=(235, 245, 255, int(255 * a)))
    pill(d, "716 TIMES EVERY SECOND", 1380, fade(t, T("seven", "hundred", "sixteen") - 0.2, T("quarter") - 0.2))
    pill(d, "1/4 THE SPEED OF LIGHT", 1380, fade(t, T("quarter") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        emo("🦷", 380, 1000, 320, a)
        d.rounded_rectangle([560, 560, 700, 760], radius=40, fill=(210, 215, 225, int(255 * a)))
        d.polygon([(600, 760), (660, 760), (620, 900)], fill=(170, 175, 185, int(255 * a))); blur(d, 630, 830, 40, a, 2)
    pill(d, "FASTER THAN THE FASTEST STAR", 1380, fade(t, T("faster", "than", "the") - 0.2, STOPS[6][0] - 0.2), (239, 68, 68))
    a = seg(6, t)
    if a:
        emo("🔬", 280, 1050, 300, a)
        d.line([(0, 760), (540, 760)], fill=(255, 60, 60, int(230 * a)), width=10)
        for k in range(4): d.arc([540 - 40 - k * 25, 760 - 40 - k * 25, 540 + 40 + k * 25, 760 + 40 + k * 25], (t * 2000 + k * 90) % 360, (t * 2000 + k * 90 + 200) % 360, fill=(255, 255, 255, int(200 * a)), width=5)
        circ(d, 540, 760, 12, fill=(255, 255, 255, int(255 * a)))
    pill(d, "FASTEST SPIN EVER MADE", 1380, fade(t, T("faster", "than", "anything") - 0.2, DUR + 1), (250, 204, 21))
