# The Stronger The Earthquake, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "MAGNITUDE"
START = 0.0
FMT = lambda v: "%.1f" % v
STOPS = [(T("magnitude", "two"), 2), (T("magnitude", "five"), 5), (T("seven", "point", "nine"), 7.9), (T("nine", "point", "one"), 9.1), (T("nine", "point", "five"), 9.5), (T("around", "ten"), 10)]
BG0, BG1 = ((140, 110, 85), (75, 55, 40)), ((26, 10, 4), (6, 2, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 215, 190), 0, False, False, False, 0.8
YELLOW = {"san", "francisco", "japan", "axis", "chile", "tsunami", "pacific", "asteroid", "fires", "shelves", "thirty"}
RED = {"scarier", "strongest", "harder"}
SFX = [[T("san") - 0.1, "thud", 0.8], [T("strongest") - 0.1, "thud", 1.0], [T("asteroid") - 0.1, "thud", 1.0]]

def facts(d, t):
    sh = (counter(t) / 10) ** 3 * 18                            # the shaking gets wilder with the magnitude
    ox, oy = math.sin(t * 47) * sh, math.cos(t * 39) * sh * 0.6
    a = seg(-1, t)
    if a: emo("🌋", 540 + ox, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    if 0 <= t:                                                   # seismograph line across the bottom
        pts = [(x, 1250 + math.sin(x / 9 + t * 30) * sh * 3 * (0.5 + 0.5 * math.sin(x / 60 + t * 3))) for x in range(0, W + 1, 6)]
        d.line(pts, fill=(255, 90, 70, 220), width=5)
    a = seg(0, t)
    if a: emo("🏠", 540, 860, 420, a)
    pill(d, "YOU'D NEVER FEEL IT", 1380, fade(t, T("never", "feel") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        d.rectangle([280, 560, 800, 600], fill=(130, 90, 60, int(255 * a)))
        emo("🖼", 420 + ox, 480, 150, a, rot=8 * math.sin(t * 9)); emo("🏺", 680, 520 + (ease((t - T("knock")) / 0.5) * 600 if t > T("knock") else 0), 110, a)
    pill(d, "EACH STEP = 32x MORE ENERGY", 1380, fade(t, T("thirty", "two") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        for j in range(8):
            h = 200 + (j * 67) % 260; x = 40 + j * 130
            d.rectangle([x + ox, 1200 - h, x + 110 + ox, 1200], fill=(70, 60, 70, int(255 * a)))
            if t > T("fires") - 0.4: emo("🔥", x + 55 + ox, 1200 - h - 40, 110 + 20 * math.sin(t * 8 + j), a)
    pill(d, "FIRES BURNED FOR 3 DAYS", 1380, fade(t, T("fires") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        earth(d, 540 + ox, 860, 300, a)
        tilt = 10 * ease((t - T("axis")) / 0.8) if t > T("axis") else 0
        d.line([(540 - 380 * math.sin(math.radians(tilt)), 860 - 380 * math.cos(math.radians(tilt))), (540 + 380 * math.sin(math.radians(tilt)), 860 + 380 * math.cos(math.radians(tilt)))], fill=(255, 255, 255, int(200 * a)), width=6)
    pill(d, "IT SHIFTED EARTH'S AXIS", 1380, fade(t, T("axis") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([0, 900, W, 1340], fill=(30, 90, 170, int(220 * a)))
        k = ease((t - T("tsunami")) / 4) if t > T("tsunami") else 0
        x = 80 + 860 * k
        d.polygon([(x - 140, 900), (x, 760), (x + 40, 900)], fill=(40, 110, 200, int(255 * a)))
        emo("🗾", 950, 820, 160, a)
    pill(d, "STRONGEST EVER RECORDED", 1380, fade(t, T("strongest") - 0.2, T("tsunami") - 0.2), (239, 68, 68))
    pill(d, "THE TSUNAMI CROSSED THE PACIFIC", 1380, fade(t, T("tsunami") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        earth(d, 540 + ox * 2, 900 + oy * 2, 300, a)
        glow(d, 640, 760, 60, (255, 180, 60), a); circ(d, 640, 760, 30, fill=(255, 200, 80, int(255 * a)))
        for r in (120, 220, 320):
            rr = r + ((t * 200) % 100); d.ellipse([540 - rr, 900 - rr, 540 + rr, 900 + rr], outline=(255, 200, 120, int(120 * a)), width=6)
    pill(d, "HARDER THAN ANY QUAKE IN HISTORY", 1380, fade(t, T("harder") - 0.2, DUR + 1), (239, 68, 68))
