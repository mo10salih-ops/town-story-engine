# The More Eyes, The Creepier It Gets. Runs inside shorts/make_short.py.
LABEL = "EYES"
START = 1.0
FMT = lambda v: "{:,}".format(int(round(v)))
STOPS = [(T("two", "you"), 2), (T("eight", "most"), 8), (T("twenty", "four"), 24), (T("two", "hundred"), 200), (T("five", "hundred"), 500), (T("thirty", "thousand"), 30000)]
BG0, BG1 = ((70, 110, 120), (28, 50, 60)), ((4, 12, 16), (0, 2, 4))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (210, 240, 245), 0, False, False, True, 0.9
YELLOW = {"spiders", "jellyfish", "scallop", "chiton", "dragonfly", "mantis", "shrimp", "telescopes", "mirror", "rock", "lenses"}
RED = {"creepier", "blind", "no", "brain"}
SFX = [[T("no", "brain") - 0.1, "ui_glitch", 0.6], [T("rock") - 0.1, "thud", 0.6]]

def eye(d, x, y, r, a, t=0, col=(30, 30, 40)):
    circ(d, x, y, r, fill=(250, 250, 250, int(255 * a)))
    circ(d, x + r * 0.25 * math.sin(t * 0.9 + x), y + r * 0.15 * math.cos(t * 0.7 + y), r * 0.5, fill=col + (int(255 * a),))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("👁", 540, 830, 520 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        emo("👀", 540, 830, 500, a)
        if t > T("blind", "spot") - 0.3: circ(d, 640, 840, 40, fill=(0, 0, 0, int(230 * a * ease((t - T("blind", "spot") + 0.3) / 0.4))))
    pill(d, "EVERY EYE HAS A BLIND SPOT", 1380, fade(t, T("blind", "spot") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a: emo("🕷", 540, 860, 520, a); glow(d, 500, 740, 30, (120, 220, 255), a); glow(d, 580, 740, 30, (120, 220, 255), a)
    pill(d, "EYES LIKE TELESCOPES", 1380, fade(t, T("telescopes") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        cx, cy = 540, 760 + 20 * math.sin(t * 1.5)
        for j in range(9): d.line([(cx - 200 + j * 50, cy), (cx - 200 + j * 50 + 30 * math.sin(t * 2 + j), cy + 420)], fill=(200, 230, 255, int(150 * a)), width=6)
        d.pieslice([cx - 260, cy - 220, cx + 260, cy + 220], 180, 360, fill=(190, 225, 255, int(190 * a)))
        for j in range(24): circ(d, cx - 230 + (j % 12) * 42, cy - 20 - (j // 12) * 30, 9, fill=(20, 20, 30, int(255 * a)))
    pill(d, "AND NO BRAIN AT ALL", 1380, fade(t, T("no", "brain") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        d.pieslice([200, 560, 880, 1240], 200, 340, fill=(240, 170, 120, int(255 * a)))
        for k in range(9): d.line([(540, 900), (540 + 340 * math.cos(math.radians(205 + k * 16.5)), 900 + 340 * math.sin(math.radians(205 + k * 16.5)))], fill=(200, 120, 80, int(255 * a)), width=8)
        for k in range(28):
            ang = math.radians(203 + k * 4.9); circ(d, 540 + 335 * math.cos(ang), 900 + 335 * math.sin(ang), 9, fill=(30, 90, 200, int(255 * a)))
    pill(d, "EACH EYE USES A MIRROR", 1380, fade(t, T("mirror") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        d.ellipse([300, 560, 780, 1160], fill=(110, 80, 60, int(255 * a)))
        for k in range(8): d.rounded_rectangle([340, 600 + k * 68, 740, 650 + k * 68], radius=20, fill=(150, 115, 85, int(255 * a)))
        for k in range(160): circ(d, 360 + (k * 53) % 360, 615 + (k * 37) % 530, 4, fill=(20, 20, 25, int(255 * a)))
    pill(d, "LENSES MADE OF ROCK", 1380, fade(t, T("rock") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = fade(t, STOPS[5][0] - 0.3, T("and", "the", "mantis") - 0.2)
    if a:
        circ(d, 540, 840, 400, fill=(40, 120, 80, int(255 * a)))
        for r in range(-9, 10):
            for c in range(-9, 10):
                x, y = 540 + c * 44 + (r % 2) * 22, 840 + r * 38
                if (x - 540) ** 2 + (y - 840) ** 2 < 380 ** 2: circ(d, x, y, 18, fill=(90, 200, 140, int(255 * a)))
    pill(d, "30,000 TINY LENSES", 1380, fade(t, T("lenses") - 0.2, T("and", "the", "mantis") - 0.2))
    a = fade(t, T("and", "the", "mantis") - 0.3, DUR + 1)
    if a:
        for k, c in enumerate([(255, 60, 60), (255, 160, 40), (250, 230, 60), (80, 220, 90), (60, 160, 255), (150, 80, 255)]):
            d.rectangle([0, 470 + k * 70, W, 540 + k * 70], fill=c + (int(110 * a),))
        emo("🦐", 540, 860, 520, a)
    pill(d, "12 COLOR CELLS. YOU HAVE 3.", 1380, fade(t, T("twelve") - 0.2, DUR + 1), (250, 204, 21))
