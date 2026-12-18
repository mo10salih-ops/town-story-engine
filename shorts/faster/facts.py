# The Faster You Go, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "SPEED"
FMT = lambda v: "{:,} km/h".format(int(round(v)))
STOPS = [(T("one", "hundred", "ten"), 110), (T("three", "hundred", "eighty"), 389), (T("one", "thousand", "two"), 1235),
         (T("twenty", "eight"), 28000), (T("one", "hundred", "seven"), 107000), (T("six", "hundred", "ninety"), 692000), (T("one", "billion"), 1.079e9)]
BG0, BG1 = ((30, 50, 100), (10, 15, 40)), ((40, 0, 60), (0, 0, 0))
DOTS, RISE, STREAK, RAYS, SURFACE, PING, PITCH = (200, 220, 255), 1, 45, False, False, False, 1.05
YELLOW = {"cheetah", "seconds", "falcon", "fastest", "sound", "sonic", "boom", "space", "station", "ninety", "earth", "sun",
          "parker", "probe", "light", "time", "thousand", "hundred", "billion", "kilometers"}
RED = {"weirder", "older", "nothing", "faster", "feel", "slow"}
SFX = [[T("sonic"), "thud", 1.0], [T("nothing"), "ui_glitch", 0.5]]

def cheetah(d, cx, cy, s, a, t):
    c, sp = (226, 176, 90, int(255 * a)), (60, 40, 20, int(255 * a)); ph = t * 12
    for k, x in enumerate((-120, -80, 90, 130)):                   # legs stretching and gathering
        sw = math.sin(ph + k * 1.6) * 60
        d.line([(cx + x * s, cy + 20 * s), (cx + (x + sw) * s, cy + 140 * s)], fill=c, width=int(20 * s))
    d.ellipse([cx - 180 * s, cy - 55 * s, cx + 170 * s, cy + 55 * s], fill=c)
    circ(d, cx + 200 * s, cy - 40 * s, 55 * s, fill=c)
    d.line([(cx - 170 * s, cy - 10 * s), (cx - 300 * s, cy - 60 * s + math.sin(ph) * 15)], fill=c, width=int(16 * s))
    for k in range(10): circ(d, cx + (-150 + k * 32) * s, cy + (-20 + (k % 3) * 18) * s, 8 * s, fill=sp)
    circ(d, cx + 220 * s, cy - 50 * s, 8 * s, fill=(20, 20, 20, int(255 * a)))

