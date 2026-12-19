# The Closer You Get To Jupiter, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE TO JUPITER'S CENTER"
START = 7e8
FMT = lambda v: big(v, " KM")
STOPS = [(T("seven", "hundred", "million"), 7e8), (T("six", "hundred", "seventy"), 6.71e5), (T("four", "hundred", "twenty"), 4.22e5), (T("seventy", "one"), 7.15e4),
         (T("fifty", "five"), 5.5e4), (T("and", "then", "the", "center"), 0)]
BG0, BG1 = ((50, 40, 60), (20, 15, 28)), ((40, 20, 10), (10, 4, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 235, 210), 0, False, False, False, 0.85
YELLOW = {"jupiter", "europa", "ocean", "io", "volcanic", "great", "red", "spot", "metal", "juno", "fuzzy"}
RED = {"scarier", "crushed", "never", "pressure"}
SFX = [[T("crushed") - 0.1, "thud", 1.0]]
BANDS = [(-0.6, 0.08, (200, 160, 120)), (-0.3, 0.1, (170, 110, 80)), (0.05, 0.12, (220, 190, 150)), (0.35, 0.1, (175, 115, 85)), (0.65, 0.07, (205, 170, 130))]

def jup(d, x, y, r, a):
    planet(d, x, y, r, (225, 200, 165), a, bands=[(dy * r, h * r, c) for dy, h, c in BANDS], spots=[(0.3 * r, 0.42 * r, 0.12 * r, (200, 90, 60))])

def facts(d, t):
    a = seg(-1, t)
    if a: jup(d, 540, 840, 320 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        jup(d, 540, 840, 380, a)
        if t > T("fit") - 0.4:
            for j, (r, c) in enumerate(((22, (40, 110, 220)), (20, (230, 200, 140)), (12, (200, 90, 50)), (9, (160, 160, 160)), (60, (210, 190, 140)), (40, (150, 210, 230)), (38, (60, 110, 230)))):
                circ(d, 330 + j * 70, 840, r, fill=c + (int(255 * a * ease((t - T("fit") + 0.4 - j * 0.08) / 0.3)),))
    pill(d, "ALL THE PLANETS COULD FIT INSIDE", 1380, fade(t, T("fit") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        circ(d, 540, 840, 300, fill=(235, 225, 210, int(255 * a)))
        for j in range(8): d.line([(300 + j * 60, 600 + (j * 37) % 120), (380 + j * 50, 1040 - (j * 53) % 140)], fill=(160, 100, 70, int(200 * a)), width=5)
        if t > T("ocean") - 0.3: d.pieslice([240, 540, 840, 1140], 0, 180, fill=(30, 90, 200, int(230 * a * ease((t - T("ocean") + 0.3) / 0.5))))
    pill(d, "2x ALL OF EARTH'S OCEANS", 1380, fade(t, T("twice") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        circ(d, 540, 900, 300, fill=(235, 200, 80, int(255 * a)))
        for dx, dy, r in ((-120, -80, 40), (90, 40, 50), (-30, 150, 35), (150, -140, 30)): circ(d, 540 + dx, 900 + dy, r, fill=(120, 60, 30, int(255 * a)))
        for j, (dx, dy) in enumerate(((-120, -80), (90, 40), (150, -140))):
            h = 120 + 60 * math.sin(t * 3 + j)
            d.polygon([(540 + dx - 20, 900 + dy), (540 + dx - 70, 900 + dy - h), (540 + dx + 70, 900 + dy - h), (540 + dx + 20, 900 + dy)], fill=(255, 140, 60, int(150 * a)))
    pill(d, "HUNDREDS OF VOLCANOES", 1380, fade(t, T("volcanic") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        for k, (dy, h, c) in enumerate(BANDS * 2): d.rectangle([0, 330 + k * 101, W, 431 + k * 101], fill=c + (int(255 * a),))
        cx, cy = 540, 860
        for k in range(5): d.ellipse([cx - 340 + k * 50, cy - 180 + k * 28, cx + 340 - k * 50, cy + 180 - k * 28], fill=(190 + k * 10, 80 + k * 12, 60, int(255 * a)))
        d.arc([cx - 300, cy - 150, cx + 300, cy + 150], (t * 60) % 360, (t * 60 + 90) % 360, fill=(255, 200, 170, int(200 * a)), width=10)
        earth(d, 900, 520, 90, a)
    pill(d, "A STORM BIGGER THAN EARTH", 1380, fade(t, T("bigger", "than", "earth") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(60, 30, 15, int(200 * a)))
        for j in range(14):
            ang = t * 0.8 + j * 0.45; r = 120 + j * 22
            d.arc([540 - r, 840 - r * 0.6, 540 + r, 840 + r * 0.6], math.degrees(ang) % 360, (math.degrees(ang) + 70) % 360, fill=(200, 205, 220, int(200 * a)), width=10)
    pill(d, "HYDROGEN TURNS INTO LIQUID METAL", 1380, fade(t, T("liquid") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 8, 4, int(220 * a)))
        for k in range(6): circ(d, 540 + 20 * math.sin(t * 2 + k), 840 + 20 * math.cos(t * 3 + k), 220 - k * 30, fill=(255, 150 + k * 15, 60 + k * 20, int(60 * a)))
    pill(d, "A FUZZY CORE?", 1380, fade(t, T("fuzzy") - 0.2, T("crushed") - 0.4))
    pill(d, "YOU'D BE CRUSHED FIRST", 1380, fade(t, T("crushed") - 0.4, DUR + 1), (239, 68, 68))
