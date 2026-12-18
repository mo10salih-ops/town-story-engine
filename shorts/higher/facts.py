# The Higher You Go, The Deadlier It Gets. Runs inside shorts/make_short.py.
LABEL = "ALTITUDE"
def FMT(v):
    if v < 1e5: return "{:,} m".format(int(round(v)))
    if v < 1e12: return "{:,} km".format(int(round(v / 1000)))
    return "%.0f billion km" % (v / 1e12)
STOPS = [(T("eight", "thousand"), 8000), (T("eleven", "thousand"), 11000), (T("nineteen", "thousand"), 19000), (T("forty", "one"), 41419),
         (T("one", "hundred", "kilometers"), 1e5), (T("four", "hundred", "kilometers"), 4e5), (T("six", "billion"), 6e12)]
BG0, BG1 = ((70, 140, 225), (165, 210, 245)), ((0, 0, 6), (4, 4, 18))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), -1, False, False, False, 1.0
YELLOW = {"death", "zone", "planes", "minus", "fifty", "boil", "jumped", "sound", "space", "station", "gravity", "ninety",
          "falling", "voyager", "photo", "pixel", "dot", "thousand", "kilometers", "meters"}
RED = {"deadlier", "shut", "down", "everyone"}
SFX = [[T("faster"), "thud", 0.9], [T("everyone"), "ding", 0.4]]

