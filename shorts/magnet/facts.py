# The Stronger The Magnet, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "MAGNETIC FIELD (TESLAS)"
START, EPS = 0.00005, 1e-6
FMT = lambda v: "%.5f" % v if v < 0.001 else "%.3f" % v if v < 0.1 else "%.1f" % v if v < 100 else big(v)
STOPS = [(T("a", "fridge", "magnet"), 0.005), (T("three", "teslas"), 3), (T("sixteen", "teslas"), 16), (T("one", "thousand", "two"), 1200),
         (T("one", "hundred", "million"), 1e8), (T("one", "hundred", "billion"), 1e11)]
BG0, BG1 = ((70, 60, 130), (25, 20, 60)), ((12, 0, 28), (2, 0, 6))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 200, 255), 0, False, False, False, 1.1
YELLOW = {"fridge", "mri", "chair", "frog", "japan", "neutron", "star", "magnetar", "doors", "float"}
RED = {"weirder", "atoms", "strongest", "apart"}
SFX = [[T("chair") - 0.1, "metal_heavy", 0.7], [T("float") - 0.1, "boing", 0.6], [T("blew") - 0.1, "punch", 0.9], [T("apart") - 0.1, "ui_glitch", 0.8]]

def lines(d, cx, cy, r, a, col=(200, 170, 255)):
    for k in (1.3, 1.7, 2.2):
        d.ellipse([cx - r * k, cy - r * k * 0.55, cx + r * k, cy + r * k * 0.55], outline=col + (int(150 * a),), width=5)

def facts(d, t):
    a = seg(-1, t)
    if a: lines(d, 540, 820, 230, a); earth(d, 540, 820, 230, a)
    a = seg(0, t)
    if a:
        d.rounded_rectangle([260, 420, 820, 1330], radius=40, fill=(235, 238, 242, int(255 * a))); d.rectangle([740, 620, 770, 800], fill=(170, 175, 185, int(255 * a)))
        emo("🧲", 480, 760, 260 * (1 + 0.15 * (1 - ease((t - STOPS[0][0]) / 0.3))), a, rot=-20)
    pill(d, "100x EARTH'S FIELD", 1380, fade(t, T("hundred", "times") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        circ(d, 540, 820, 360, fill=(225, 228, 235, int(255 * a))); circ(d, 540, 820, 170, fill=(30, 30, 50, int(255 * a)))
        d.rectangle([380, 800, 700, 840], fill=(200, 200, 210, int(255 * a)))
        k = ease((t - T("chair")) / 0.6)
        emo("🪑", 120 + 300 * k, 1200 - 220 * k, 220, a, rot=-60 * k)
    pill(d, "60,000x EARTH'S FIELD", 1380, fade(t, T("sixty", "thousand") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        d.rectangle([340, 1100, 740, 1330], fill=(160, 165, 180, int(255 * a))); d.ellipse([340, 1060, 740, 1140], fill=(60, 60, 80, int(255 * a)))
        lines(d, 540, 1100, 160, a)
        k = ease((t - T("float")) / 1.0)
        emo("🐸", 540, 1000 - 300 * k + 20 * math.sin(t * 3), 260, a, rot=10 * math.sin(t * 2))
    pill(d, "THE FROG WAS FINE", 1380, fade(t, T("frog", "was", "fine") - 0.2, STOPS[3][0] - 0.2), (130, 230, 120))
    a = seg(3, t)
    if a:
        k = ease((t - T("blew")) / 0.4)
        d.rectangle([240, 600, 840, 1300], fill=(80, 85, 100, int(255 * a)))
        if k > 0: glow(d, 540, 950, 200, (255, 240, 160), a * k); emo("⚡", 540, 950, 300, a * k)
        d.rectangle([250 - 260 * k, 610, 540 - 260 * k, 1290], fill=(130, 135, 150, int(255 * a)))
        d.rectangle([540 + 260 * k, 610, 830 + 260 * k, 1290], fill=(130, 135, 150, int(255 * a)))
        if k < 0.5:
            glow(d, 540, 950, 120 * (1 + 0.1 * math.sin(t * 12)), (200, 120, 255), a * (1 - 2 * k))
            emo("🧲", 540, 950, 260 * (1 + 0.06 * math.sin(t * 12)), a * (1 - 2 * k), rot=-20); emo("⚠", 540, 700, 130, a * (1 - 2 * k))
    pill(d, "STRONGEST EVER MADE ON EARTH", 1380, fade(t, T("strongest", "magnetic") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        for j in range(12): d.rectangle([40 + j * 85, 1330 - (j * 53) % 260 - 80, 110 + j * 85, 1330], fill=(40, 40, 70, int(255 * a)))
        ang = t * 3
        for s in (1, -1): d.line([(540, 700), (540 + s * 700 * math.cos(ang), 700 + s * 700 * math.sin(ang))], fill=(200, 230, 255, int(140 * a)), width=16)
        glow(d, 540, 700, 110, (180, 220, 255), a); circ(d, 540, 700, 110, fill=(230, 240, 255, int(255 * a)))
    pill(d, "THE SIZE OF A CITY", 1380, fade(t, T("size", "of", "a", "city") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        lines(d, 400, 820, 160, a, (255, 120, 200)); glow(d, 400, 820, 120, (255, 100, 200), a); circ(d, 400, 820, 120, fill=(255, 210, 240, int(255 * a)))
        k = ease((t - T("apart")) / 1.2)
        emo("🧍", 880, 900, 220, a * (1 - k))
        for j in range(30):
            if k: circ(d, 880 + (j % 6 - 2.5) * 40 * (1 + 4 * k), 800 + (j // 6) * 45 + 300 * k * ((j * 7) % 5 - 2) / 2, 6, fill=(255, 220, 190, int(255 * a * k * (1 - k * 0.6))))
    pill(d, "STRONGEST MAGNET IN THE UNIVERSE", 1380, fade(t, T("strongest", "magnet") - 0.2, DUR + 1), (255, 120, 200))
