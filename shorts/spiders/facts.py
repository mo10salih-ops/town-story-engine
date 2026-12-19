# The Bigger The Spider, The Creepier It Gets. Runs inside shorts/make_short.py.
LABEL = "SIZE"
START, EPS = 0.0001, 1e-5
FMT = lambda v: "%.2f MM" % (v * 1000) if v < 0.01 else "%d CM" % round(v * 100) if v < 1 else "%.1f M" % v
STOPS = [(T("zero", "point", "three"), 0.00037), (T("fifteen", "centimeters"), 0.15), (T("twenty", "eight"), 0.28), (T("thirty", "centimeters"), 0.30), (T("two", "and", "a", "half"), 2.5)]
BG0, BG1 = ((90, 80, 70), (45, 38, 30)), ((10, 6, 4), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 210, 200), 0, False, False, True, 0.8
YELLOW = {"patu", "digua", "brazilian", "wandering", "bananas", "goliath", "birdeater", "plate", "huntsman", "laos", "jaekelopterus", "scorpion"}
RED = {"creepier", "hiss", "biggest"}
SFX = [[T("hiss") - 0.1, "ui_scratch", 0.7], [T("jaekelopterus") - 0.1, "thud", 1.0]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🕷", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: emo("📌", 540, 800, 460, a); circ(d, 760, 1100, 4, fill=(20, 20, 20, int(255 * a))); circ(d, 760, 1100, 60, outline=(255, 255, 255, int(200 * a)), width=4)
    pill(d, "SMALLER THAN A PIN HEAD", 1380, fade(t, T("pin") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        d.rectangle([0, 1100, W, 1340], fill=(60, 45, 30, int(255 * a)))
        emo("🕷", 420 + ((t - STOPS[1][0]) * 40) % 300, 1000, 300, a)
        if t > T("bananas") - 0.4: emo("🍌", 820, 760, 260, a)
    pill(d, "IT HIDES IN BANANAS", 1380, fade(t, T("bananas") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a: emo("🍽", 540, 860, 640, a); emo("🕷", 540, 840, 420, a)
    pill(d, "AS BIG AS A DINNER PLATE", 1380, fade(t, T("dinner") - 0.2, T("hiss") - 0.2))
    pill(d, "IT CAN HISS", 1380, fade(t, T("hiss") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(15, 12, 10, int(200 * a)))
        d.arc([60, 360, 1020, 1700], 180, 360, fill=(70, 60, 50, int(255 * a)), width=120)
        emo("🕷", 540, 900, 700, a)
    pill(d, "THE WIDEST LEGS OF ANY SPIDER", 1380, fade(t, T("widest") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 60, 90, int(180 * a)))
        emo("🦂", 500, 840, 880, a, rot=-20); emo("🧍", 940, 1150, 160, a)
    pill(d, "THE BIGGEST CREEPY CRAWLY EVER", 1380, fade(t, T("biggest", "creepy") - 0.2, DUR + 1), (239, 68, 68))
