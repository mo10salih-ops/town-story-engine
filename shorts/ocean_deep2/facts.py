# The Deeper You Go, The Creepier The Ocean Gets: part 2. Runs inside shorts/make_short.py.
STOPS = [(T("six", "hundred"), 600), (T("one", "thousand"), 1000), (T("three", "thousand"), 2992),
         (T("three", "thousand", "eight"), 3800), (T("eight", "thousand"), 8336), (T("eleven", "thousand"), 10935)]
YELLOW = {"deeper", "weirder", "barreleye", "see-through", "nose", "eyes", "head", "anglerfish", "light", "whale", "three",
          "hours", "titanic", "bacteria", "deepest", "snailfish", "bottom", "space", "robot", "thousand", "hundred", "six", "eight", "eleven"}
RED = {"eaten", "forever", "fuse", "nothing", "plastic", "bag", "scariest", "us"}
SFX = [[T("light") - 0.1, "sparkle", 0.4], [T("eaten"), "thud", 0.9], [T("bag"), "thud", 0.8], [T("us") , "ui_glitch", 0.5]]

def barreleye(d, cx, cy, s, a, t):
    body = (58, 44, 40, int(255 * a))
    poly(d, [(-215, -5), (-160, -40), (120, -50), (200, -30), (240, 0), (200, 30), (120, 50), (-160, 45), (-215, 20)], cx, cy, s, body)
    poly(d, [(230, 0), (300, -45), (285, 0), (300, 45)], cx, cy, s, body)
    d.chord([cx - 200 * s, cy - 150 * s, cx + 10 * s, cy + 60 * s], 180, 360, fill=(170, 230, 255, int(70 * a)), outline=(210, 245, 255, int(200 * a)), width=4)
    for ex in (-130, -70):                                         # the real eyes: green tubes inside the head
        d.ellipse([cx + (ex - 18) * s, cy - 115 * s, cx + (ex + 18) * s, cy - 50 * s], fill=(80, 255, 120, int(235 * a)))
    for nx in (-170, -150):                                        # the "eyes" on its face: nostrils
        circ(d, cx + nx * s, cy - 8 * s, 9 * s, fill=(20, 16, 14, int(255 * a)))

def angler(d, cx, cy, s, a, ab, t):
    """a: the lure, ab: the body (it appears after the light)"""
    lx, ly = cx + 160 * s + math.sin(t * 1.5) * 8, cy - 200 * s
    if ab:
        body = (36, 30, 34, int(255 * ab))
        d.ellipse([cx - 170 * s, cy - 130 * s, cx + 150 * s, cy + 130 * s], fill=body)
        poly(d, [(-160, 0), (-280, -80), (-250, 0), (-280, 80)], cx, cy, s, body)
        d.polygon([(cx + 40 * s, cy + 10 * s), (cx + 170 * s, cy - 30 * s), (cx + 170 * s, cy + 70 * s)], fill=(8, 6, 8, int(255 * ab)))
        for k in range(5):                                         # teeth
            x = cx + (70 + k * 22) * s
            d.polygon([(x, cy - 2 * s), (x + 9 * s, cy + 30 * s), (x + 18 * s, cy - 6 * s)], fill=(235, 235, 220, int(255 * ab)))
        circ(d, cx + 60 * s, cy - 50 * s, 14 * s, fill=(240, 240, 200, int(255 * ab)))
        d.line([(cx + 40 * s, cy - 110 * s), (cx + 120 * s, cy - 220 * s), (lx, ly)], fill=(60, 50, 56, int(255 * ab)), width=int(8 * s))
    if a:
        g = 0.75 + 0.25 * math.sin(t * 4)
        circ(d, lx, ly, 70 * s, fill=(180, 255, 200, int(40 * a * g)))
        circ(d, lx, ly, 22 * s, fill=(220, 255, 170, int(255 * a)))

def whale(d, cx, cy, s, a, t):
    col = (92, 100, 112, int(255 * a)); sw = math.sin(t * 2) * 20
    poly(d, [(-260, 0), (-150, -40), (60, -55), (200, -38), (260, -5), (250, 20), (190, 40), (0, 50), (-180, 25)], cx, cy, s, col)
    poly(d, [(-250, 0), (-330, -60 + sw), (-300, 0), (-330, 60 + sw)], cx, cy, s, col)
    poly(d, [(60, 40), (20, 100), (110, 45)], cx, cy, s, col)
    circ(d, cx + 200 * s, cy - 10 * s, 6 * s, fill=(20, 20, 24, int(255 * a)))

def titanic(d, cx, cy, s, a, t):
    rust = (120, 66, 40, int(255 * a))
    poly(d, [(-330, -40), (330, -60), (300, 60), (-300, 60)], cx, cy, s, rust)
    poly(d, [(-300, -42), (300, -60), (300, -48), (-300, -30)], cx, cy, s, (60, 34, 24, int(255 * a)))
    for k in range(4):
        x = -180 + k * 110
        poly(d, [(x, -45 - k * 2), (x + 45, -48 - k * 2), (x + 50, -170), (x + 5, -168)], cx, cy, s, (140, 80, 44, int(255 * a)))
    for k in range(14):                                            # rusticles dripping off the hull
        x = -280 + k * 42
        d.line([(cx + x * s, cy + 55 * s), (cx + x * s, cy + (80 + (k * 37 % 50)) * s)], fill=(190, 90, 40, int(220 * a)), width=int(7 * s))

