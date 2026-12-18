# The Heavier It Gets, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "WEIGHT"
def FMT(v):
    if v < 1000: return "{:,} kg".format(int(round(v)))
    if v < 1e18: return "{:,} tonnes".format(int(round(v / 1000)))
    return "{:,} trillion trillion kg".format(round(v / 1e24, 1) if v < 1e26 else int(round(v / 1e24, -3)))
START = 70.0
STOPS = [(T("six", "tonnes"), 6000), (T("one", "hundred", "fifty"), 1.5e5), (T("ten", "thousand", "tonnes"), 1.01e7), (T("six", "million"), 5.9e9),
         (T("six", "trillion"), 5.97e24), (T("three", "hundred", "thirty"), 1.989e30), (T("neutron"), 2.8e30), (T("collapses"), 6e30)]
BG0, BG1 = ((60, 70, 90), (25, 28, 40)), ((15, 0, 30), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 220, 255), 1, False, False, False, 0.85
YELLOW = {"elephant", "blue", "whale", "heart", "bumper", "car", "eiffel", "tower", "taller", "pyramid", "hand", "earth", "dust",
          "sun", "neutron", "star", "teaspoon", "billion", "tonnes", "million", "trillion"}
RED = {"weirder", "heaviest", "collapses", "black", "hole", "escape"}
SFX = [[T("teaspoon"), "thud", 0.8], [T("collapses"), "whoosh", 0.9]]

