# The Bigger The Dinosaur, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "LENGTH"
START, EPS = 0.01, 0.001
FMT = lambda v: "%d CM" % round(v * 100) if v < 1 else "%d M" % round(v)
STOPS = [(T("five", "centimeters"), 0.05), (T("two", "meters"), 2), (T("twelve", "meters"), 12), (T("fifteen", "meters"), 15), (T("thirty", "five"), 35)]
BG0, BG1 = ((120, 175, 215), (70, 130, 170)), ((40, 60, 80), (15, 22, 30))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 240), 0, False, False, False, 0.8
YELLOW = {"hummingbird", "birds", "velociraptor", "turkey", "feathers", "tyrannosaurus", "rex", "bananas", "spinosaurus", "rivers", "argentinosaurus", "buses", "elephants", "blue", "whale"}
RED = {"scarier", "forget", "crush", "heaviest"}
SFX = [[T("tyrannosaurus") - 0.1, "thud", 0.9], [T("argentinosaurus") - 0.1, "thud", 1.0], [T("blue", "whale") - 0.1, "sparkle", 0.8]]
GY = 1250

def ground(d, a):
    d.rectangle([0, GY, W, 1340], fill=(95, 140, 70, int(255 * a)))

def person(d, ppm, x, a):       # a 1.7 m person for scale
    emo("🧍", x, GY - 0.85 * ppm, 1.7 * ppm, a)

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🦖", 540, 840, 520 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        ground(d, a); emo("🌺", 700, 1000, 420, a)
        emo("🐦", 380 + math.sin(t * 2) * 40, 820, 140, a, rot=8 * math.sin(t * 30))
    pill(d, "BIRDS ARE DINOSAURS", 1380, fade(t, T("birds") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        ground(d, a); ppm = 300
        person(d, ppm, 260, a); emo("🦖", 700, GY - 0.6 * ppm, 2 * ppm * 0.75, a, flip=True)
        if t > T("turkey") - 0.3: emo("🦃", 930, GY - 110, 200, a * ease((t - T("turkey") + 0.3) / 0.4))
    pill(d, "THE SIZE OF A TURKEY", 1380, fade(t, T("turkey") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        ground(d, a); ppm = 75
        person(d, ppm, 120, a); emo("🦖", 600, GY - 4 * ppm, 12 * ppm * 0.85, a, flip=True)
        if t > T("bananas") - 0.3: emo("🍌", 900, 560, 160, a)
    pill(d, "TEETH AS LONG AS BANANAS", 1380, fade(t, T("bananas") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.rectangle([0, GY - 40, W, 1340], fill=(40, 110, 170, int(255 * a))); ppm = 60
        poly(d, [(-260, 0), (-120, -230), (60, -260), (200, -40)], 560, 830, 1, (200, 80, 60, int(255 * a)))
        emo("🦖", 540, GY - 4 * ppm, 15 * ppm * 0.85, a, flip=True); person(d, ppm, 100, a)
    pill(d, "IT HUNTED IN RIVERS", 1380, fade(t, T("rivers") - 0.2, STOPS[4][0] - 0.2))
    a = fade(t, STOPS[4][0] - 0.3, T("but", "the") - 0.2)
    if a:
        ground(d, a); ppm = 27
        emo("🦕", 540, GY - 5.5 * ppm, 35 * ppm, a, flip=True); person(d, ppm, 980, a)
        if t > T("buses") - 0.3:
            for j in range(3): emo("🚌", 230 + j * 310, GY + 50, 300, a)
    pill(d, "AS LONG AS 3 BUSES", 1380, fade(t, T("buses") - 0.2, T("ten", "elephants") - 0.2))
    pill(d, "AS HEAVY AS 10 ELEPHANTS", 1380, fade(t, T("ten", "elephants") - 0.2, T("but", "the") - 0.2))
    a = fade(t, T("but", "the") - 0.3, DUR + 1)
    if a:
        d.rectangle([0, 600, W, 1340], fill=(30, 90, 160, int(230 * a)))
        k = ease((t - T("alive", n=1) + 0.3) / 0.8) if t > T("alive", n=1) - 0.3 else 0
        emo("🦕", 540, 820, 500 * (1 - k), a * (1 - k)); emo("🐋", 540, 900, 900 * k, a)
    pill(d, "STILL ALIVE TODAY", 1380, fade(t, T("alive", n=1) - 0.2, DUR + 1), (130, 200, 255))
