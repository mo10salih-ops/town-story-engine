# The Deeper You Dig, The Weirder Earth Gets. Runs inside shorts/make_short.py.
LABEL = "DEPTH"
FMT = lambda v: "{:,} m".format(int(round(v))) if v < 1e5 else "{:,} km".format(int(round(v / 1000)))
STOPS = [(T("two", "and", "a", "half"), 2500), (T("four", "kilometers"), 4000), (T("twelve", "kilometers"), 12262), (T("thirty", "five"), 35000),
         (T("five", "hundred"), 5e5), (T("two", "thousand", "nine"), 2.9e6), (T("six", "thousand", "three"), 6.371e6)]
BG0, BG1 = ((110, 78, 48), (62, 40, 24)), ((230, 120, 30), (130, 25, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (235, 205, 160), 1, False, False, False, 0.8
YELLOW = {"life", "bacteria", "underground", "mine", "ice", "kola", "superdeep", "borehole", "deepest", "twenty", "years",
          "dinner", "plate", "crust", "water", "oceans", "metal", "magnetic", "center", "sun", "kilometers", "thousand"}
RED = {"weirder", "hot", "screams", "fake", "flows", "zero", "point"}
SFX = [[T("fake"), "thud", 0.8], [T("percent"), "ui_glitch", 0.5]]

def facts(d, t):
    a = fade(t, -1, T("two", "and", "a", "half") - 0.1)
    if a:
        y = 700 - 900 * ease(t / 2.5)
        d.rectangle([0, y - 80, W, y], fill=(80, 170, 80, int(255 * a)))
        for k, c in enumerate(((130, 90, 55), (115, 80, 50), (100, 68, 42))):
            d.rectangle([0, y + k * 260, W, y + (k + 1) * 260], fill=c + (int(255 * a),))
    a = fade(t, T("life") - 0.3, T("four", "kilometers") - 0.2)
    if a:
        for k in range(9):
            x, y = 200 + (k * 230) % 700, 600 + (k * 170) % 560
            glow(d, x, y, 30, (120, 255, 140), a, 2)
            d.rounded_rectangle([x - 34, y - 12, x + 34, y + 12], radius=12, fill=(140, 255, 150, int(240 * a)))
    pill(d, "LIFE, 2.5 KM DOWN", 1180, fade(t, T("life") - 0.1, T("bacteria") - 0.2))
    pill(d, "MOST BACTERIA: UNDERGROUND?", 1180, fade(t, T("bacteria") - 0.1, T("four", "kilometers") - 0.2))
    a = fade(t, T("mine") - 0.3, T("twelve", "kilometers") - 0.2)
    if a:
        d.rectangle([W / 2 - 70, 380, W / 2 + 70, 1300], fill=(30, 20, 14, int(255 * a)))
        for y in (620, 900, 1150): d.rectangle([W / 2 + 70, y - 40, W / 2 + 460, y + 40], fill=(30, 20, 14, int(255 * a)))
        cy = 420 + ((t - T("mine")) * 160) % 700
        d.rectangle([W / 2 - 55, cy, W / 2 + 55, cy + 110], outline=(250, 204, 21, int(255 * a)), width=8)
    pill(d, "THE ROCK: 60 °C", 1180, fade(t, T("rock") - 0.1, T("ice") - 0.2), (239, 68, 68))
    pill(d, "THEY PUMP DOWN ICE", 1180, fade(t, T("ice") - 0.1, T("twelve", "kilometers") - 0.2), (120, 200, 255))
    a = fade(t, T("kola") - 0.3, T("thirty", "five") - 0.2)
    if a:
        d.polygon([(W / 2 - 110, 560), (W / 2, 380), (W / 2 + 110, 560)], outline=(200, 200, 210, int(255 * a)), width=10)
        d.rectangle([W / 2 - 14, 560, W / 2 + 14, 1300], fill=(15, 10, 8, int(255 * a)))
        if t > T("dinner") - 0.3:
            circ(d, W / 2 + 260, 820, 110, fill=(245, 245, 240, int(255 * a)), outline=(200, 200, 200, int(255 * a)), width=8)
            circ(d, W / 2 + 260, 820, 70, outline=(210, 210, 210, int(255 * a)), width=4)
    pill(d, "DEEPEST HOLE EVER DUG", 1180, fade(t, T("deepest", n=1) - 0.1, T("twenty", "years") - 0.3))
    pill(d, "IT TOOK ~20 YEARS", 1180, fade(t, T("twenty", "years") - 0.2, T("dinner") - 0.3))
    pill(d, "ONLY 23 CM WIDE", 1180, fade(t, T("dinner") - 0.2, T("screams") - 0.3))
    a = fade(t, T("screams") - 0.3, T("thirty", "five") - 0.2)
    if a and t > T("fake") - 0.1:
        k = ease((t - T("fake") + 0.1) / 0.15)
        d.rounded_rectangle([W / 2 - 300, 720, W / 2 + 300, 920], radius=20, outline=(239, 68, 68, int(255 * a * k)), width=16)
        d.text((W / 2, 820), "FAKE", font=font(150 * (1.4 - 0.4 * k)), fill=(239, 68, 68, int(255 * a * k)), anchor="mm")
    a = fade(t, T("crust") - 0.3, T("five", "hundred") - 0.2)
    if a:
        d.rectangle([0, 560, W, 640], fill=(120, 85, 55, int(255 * a)))
        for k in range(6):
            pts = [(x, 720 + k * 90 + math.sin(x / 120 + t * 1.5 + k) * 22) for x in range(0, W + 40, 40)]
            d.line(pts, fill=(255, 120 - k * 10, 40, int(200 * a)), width=26)
    pill(d, "SOLID ROCK THAT FLOWS", 1300, fade(t, T("flows") - 0.1, T("five", "hundred") - 0.2), (239, 68, 68))
    a = fade(t, T("water") - 0.3, T("two", "thousand", "nine") - 0.2)
    if a:
        for k in range(7):
            x, y, r = 220 + (k * 190) % 680, 640 + (k * 140) % 420, 50 + (k % 3) * 20
            d.polygon([(x, y - r), (x + r * 0.7, y), (x, y + r), (x - r * 0.7, y)], fill=(70, 120, 255, int(230 * a)))
            circ(d, x + 10, y - r * 0.4, 6, fill=(255, 255, 255, int(200 * a * (0.5 + 0.5 * math.sin(t * 4 + k)))))
    pill(d, "MORE WATER THAN THE OCEANS?", 1180, fade(t, T("oceans") - 0.4, T("two", "thousand", "nine") - 0.2), (120, 200, 255))
    a = fade(t, T("liquid") - 0.3, T("six", "thousand", "three") - 0.2)
    if a:
        if t < T("magnetic") - 0.2:
            for k in range(5): circ(d, W / 2, 820, 80 + k * 60 + 10 * math.sin(t * 3 + k), outline=(255, 160 - k * 20, 40, int(230 * a)), width=24)
        else:
            for k, r in enumerate((180, 260, 340)):
                d.arc([W / 2 - r * 0.6 - 150, 820 - r, W / 2 - 150 + r * 0.6, 820 + r], 90, 270, fill=(120, 200, 255, int(200 * a)), width=6)
                d.arc([W / 2 + 150 - r * 0.6, 820 - r, W / 2 + 150 + r * 0.6, 820 + r], 270, 90, fill=(120, 200, 255, int(200 * a)), width=6)
            earth(d, W / 2, 820, 150, a)
    pill(d, "OUR SHIELD FROM THE SUN", 1180, fade(t, T("protects") - 0.1, T("six", "thousand", "three") - 0.2))
    a = fade(t, T("center") - 0.3, T("we've") - 0.2)
    if a: glow(d, W / 2, 820, 200, (255, 240, 180), a, 2.0); circ(d, W / 2, 820, 200, fill=(255, 245, 200, int(255 * a)))
    pill(d, "AS HOT AS THE SUN'S SURFACE", 1180, fade(t, T("sun", n=1) - 0.2, T("we've") - 0.2), (239, 68, 68))
    a = fade(t, T("we've") - 0.3, DUR + 1)
    if a:
        for r, c in ((380, (120, 85, 55)), (370, (220, 90, 30)), (200, (255, 170, 40)), (95, (255, 240, 180))):
            circ(d, W / 2, 860, r, fill=c + (int(255 * a),))
        d.line([(W / 2, 480), (W / 2, 482)], fill=(255, 255, 255, int(255 * a)), width=8)
        circ(d, W / 2, 481, 30, outline=(250, 204, 21, int(255 * a)), width=5)
    pill(d, "ONLY 0.2% OF THE WAY", 1340, fade(t, T("zero") - 0.1, DUR + 1), (239, 68, 68), 80)
