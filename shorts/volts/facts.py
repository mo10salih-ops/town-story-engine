# The Higher The Voltage, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "VOLTAGE"
START = 0.5
FMT = lambda v: "%.1f VOLTS" % v if v < 10 else big(v, " VOLTS")
STOPS = [(T("one", "and", "a", "half"), 1.5), (T("two", "hundred", "thirty"), 230), (T("eight", "hundred", "sixty"), 860),
         (T("twenty", "thousand"), 2e4), (T("four", "hundred", "thousand"), 4e5), (T("three", "hundred", "million"), 3e8)]
BG0, BG1 = ((45, 55, 100), (15, 20, 48)), ((8, 8, 22), (0, 0, 4))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 240, 150), 0, False, False, False, 1.05
YELLOW = {"battery", "socket", "eel", "animal", "static", "shock", "power", "lines", "birds", "lightning", "second"}
RED = {"kill", "never", "scarier", "two", "wires"}
SFX = [[T("kill") - 0.1, "thud", 0.7], [T("leap") - 0.1, "whoosh", 0.6], [T("lightning") - 0.1, "thud", 1.0]]

def bolt(d, x0, y0, x1, y1, a, seed, w=12):
    r = np.random.RandomState(seed); pts = [(x0, y0)]
    for k in range(1, 9): pts.append((x0 + (x1 - x0) * k / 9 + r.uniform(-60, 60), y0 + (y1 - y0) * k / 9))
    pts.append((x1, y1))
    d.line(pts, fill=(255, 255, 200, int(120 * a)), width=w * 3); d.line(pts, fill=(255, 255, 255, int(255 * a)), width=w)

def facts(d, t):
    a = seg(-1, t)
    if a: glow(d, 540, 820, 230, (255, 230, 90), a * (0.6 + 0.4 * math.sin(t * 20))); emo("⚡", 540, 820, 560, a)
    a = seg(0, t)
    if a: emo("🔋", 540, 820, 460, a, rot=90); emo("👆", 540, 1130, 220, a)
    pill(d, "TOO WEAK TO FEEL", 1380, fade(t, T("too", "weak") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        d.rounded_rectangle([290, 520, 790, 1020], radius=50, fill=(245, 245, 240, int(255 * a)))
        for x0, y0, w, h in ((510, 590, 60, 120), (360, 800, 120, 60), (600, 800, 120, 60)): d.rectangle([x0, y0, x0 + w, y0 + h], fill=(40, 40, 40, int(255 * a)))
        emo("🔌", 540, 1170, 240, a, rot=-90)
    pill(d, "THIS ONE CAN KILL", 1380, fade(t, T("this", "one") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        d.rectangle([0, 600, W, 1300], fill=(20, 70, 90, int(200 * a)))
        jump = max(0, math.sin(min(math.pi, (t - T("leap")) * 2.5))) if t > T("leap") else 0
        pts = [(140 + i * 20, 950 - jump * 300 + math.sin(i / 4 + t * 6) * 40) for i in range(40)]
        d.line(pts, fill=(60, 50, 40, int(255 * a)), width=60); circ(d, pts[-1][0], pts[-1][1], 40, fill=(60, 50, 40, int(255 * a)))
        circ(d, pts[-1][0] + 12, pts[-1][1] - 12, 8, fill=(255, 255, 255, int(255 * a)))
        if math.sin(t * 13) > 0: emo("⚡", 300 + (int(t * 13) % 4) * 140, 780 - jump * 300, 120, a)
    pill(d, "STRONGEST SHOCK OF ANY ANIMAL", 1380, fade(t, T("any", "animal") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🚪", 420, 860, 600, a)
        k = (t - STOPS[3][0]) % 2.0
        emo("✋", 760 - 120 * ease(k / 0.8), 900, 220, a, flip=True)
        if 0.8 < k < 1.0: glow(d, 600, 900, 50, (200, 230, 255), a); bolt(d, 590, 870, 640, 930, a, int(t * 10), 6)
    pill(d, "HARMLESS", 1380, fade(t, T("can't", "hurt") - 0.2, STOPS[4][0] - 0.2), (130, 230, 120))
    a = seg(4, t)
    if a:
        for px in (110, 970):
            d.line([(px - 90, 1330), (px, 560), (px + 90, 1330)], fill=(170, 175, 190, int(255 * a)), width=12)
            d.line([(px - 140, 640), (px + 140, 640)], fill=(170, 175, 190, int(255 * a)), width=12)
        for wy in (640, 760):
            d.line([(x, wy + 120 * math.sin(math.pi * (x - 30) / 1020)) for x in range(30, 1051, 30)], fill=(30, 30, 40, int(255 * a)), width=6)
        emo("🐦", 520, 640 + 120 - 60, 120, a)
        if t > T("two", "wires"): emo("🐦", 640, 760 + 120 - 70, 120, a); glow(d, 600, 800, 80, (255, 250, 180), a * fade(t, T("two", "wires"), T("two", "wires") + 0.6, 0.1))
    pill(d, "BIRDS ARE SAFE... MOSTLY", 1380, fade(t, T("birds") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        for cx, cy, r in ((260, 520, 160), (480, 460, 200), (720, 500, 180), (900, 540, 140), (560, 580, 170)): circ(d, cx, cy, r, fill=(70, 75, 95, int(255 * a)))
        k = (t * 1.3) % 1.0
        if k < 0.55:
            bolt(d, 480 + int(t * 1.3) % 3 * 80, 620, 420 + int(t * 1.3) % 5 * 60, 1330, a * (1 - k / 0.55) ** 0.5, int(t * 1.3))
            if k < 0.15: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(70 * a * (1 - k / 0.15))))
    pill(d, "40 STRIKES EVERY SECOND", 1380, fade(t, T("forty", "times") - 0.2, DUR + 1), (250, 204, 21))