def facts(d, t):
    a = fade(t, T("cheetah") - 0.3, T("three", "hundred", "eighty") - 0.2)
    if a: cheetah(d, W / 2 + math.sin(t) * 40, 820, 1.4, a, t)
    pill(d, "0 TO 100 IN 3 SECONDS", 1180, fade(t, T("zero") - 0.1, T("three", "hundred", "eighty") - 0.2))
    a = fade(t, T("falcon") - 0.3, T("one", "thousand", "two") - 0.2)
    if a:
        y = 700 + math.sin(t * 2) * 60; c = (130, 120, 112, int(255 * a))
        d.polygon([(W / 2, y + 204), (W / 2 - 68, y - 68), (W / 2, y - 187), (W / 2 + 68, y - 68)], fill=c)
        d.polygon([(W / 2 - 51, y - 51), (W / 2 - 272, y - 272), (W / 2 - 17, y + 51)], fill=c)
        d.polygon([(W / 2 + 51, y - 51), (W / 2 + 272, y - 272), (W / 2 + 17, y + 51)], fill=c)
        circ(d, W / 2, y + 153, 50, fill=(250, 230, 180, int(255 * a)))
    pill(d, "FASTEST ANIMAL ALIVE", 1180, fade(t, T("fastest") - 0.1, T("one", "thousand", "two") - 0.2))
    a = fade(t, T("speed", "of", "sound") - 0.3, T("twenty", "eight") - 0.2)
    if a:
        cx, cy, c = W / 2 + 60, 820, (200, 205, 215, int(255 * a))
        if t > T("sonic") - 0.2:
            k = ease((t - T("sonic") + 0.2) / 0.4)
            d.polygon([(cx + 120, cy), (cx - 260, cy - 230 * k), (cx - 260, cy + 230 * k)], fill=(255, 255, 255, int(120 * a)))
            circ(d, cx + 120, cy, 60 + (t - T("sonic")) * 600, outline=(255, 255, 255, int(200 * a * max(0, 1 - (t - T("sonic")) / 0.8))), width=10)
        d.polygon([(cx - 220, cy - 20), (cx + 200, cy - 14), (cx + 260, cy), (cx + 200, cy + 14), (cx - 220, cy + 20)], fill=c)
        d.polygon([(cx - 20, cy - 10), (cx - 140, cy - 150), (cx - 90, cy - 10)], fill=c)
        d.polygon([(cx - 20, cy + 10), (cx - 140, cy + 150), (cx - 90, cy + 10)], fill=c)
        d.polygon([(cx - 200, cy - 15), (cx - 250, cy - 80), (cx - 220, cy - 15)], fill=c)
    pill(d, "SONIC BOOM", 1180, fade(t, T("sonic") - 0.1, T("twenty", "eight") - 0.2), (239, 68, 68), 80)
    a = fade(t, T("space", "station") - 0.3, T("one", "hundred", "seven") - 0.2)
    if a:
        earth(d, W / 2, 1750, 750, a)
        ang = (t - T("space", "station")) * 0.5
        iss(d, W / 2 + math.sin(ang) * 300, 760 + (1 - math.cos(ang)) * 60, 1.2, a)
    pill(d, "AROUND EARTH IN 90 MINUTES", 1180, fade(t, T("ninety") - 0.1, T("one", "hundred", "seven") - 0.2))
    a = fade(t, T("earth", "flies") - 0.4, T("six", "hundred", "ninety") - 0.2)
    if a:
        glow(d, 120, 820, 200, (255, 200, 80), a); circ(d, 120, 820, 170, fill=(255, 214, 90, int(255 * a)))
        d.arc([120 - 640, 820 - 640, 120 + 640, 820 + 640], -45, 45, fill=(255, 255, 255, int(90 * a)), width=4)
        ang = -0.5 + ((t - T("earth", "flies")) * 0.15) % 1.0
        earth(d, 120 + 640 * math.cos(ang), 820 + 640 * math.sin(ang), 70, a)
    pill(d, "YOU'RE MOVING THIS FAST", 1180, fade(t, T("right", "now") - 0.1, T("six", "hundred", "ninety") - 0.2), (239, 68, 68))
    a = fade(t, T("parker") - 0.3, T("one", "billion") - 0.2)
    if a:
        glow(d, 40, 600, 260, (255, 180, 60), a); circ(d, 40, 600, 220, fill=(255, 210, 90, int(255 * a)))
        cx, cy = W / 2 + 120 + math.sin(t) * 20, 860
        d.rectangle([cx - 20, cy - 70, cx + 120, cy + 70], fill=(150, 150, 160, int(255 * a)))
        d.ellipse([cx - 60, cy - 150, cx - 10, cy + 150], fill=(240, 240, 235, int(255 * a)))
        d.line([(cx + 120, cy), (cx + 220, cy)], fill=(200, 200, 210, int(255 * a)), width=6)
    pill(d, "FASTEST THING EVER BUILT", 1180, fade(t, T("fastest", n=1) - 0.1, T("one", "billion") - 0.2))
    a = fade(t, T("one", "billion") - 0.3, T("nothing") - 0.2)
    if a:
        for k in range(12):
            y = 600 + k * 40; off = ((t * 3000) + k * 377) % 2200 - 600
            d.line([(off, y), (off + 500, y)], fill=(255, 255, 255, int(200 * a)), width=8)
        if t > T("time") - 0.3:
            spd = max(0.15, 1 - (t - T("time")) * 0.5)
            ang = (t * 6 * spd)
            circ(d, W / 2, 1000, 130, fill=(10, 10, 30, int(230 * a)), outline=(255, 255, 255, int(255 * a)), width=10)
            d.line([(W / 2, 1000), (W / 2 + 100 * math.sin(ang), 1000 - 100 * math.cos(ang))], fill=(255, 255, 255, int(255 * a)), width=10)
    pill(d, "TIME SLOWS DOWN", 1260, fade(t, T("slow") - 0.1, T("older") - 0.3))
    pill(d, "THEY'D BE OLDER THAN YOU", 1260, fade(t, T("older") - 0.2, T("nothing") - 0.2), (239, 68, 68))
    a = fade(t, T("nothing") - 0.3, DUR + 1)
    if a:
        for k in range(12):
            y = 600 + k * 40; off = ((t * 3000) + k * 377) % 2200 - 600
            d.line([(off, y), (off + 500, y)], fill=(255, 255, 255, int(200 * a)), width=8)
    pill(d, "NOTHING IS FASTER", 1180, fade(t, T("nothing") - 0.1, T("as", "far") - 0.1), (239, 68, 68), 80)
    pill(d, "...AS FAR AS WE KNOW", 1180, fade(t, T("as", "far") - 0.1, DUR + 1), (239, 68, 68), 80)
