# The Bigger The Egg, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "EGG SIZE"
START, EPS = 1e-5, 1e-6
FMT = lambda v: "%.1f MM" % (v * 1000) if v < 0.01 else "%.1f CM" % (v * 100)
STOPS = [(T("zero", "point", "one"), 1e-4), (T("one", "point", "three"), 0.013), (T("twelve", "centimeters"), 0.12), (T("fifteen", "centimeters"), 0.15), (T("thirty", "centimeters"), 0.30)]
BG0, BG1 = ((240, 200, 150), (180, 130, 90)), ((60, 35, 20), (20, 10, 5))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 245, 225), 0, False, False, False, 1.1
YELLOW = {"cell", "hummingbird", "kiwi", "ostrich", "elephant", "bird", "madagascar", "dinosaurs", "football", "toddler", "chicken"}
RED = {"weirder", "huge", "extinct"}
SFX = [[T("toddler") - 0.1, "boing", 0.6], [T("football") - 0.1, "ding", 0.7]]

def egg(d, x, y, h, a, col=(250, 240, 220)):
    d.ellipse([x - h * 0.38, y - h / 2, x + h * 0.38, y + h / 2], fill=col + (int(255 * a),))
    d.ellipse([x - h * 0.2, y - h * 0.35, x - h * 0.05, y - h * 0.15], fill=(255, 255, 255, int(150 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🥚", 540, 840, 460 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        circ(d, 540, 840, 260, outline=(255, 255, 255, int(200 * a)), width=8); circ(d, 540, 840, 6, fill=(255, 255, 255, int(255 * a)))
        emo("🔍", 760, 1060, 200, a)
    pill(d, "THE BIGGEST HUMAN CELL", 1380, fade(t, T("biggest", "cell") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a: emo("🐦", 380, 760, 300, a); egg(d, 680, 980, 130, a); emo("🫘", 860, 1000, 120, a)
    pill(d, "THE SIZE OF A JELLY BEAN", 1380, fade(t, T("jelly") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.ellipse([170, 760, 520, 1060], fill=(55, 38, 24, int(255 * a)), outline=(240, 220, 190, int(200 * a)), width=4); d.line([(470, 830), (640, 940)], fill=(200, 170, 110, int(255 * a)), width=12)
        circ(d, 440, 820, 10, fill=(20, 20, 20, int(255 * a))); egg(d, 760, 900, 300, a)
    pill(d, "1/5 OF THE MOM'S BODY WEIGHT", 1380, fade(t, T("fifth") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        egg(d, 330, 860, 380, a)
        for j in range(24): egg(d, 620 + (j % 6) * 62, 690 + (j // 6) * 90, 70, a)
    pill(d, "= 24 CHICKEN EGGS", 1380, fade(t, T("two", "dozen") - 0.2, STOPS[4][0] - 0.2))
    a = fade(t, STOPS[4][0] - 0.3, T("and", "the", "giant") - 0.2)
    if a: egg(d, 450, 840, 700, a, (240, 225, 200)); egg(d, 900, 1050, 240, a)
    pill(d, "= 150 CHICKEN EGGS", 1380, fade(t, T("hundred", "and", "fifty") - 0.2, T("and", "the", "giant") - 0.2), (239, 68, 68))
    a = fade(t, T("and", "the", "giant") - 0.3, DUR + 1)
    if a:
        emo("🦕", 420, 780, 560, a)
        if t > T("football") - 0.4: egg(d, 760, 1100, 200, a); emo("⚽", 930, 1100, 150, a)
    pill(d, "EGGS THE SIZE OF A FOOTBALL", 1380, fade(t, T("football") - 0.2, DUR + 1), (250, 204, 21))