def facts(d, t):
    a = fade(t, -1, T("six", "tonnes") - 0.1)
    if a:
        c = (230, 230, 240, int(255 * a))
        d.rounded_rectangle([W / 2 - 260, 980, W / 2 + 260, 1040], radius=20, fill=c)
        d.rectangle([W / 2 - 30, 760, W / 2 + 30, 980], fill=c)
        circ(d, W / 2, 700, 150, fill=(40, 44, 60, int(255 * a)), outline=c, width=14)
        ang = -2.2 + 2.6 * ease(t / 2)
        d.line([(W / 2, 700), (W / 2 + 120 * math.sin(ang), 700 - 120 * math.cos(ang))], fill=(239, 68, 68, int(255 * a)), width=10)
    a = fade(t, T("elephant") - 0.3, T("one", "hundred", "fifty") - 0.2)
    if a:
        c = (130, 135, 145, int(255 * a)); cx, cy = W / 2 - 40, 820
        for x in (-170, -80, 70, 160): d.rectangle([cx + x - 34, cy + 80, cx + x + 34, cy + 280], fill=c)
        d.ellipse([cx - 260, cy - 150, cx + 220, cy + 170], fill=c)
        circ(d, cx + 230, cy - 80, 120, fill=c)
        d.ellipse([cx + 120, cy - 200, cx + 260, cy + 40], fill=(115, 120, 130, int(255 * a)))
        d.line([(cx + 330, cy - 40), (cx + 360, cy + 120), (cx + 330, cy + 260)], fill=c, width=46)
    pill(d, "HEAVIEST ON LAND", 1180, fade(t, T("heaviest") - 0.1, T("one", "hundred", "fifty") - 0.2))
    a = fade(t, T("blue", "whale") - 0.3, T("ten", "thousand", "tonnes") - 0.2)
    if a:
        c = (80, 110, 150, int(255 * a)); sw = math.sin(t * 1.5) * 20
        poly(d, [(-470, 0), (-300, -70), (100, -95), (380, -60), (480, 0), (380, 60), (100, 90), (-300, 60)], W / 2, 820, 1, c)
        poly(d, [(-460, 0), (-560, -90 + sw), (-520, 0), (-560, 90 + sw)], W / 2, 820, 1, c)
        circ(d, W / 2 + 330, 800, 9, fill=(20, 20, 30, int(255 * a)))
        if t > T("heart") - 0.2:
            bt = 1 + 0.1 * max(0, math.sin(t * 5))
            circ(d, W / 2 + 120, 830, 45 * bt, fill=(239, 68, 68, int(255 * a)))
    pill(d, "HEART = A BUMPER CAR", 1180, fade(t, T("bumper") - 0.2, T("heaviest", n=1) - 0.2), (239, 68, 68))
    pill(d, "HEAVIEST ANIMAL EVER?", 1180, fade(t, T("heaviest", n=1) - 0.1, T("ten", "thousand", "tonnes") - 0.2))
    a = fade(t, T("eiffel") - 0.3, T("six", "million") - 0.2)
    if a:
        g = 1 + 0.06 * ease((t - T("taller")) / 0.6); c = (160, 120, 90, int(255 * a)); top = 1150 - 700 * g
        d.polygon([(W / 2 - 260, 1150), (W / 2 - 30, top), (W / 2 + 30, top), (W / 2 + 260, 1150), (W / 2 + 180, 1150), (W / 2, top + 260), (W / 2 - 180, 1150)], fill=c)
        d.rectangle([W / 2 - 170, 1150 - 260 * g, W / 2 + 170, 1150 - 230 * g], fill=c)
        d.rectangle([W / 2 - 110, 1150 - 480 * g, W / 2 + 110, 1150 - 460 * g], fill=c)
    pill(d, "+15 CM TALLER IN SUMMER", 1250, fade(t, T("taller") - 0.2, T("six", "million") - 0.2))
    a = fade(t, T("great", "pyramid") - 0.3, T("six", "trillion") - 0.2)
    if a:
        d.polygon([(W / 2 - 400, 1000), (W / 2, 550), (W / 2 + 400, 1000)], fill=(222, 184, 120, int(255 * a)))
        d.polygon([(W / 2, 550), (W / 2 + 400, 1000), (W / 2 + 60, 1000)], fill=(186, 146, 88, int(255 * a)))
    pill(d, "BUILT BY HAND", 1180, fade(t, T("hand") - 0.2, T("six", "trillion") - 0.2))
    a = fade(t, T("planet", "earth") - 0.3, T("three", "hundred", "thirty") - 0.2)
    if a:
        earth(d, W / 2, 860, 260, a)
        if t > T("dust") - 0.5:
            rs2 = np.random.RandomState(3)
            for _ in range(30):
                ang, sp = rs2.uniform(0, 2 * math.pi), rs2.uniform(0.5, 1)
                r = 600 - ((t * 200 * sp + rs2.uniform(0, 340)) % 340)
                circ(d, W / 2 + math.cos(ang) * r, 860 + math.sin(ang) * r, 5, fill=(240, 220, 180, int(230 * a)))
    pill(d, "40,000 TONNES OF SPACE DUST A YEAR", 1250, fade(t, T("dust") - 0.2, T("three", "hundred", "thirty") - 0.2))
    a = fade(t, T("the", "sun") - 0.3, T("neutron") - 0.2)
    if a:
        glow(d, W / 2, 820, 330, (255, 190, 60), a, 1.4); circ(d, W / 2, 820, 330, fill=(255, 210, 80, int(255 * a)))
    pill(d, "99.8% OF OUR SOLAR SYSTEM", 1250, fade(t, T("almost") - 0.1, T("neutron") - 0.2))
    a = fade(t, T("neutron") - 0.3, T("collapses") - 0.2)
    if a:
        ang = t * 4
        for s in (1, -1):
            d.line([(W / 2, 820), (W / 2 + s * 600 * math.cos(ang), 820 + s * 600 * math.sin(ang))], fill=(150, 210, 255, int(150 * a)), width=26)
        glow(d, W / 2, 820, 110, (170, 210, 255), a, 2); circ(d, W / 2, 820, 110, fill=(230, 240, 255, int(255 * a)))
    pill(d, "ONLY 20 KM WIDE", 1180, fade(t, T("twenty") - 0.1, T("teaspoon") - 0.2))
    a = fade(t, T("teaspoon") - 0.2, T("collapses") - 0.2)
    if a:
        d.ellipse([W / 2 - 90, 1160, W / 2 + 30, 1240], fill=(210, 215, 225, int(255 * a)))
        d.line([(W / 2 + 20, 1200), (W / 2 + 260, 1150)], fill=(210, 215, 225, int(255 * a)), width=18)
        glow(d, W / 2 - 30, 1195, 26, (170, 210, 255), a, 2)
    pill(d, "1 TEASPOON = 1 BILLION TONNES", 1350, fade(t, T("teaspoon"), T("collapses") - 0.2), (239, 68, 68))
    a = fade(t, T("collapses") - 0.3, DUR + 1)
    if a:
        d.ellipse([W / 2 - 380, 820 - 90, W / 2 + 380, 820 + 90], outline=(255, 150, 40, int(255 * a)), width=34)
        glow(d, W / 2, 820, 170, (255, 120, 40), a)
        circ(d, W / 2, 820, 150, fill=(0, 0, 0, int(255 * a)))
        d.arc([W / 2 - 380, 820 - 90, W / 2 + 380, 820 + 90], 0, 180, fill=(255, 200, 90, int(255 * a)), width=34)
    pill(d, "NOT EVEN LIGHT ESCAPES", 1180, fade(t, T("light") - 0.2, DUR + 1), (239, 68, 68))