def snailfish(d, cx, cy, s, a, t):
    col = (255, 210, 220, int(150 * a)); w = math.sin(t * 5) * 10
    d.ellipse([cx - 60 * s, cy - 55 * s, cx + 70 * s, cy + 55 * s], fill=col)
    poly(d, [(-40, -40), (-200, -10 + w), (-240, w), (-200, 12 + w), (-40, 40)], cx, cy, s, col)
    circ(d, cx + 40 * s, cy - 15 * s, 9 * s, fill=(30, 30, 40, int(220 * a)))

def bag(d, cx, cy, s, a, t):
    c = (235, 240, 245, int(200 * a)); w = math.sin(t * 1.3) * 18
    poly(d, [(-110, -100), (-60, -100), (-55, -60), (55, -60), (60, -100), (110, -100), (130 + w * 0.3, 140), (-130 + w * 0.3, 150)], cx, cy, s, c)
    d.arc([cx - 95 * s, cy - 170 * s, cx - 20 * s, cy - 60 * s], 180, 360, fill=c, width=int(14 * s))
    d.arc([cx + 20 * s, cy - 170 * s, cx + 95 * s, cy - 60 * s], 180, 360, fill=c, width=int(14 * s))

def facts(d, t):
    pill(d, "PART 2", 1160, fade(t, 0.1, T("six", "hundred") - 0.2), (239, 68, 68), 90)
    a = fade(t, T("barreleye") - 0.3, T("one", "thousand") - 0.2)
    if a:
        barreleye(d, 640 - (t - T("barreleye")) * 20, 860, 1.5, a, t)
        if T("nose") - 0.1 < t < T("real"):
            circ(d, 640 - (t - T("barreleye")) * 20 - 240, 848, 60, outline=(250, 204, 21, 255), width=8)
        if t > T("real") - 0.1:
            circ(d, 640 - (t - T("barreleye")) * 20 - 150, 730, 95, outline=(80, 255, 120, 255), width=8)
    pill(d, "THAT'S ITS NOSE", 1180, fade(t, T("nose") - 0.1, T("real")))
    pill(d, "REAL EYES: INSIDE ITS HEAD", 1180, fade(t, T("real") - 0.1, T("one", "thousand") - 0.2), (80, 255, 120))
    a = fade(t, T("tiny") - 0.2, T("three", "thousand") - 0.2)
    if a:
        ab = a * ease((t - T("anglerfish") + 0.3) / 0.5)
        lunge = ease((t - T("eaten") + 0.2) / 0.2) * (1 - ease((t - T("eaten") - 0.4) / 0.6))
        angler(d, 470 + lunge * 120, 880, 1.6, a, ab, t)
        fa = 1 - ease((t - T("eaten")) / 0.15)                     # a small fish swims to the light and vanishes
        if t > T("anything") - 0.3 and fa > 0:
            fish(d, 1000 - min(1, (t - T("anything") + 0.3) / 1.8) * 280, 560, 1.2, a * fa)
        if t > T("males") - 0.2:                                   # the tiny male swims in and melts into her
            k = ease((t - T("males") + 0.2) / 1.0); m = 1 - ease((t - T("fuse")) / 1.6)
            fish(d, 1000 - k * 390, 1150 - k * 40, 0.8, a * max(0.15, m), (120, 110, 116))
    pill(d, "EATEN.", 1300, fade(t, T("eaten") - 0.1, T("males") - 0.2), (239, 68, 68), 80)
    pill(d, "FOREVER.", 1300, fade(t, T("forever") - 0.1, T("three", "thousand") - 0.2), (239, 68, 68), 80)
    a = fade(t, T("whale") - 0.4, T("three", "thousand", "eight") - 0.2)
    if a: whale(d, 200 + (t - T("whale")) * 70, 700 + (t - T("whale")) * 60, 1.4, a, t)
    pill(d, "3+ HOURS WITHOUT AIR", 1180, fade(t, T("breath") - 0.1, T("three", "thousand", "eight") - 0.2))
    a = fade(t, T("titanic") - 0.4, T("eight", "thousand") - 0.2)
    if a:
        gone = 1 - 0.75 * ease((t - T("nothing")) / 1.0)
        d.polygon([(0, 1060), (W, 1020), (W, H), (0, H)], fill=(20, 18, 16, int(255 * a)))
        titanic(d, W / 2, 960, 1.45, a * gone, t)
        pill(d, "TITANIC · 1912", 560, a, (200, 230, 255), 60)
    pill(d, "EATEN BY BACTERIA", 1250, fade(t, T("bacteria"), T("nothing") - 0.1), (239, 68, 68))
    a = fade(t, T("deepest") - 0.3, T("eleven", "thousand") - 0.2)
    if a: snailfish(d, 380 + (t - T("deepest")) * 40, 860, 1.7, a, t)
    pill(d, "DEEPEST FISH EVER FILMED", 1180, fade(t, T("deepest") - 0.1, T("eleven", "thousand") - 0.2))
    a = fade(t, T("eleven", "thousand") - 0.2, DUR + 1)
    if a: d.polygon([(0, 1180), (400, 1150), (W, 1170), (W, H), (0, H)], fill=(14, 14, 16, int(255 * a)))
    pill(d, "MORE PEOPLE IN SPACE THAN HERE", 700, fade(t, T("space") - 0.2, T("robot") - 0.2), (200, 230, 255))
    a = fade(t, T("plastic") - 0.2, DUR + 1)
    if a: bag(d, W / 2, 880 + math.sin(t * 1.1) * 14, 1.6, a, t)
    pill(d, "IT'S US.", 1300, fade(t, T("us") - 0.05, DUR + 1), (239, 68, 68), 96)
