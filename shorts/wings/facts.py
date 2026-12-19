# The Bigger The Wings, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "WINGSPAN"
START = 0.1
FMT = lambda v: "%.1f M" % v
STOPS = [(T("two", "meters"), 2), (T("three", "point", "three"), 3.3), (T("three", "and", "a", "half"), 3.5), (T("six", "meters"), 6), (T("eleven", "meters"), 11)]
BG0, BG1 = ((120, 170, 220), (70, 120, 180)), ((40, 30, 50), (12, 8, 16))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 0.95
YELLOW = {"eagle", "rabbit", "condor", "albatross", "argentavis", "quetzalcoatlus", "giraffe", "dinosaurs", "flapping", "world"}
RED = {"scarier", "swallowing", "hunted"}
SFX = [[T("swallowing") - 0.1, "thud", 0.8]]

def span(d, v, ppm, a, y=1220):
    w = v * ppm; d.line([(540 - w / 2, y), (540 + w / 2, y)], fill=(255, 255, 255, int(230 * a)), width=6)
    for x in (540 - w / 2, 540 + w / 2): d.line([(x, y - 22), (x, y + 22)], fill=(255, 255, 255, int(230 * a)), width=6)

def ptero(d, x, y, s, a, t):
    flap = 40 * math.sin(t * 2)
    c = (110, 80, 70, int(255 * a))
    for k in (-1, 1): d.polygon([(x, y - 10 * s), (x + k * 440 * s, y - 60 * s - flap * s), (x + k * 280 * s, y + 90 * s), (x + k * 70 * s, y + 70 * s)], fill=c)
    d.polygon([(x - 30 * s, y - 20 * s), (x + 30 * s, y - 20 * s), (x + 20 * s, y + 70 * s), (x - 20 * s, y + 70 * s)], fill=c)
    d.polygon([(x + 10 * s, y - 40 * s), (x + 210 * s, y - 10 * s), (x + 10 * s, y - 10 * s)], fill=(140, 110, 90, int(255 * a))); d.polygon([(x, y - 40 * s), (x - 90 * s, y - 120 * s), (x - 10 * s, y - 20 * s)], fill=(180, 60, 50, int(255 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🪶", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=20)
    a = seg(0, t)
    if a:
        emo("🦅", 540, 820, 600, a); span(d, 2, 300, a)
        if t > T("rabbit") - 0.3: emo("🐇", 900, 1110, 70, a)
    pill(d, "SPOTS A RABBIT 3 KM AWAY", 1380, fade(t, T("rabbit") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        poly(d, [(-540, 300), (-300, -80), (-120, 100), (120, -200), (380, 60), (540, -50), (540, 300)], 540, 1050, 1, (110, 100, 120, int(255 * a)))
        emo("🦅", 540 + math.sin(t * 0.6) * 100, 720, 620, a, rot=5); span(d, 3.3, 220, a, 1260)
    pill(d, "5 HOURS WITHOUT ONE FLAP", 1380, fade(t, T("without", "flapping") - 0.4, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rectangle([0, 1000, W, 1340], fill=(30, 100, 180, int(220 * a)))
        emo("🕊", 540 + math.sin(t * 0.8) * 120, 760, 640, a); span(d, 3.5, 220, a, 1260)
    pill(d, "AROUND THE WORLD IN 50 DAYS", 1380, fade(t, T("around", "the", "entire") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🦅", 540, 640, 720, a); span(d, 6, 120, a, 1010)
        if t > T("car") - 0.4: emo("🚗", 540, 1190, 4.5 * 120, a)
    pill(d, "WIDER THAN A CAR IS LONG", 1380, fade(t, T("car") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        ptero(d, 540, 700, 1.0, a, t); span(d, 11, 80, a)
        if t > T("giraffe") - 0.4: emo("🦒", 900, 1000, 440, a)
        if t > T("swallowing") - 0.4: emo("🦖", 200, 1130, 110, a, flip=True)
    pill(d, "AS TALL AS A GIRAFFE", 1380, fade(t, T("giraffe") - 0.2, T("hunted") - 0.2))
    pill(d, "IT ATE SMALL DINOSAURS", 1380, fade(t, T("hunted") - 0.2, DUR + 1), (239, 68, 68))