def facts(d, t):
    a = fade(t, -1, T("eight", "thousand") - 0.1)
    if a:
        y = 1100 + 900 * ease(t / 3)
        d.polygon([(0, y), (W, y - 60), (W, H), (0, H)], fill=(70, 160, 80, int(255 * a)))
        for k in range(4):
            cx, cy = 150 + k * 260, 500 + k * 120 + t * 260
            for dx, r in ((-70, 60), (0, 85), (70, 60)): circ(d, cx + dx, cy, r, fill=(255, 255, 255, int(220 * a)))
    a = fade(t, T("eight", "thousand") - 0.3, T("eleven", "thousand") - 0.2)
    if a:
        d.polygon([(40, 1250), (520, 560), (1040, 1250)], fill=(110, 115, 130, int(255 * a)))
        d.polygon([(400, 730), (520, 560), (640, 730), (570, 700), (520, 760), (470, 700)], fill=(250, 252, 255, int(255 * a)))
        circ(d, 545, 600, 12, fill=(239, 68, 68, int(255 * a)))
    pill(d, "THE DEATH ZONE", 1180, fade(t, T("death") - 0.1, T("shut") - 0.2), (239, 68, 68), 80)
    pill(d, "YOUR BODY SHUTS DOWN", 1180, fade(t, T("shut") - 0.1, T("eleven", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("planes") - 0.3, T("nineteen", "thousand") - 0.2)
    if a:
        cx, cy, c = W / 2 + math.sin(t) * 20, 820, (240, 242, 248, int(255 * a))
        d.rounded_rectangle([cx - 380, cy - 45, cx + 360, cy + 45], radius=45, fill=c)
        d.polygon([(cx - 330, cy - 40), (cx - 400, cy - 180), (cx - 300, cy - 180), (cx - 230, cy - 40)], fill=c)
        d.polygon([(cx - 60, cy + 20), (cx - 200, cy + 200), (cx - 110, cy + 200), (cx + 60, cy + 20)], fill=(210, 215, 225, int(255 * a)))
        for k in range(9): circ(d, cx - 220 + k * 60, cy - 10, 11, fill=(60, 90, 140, int(255 * a)))
    pill(d, "-50 °C OUTSIDE", 1180, fade(t, T("minus") - 0.1, T("nineteen", "thousand") - 0.2), (120, 200, 255), 80)
    a = fade(t, T("nineteen", "thousand") - 0.3, T("forty", "one") - 0.2)
    if a:
        d.polygon([(W / 2 - 170, 560), (W / 2 + 170, 560), (W / 2 + 130, 1060), (W / 2 - 130, 1060)], fill=(200, 230, 255, int(90 * a)), outline=(255, 255, 255, int(220 * a)))
        d.polygon([(W / 2 - 158, 700), (W / 2 + 158, 700), (W / 2 + 130, 1060), (W / 2 - 130, 1060)], fill=(80, 160, 255, int(170 * a)))
        rs2 = np.random.RandomState(1)
        for _ in range(26):
            x, sp, r = W / 2 + rs2.uniform(-110, 110), rs2.uniform(150, 400), rs2.uniform(8, 22)
            y = 1040 - ((t * sp + rs2.uniform(0, 340)) % 340)
            circ(d, x, y, r, outline=(255, 255, 255, int(220 * a)), width=4)
    pill(d, "YOUR SPIT WOULD BOIL", 1180, fade(t, T("boil") - 0.1, T("forty", "one") - 0.2), (239, 68, 68))
    a = fade(t, T("forty", "one") - 0.3, T("one", "hundred", "kilometers") - 0.2)
    if a:
        cx, cy, c = W / 2 + math.sin(t * 3) * 15, 800, (255, 150, 40, int(255 * a))
        circ(d, cx, cy - 110, 45, fill=(240, 240, 245, int(255 * a)))
        d.line([(cx, cy - 70), (cx, cy + 90)], fill=c, width=34)
        for dx, dy in ((-130, -150), (130, -150), (-110, 220), (110, 220)):
            d.line([(cx, cy + (90 if dy > 0 else -30)), (cx + dx, cy + dy)], fill=c, width=24)
        for k in range(10):
            x = 260 + k * 60
            d.line([(x, cy + 300 + (k % 3) * 40), (x, cy + 520 + (k % 3) * 40)], fill=(255, 255, 255, int(160 * a)), width=4)
        if t > T("faster") - 0.1:
            circ(d, cx, cy, 120 + (t - T("faster")) * 700, outline=(255, 255, 255, int(220 * a * max(0, 1 - (t - T("faster")) / 0.8))), width=10)
    pill(d, "FASTER THAN SOUND", 1180, fade(t, T("faster") - 0.1, T("one", "hundred", "kilometers") - 0.2))
    a = fade(t, T("one", "hundred", "kilometers") - 0.3, T("voyager") - 0.2)
    if a:
        earth(d, W / 2, 2700, 1700, a)
        if t < T("four", "hundred", "kilometers"):
            for x in range(0, W, 80): d.line([(x, 820), (x + 44, 820)], fill=(250, 204, 21, int(255 * a)), width=8)
    pill(d, "SPACE STARTS HERE", 740, fade(t, T("officially") - 0.2, T("four", "hundred", "kilometers") - 0.2), (250, 204, 21), 72)
    a = fade(t, T("station") - 0.3, T("voyager") - 0.2)
    if a: iss(d, W / 2 + math.sin(t * 0.5) * 60, 700, 1.4, a)
    pill(d, "STILL 90% GRAVITY", 1180, fade(t, T("gravity") - 0.1, T("float") - 0.1))
    pill(d, "THEY'RE FALLING. ALWAYS.", 1180, fade(t, T("falling") - 0.2, T("voyager") - 0.2), (239, 68, 68))
    a = fade(t, T("voyager") - 0.3, DUR + 1)
    if a:
        for k, x in enumerate((140, 420, 700)):
            d.polygon([(x, 380), (x + 140, 380), (x + 260, 1300), (x + 120, 1300)], fill=(200, 150, 110, int(45 * a)))
        circ(d, 545, 860, 4, fill=(140, 190, 255, int(255 * a)))
        if t > T("pixel") - 0.3: circ(d, 545, 860, 50, outline=(250, 204, 21, int(255 * a)), width=5)
    pill(d, "EARTH: LESS THAN 1 PIXEL", 1180, fade(t, T("pixel") - 0.1, T("everyone") - 0.2))
    pill(d, "EVERYONE YOU'VE EVER KNOWN", 1180, fade(t, T("everyone") - 0.1, DUR + 1), (250, 204, 21))
