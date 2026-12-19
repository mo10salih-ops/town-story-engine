# The Bigger The Shark, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "LENGTH"
START = 0.05
FMT = lambda v: "%d CM" % round(v * 100) if v < 1 else ("%.1f" % v).rstrip("0").rstrip(".") + " M"
STOPS = [(T("twenty", "centimeters"), 0.2), (T("three", "and", "a", "half"), 3.5), (T("five", "meters"), 5), (T("six", "meters"), 6), (T("eighteen", "meters"), 18), (T("twenty", "meters"), 20)]
BG0, BG1 = ((50, 130, 190), (20, 70, 120)), ((2, 14, 30), (0, 3, 8))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 240, 255), 1, True, False, True, 0.85
YELLOW = {"lanternshark", "bull", "amazon", "tiger", "great", "white", "seal", "whale", "plankton", "megalodon", "bus", "rivers"}
RED = {"scarier", "glows", "strongest", "extinct"}
SFX = [[T("launch") - 0.1, "whoosh", 0.8], [T("megalodon") - 0.1, "thud", 1.0]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🦈", 540, 840, 500 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(0, 5, 15, int(200 * a)))
        emo("✋", 540, 960, 380, a); glow(d, 540, 800, 70, (120, 220, 255), a * (0.6 + 0.4 * math.sin(t * 4))); emo("🦈", 540, 800, 150, a)
    pill(d, "IT GLOWS IN THE DARK", 1380, fade(t, T("glows") - 0.2, STOPS[1][0] - 0.2), (120, 220, 255))
    a = seg(1, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(110, 90, 50, int(170 * a)))
        emo("🌴", 120, 520, 200, a); emo("🌴", 960, 560, 180, a)
        emo("🦈", 540 + math.sin(t) * 120, 900, 460, a, flip=math.cos(t) > 0)
    pill(d, "IT CAN LIVE IN RIVERS", 1380, fade(t, T("rivers") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        emo("🦈", 540, 800, 520, a)
        if t > T("license") - 0.4:
            d.rounded_rectangle([200, 1060, 470, 1180], radius=12, fill=(250, 210, 60, int(255 * a))); d.text((335, 1120), "ABC 123", font=font(44), fill=(20, 20, 20, int(255 * a)), anchor="mm")
            emo("🛞", 760, 1120, 200, a, rot=t * 60)
    pill(d, "LICENSE PLATES AND TIRES", 1380, fade(t, T("license") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.rectangle([0, 1000, W, 1340], fill=(20, 80, 150, int(230 * a)))
        k = (t - T("launch")) if t > T("launch") else -1
        y = 1150 - (500 * math.sin(min(math.pi, k * 2.2)) if k >= 0 else 0)
        emo("🦈", 520, y, 480, a, rot=-60 if k >= 0 else -10); emo("🦭", 780, 980, 160, a)
    pill(d, "IT LAUNCHES OUT OF THE WATER", 1380, fade(t, T("launch") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        emo("🦈", 540, 760, 900, a)
        if t > T("bus") - 0.4: emo("🚌", 540, 1160, 600, a)
    pill(d, "AS LONG AS A BUS", 1380, fade(t, T("bus") - 0.2, T("plankton") - 0.2))
    pill(d, "IT ONLY EATS PLANKTON", 1380, fade(t, T("plankton") - 0.2, STOPS[5][0] - 0.2), (130, 230, 120))
    a = seg(5, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(0, 0, 0, int(120 * a)))
        emo("🦈", 540, 820, 1000, a); emo("🧍", 880, 1180, 90, a)
        if t > T("teeth") - 0.3:
            d.polygon([(160, 1250), (240, 1050), (320, 1250)], fill=(245, 240, 225, int(255 * a))); emo("✋", 420, 1170, 160, a)
    pill(d, "TEETH BIGGER THAN YOUR HAND", 1380, fade(t, T("teeth") - 0.2, DUR + 1), (239, 68, 68))
