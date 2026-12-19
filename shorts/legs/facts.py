# The More Legs, The Creepier It Gets. Runs inside shorts/make_short.py.
LABEL = "LEGS"
START = 0.0
FMT = lambda v: "{:,}".format(int(round(v)))
STOPS = [(T("zero"), 0), (T("six", "insects"), 6), (T("eight", "spiders"), 8), (T("ten", "crabs"), 10), (T("three", "hundred", "eighty"), 382),
         (T("seven", "hundred", "fifty"), 750), (T("one", "thousand", "three"), 1306)]
BG0, BG1 = ((115, 100, 72), (58, 46, 30)), ((12, 7, 3), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 215, 190), 0, False, False, True, 0.8
YELLOW = {"snake", "insects", "spiders", "crabs", "centipede", "millipede", "california", "australia", "underworld", "claws", "eyes"}
RED = {"creepier", "blind", "darkness", "never", "queen"}
SFX = [[T("underground") - 0.1, "thud", 0.7], [T("queen") - 0.1, "ui_glitch", 0.7]]

def crawler(d, t, a, n, r, col, leg, amp=120, y0=850, speed=2.0, pale=False):
    """a centipede / millipede: n body segments of radius r along a wave, legs on both sides"""
    pts = [(80 + i * (920 / n), y0 + amp * math.sin(i / n * 6 + t * speed)) for i in range(n)]
    for i, (x, y) in enumerate(pts):
        sw = 0.6 * math.sin(t * 14 + i)
        for s in (-1, 1): d.line([(x, y), (x + leg * sw, y + s * leg)], fill=tuple(c - 40 for c in col) + (int(255 * a),), width=max(2, int(r / 4)))
    for x, y in pts: circ(d, x, y, r, fill=col + (int(255 * a),))
    hx, hy = pts[-1]; circ(d, hx + r * 0.8, hy, r * 1.2, fill=col + (int(255 * a),))
    if not pale:
        for s in (-1, 1): d.line([(hx + r, hy), (hx + r * 3, hy + s * r * 2.5)], fill=col + (int(255 * a),), width=4)

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🐛", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        emo("🐍", 540, 820, 480, a)
        if t > T("hip") - 0.3: emo("🦴", 800, 1080, 140, a * ease((t - T("hip") + 0.3) / 0.4)); emo("🦴", 280, 1080, 140, a * ease((t - T("hip") + 0.3) / 0.4), flip=True)
    pill(d, "TINY LEFTOVER HIP BONES", 1380, fade(t, T("hip") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a: emo("🐜", 540, 820, 460, a, rot=-30); emo("🪲", 860, 520, 150, a); emo("🐝", 220, 520, 150, a)
    pill(d, "ALWAYS EXACTLY 6", 1380, fade(t, T("exactly", "six") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        emo("🕷", 540, 830, 500, a)
        if t > T("eight", "eyes") - 0.3:
            for j in range(8): circ(d, 470 + (j % 4) * 46, 700 + (j // 4) * 40, 14, fill=(255, 40, 40, int(255 * a)))
    pill(d, "NOT INSECTS", 1380, fade(t, T("not", "insects") - 0.2, T("eight", "eyes") - 0.2), (239, 68, 68))
    pill(d, "MOST HAVE 8 EYES", 1380, fade(t, T("eight", "eyes") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a: emo("🦀", 540 + math.sin(t * 3) * 120, 840, 480, a)
    pill(d, "2 LEGS ARE CLAWS", 1380, fade(t, T("claws") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a: crawler(d, t, a, 22, 26, (170, 80, 40), 55)
    pill(d, "NEVER EXACTLY 100 LEGS", 1380, fade(t, T("never", "has") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a: crawler(d, t, a, 44, 18, (160, 112, 72), 38, amp=160, speed=1.2)
    pill(d, "THE OLD RECORD", 1380, fade(t, T("record") - 0.2, STOPS[6][0] - 0.2))
    a = seg(6, t)
    if a:
        dk = ease((t - T("underground")) / 1.0) if t > T("underground") - 0.3 else 0
        d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(170 * a * dk)))
        crawler(d, t, a, 60, 16, (240, 228, 205), 40, amp=150, speed=0.9, pale=True)
    pill(d, "BLIND. PALE. UNDERGROUND.", 1380, fade(t, T("blind") - 0.2, T("queen") - 0.2), (239, 68, 68))
    pill(d, "QUEEN OF THE UNDERWORLD", 1380, fade(t, T("queen") - 0.2, DUR + 1), (239, 68, 68))
