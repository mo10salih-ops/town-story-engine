# The Further From Earth, The Weirder The Weather Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE FROM EARTH"
START = 1e5
LY = 9.461e12
FMT = lambda v: "%d LIGHT YEARS" % round(v / LY) if v >= LY else big(v, " KM")
STOPS = [(T("forty", "million"), 4e7), (T("two", "hundred", "twenty"), 2.25e8), (T("one", "point", "four"), 1.4e9), (T("four", "and", "a", "half"), 4.5e9),
         (T("sixty", "four"), 64 * LY), (T("six", "hundred", "forty"), 640 * LY)]
BG0, BG1 = ((75, 95, 135), (30, 42, 75)), ((4, 4, 15), (0, 0, 3))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (235, 240, 255), 0, False, False, False, 1.0
YELLOW = {"venus", "acid", "mars", "snows", "dry", "ice", "titan", "methane", "neptune", "diamonds", "glass", "iron", "blue"}
RED = {"weirder", "boils", "sideways", "melted"}
SFX = [[T("diamonds") - 0.1, "sparkle", 0.8], [T("glass") - 0.1, "ui_glitch", 0.5]]

def ground(d, col, a, y=1150):
    d.ellipse([-600, y, W + 600, y + 1400], fill=col + (int(255 * a),))

def drops(d, t, a, col, speed=900, n=40, stop_y=1330, fade_y=None, slant=0, w=5, L=40):
    for j in range(n):
        x = (j * 127) % 1100; y = (j * 211 + t * speed) % 1100 + 300
        if y > stop_y: continue
        f = 1 if fade_y is None else max(0, 1 - (y - fade_y) / 200)
        d.line([(x, y), (x + slant, y + L)], fill=col + (int(220 * a * f),), width=w)

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🌧", 540, 820, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: ground(d, (210, 160, 80), a); drops(d, t, a, (200, 230, 60), fade_y=850)
    pill(d, "ACID RAIN", 1380, fade(t, T("acid") - 0.2, T("ground") - 0.2), (200, 230, 60))
    pill(d, "IT BOILS AWAY BEFORE IT LANDS", 1380, fade(t, T("ground") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a:
        ground(d, (190, 90, 50), a)
        for j in range(18): emo("❄", (j * 157) % 1000 + 40, (j * 199 + t * 120) % 900 + 320, 70, a)
    pill(d, "DRY ICE SNOW", 1380, fade(t, T("dry") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.rectangle([0, 300, W, 1330], fill=(200, 140, 60, int(90 * a)))
        ground(d, (140, 100, 50), a); d.ellipse([200, 1200, 700, 1290], fill=(40, 30, 25, int(255 * a)))
        drops(d, t, a, (255, 220, 160), speed=180, n=24, stop_y=1200, w=12, L=26)
    pill(d, "IT RAINS METHANE", 1380, fade(t, T("methane") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        planet(d, 540, 900, 380, (60, 110, 230), a, bands=[(-150, 30, (80, 140, 240)), (90, 40, (50, 90, 200))])
        if t > T("diamonds") - 0.5:
            for j in range(10): emo("💎", 330 + (j * 53) % 420, 700 + ((j * 97) + (t - T("diamonds")) * 160) % 420, 70, a * ease((t - T("diamonds") + 0.5) / 0.5))
    pill(d, "DIAMOND RAIN?", 1380, fade(t, T("diamonds") - 0.2, STOPS[4][0] - 0.2), (150, 220, 255))
    a = seg(4, t)
    if a:
        planet(d, 540, 860, 340, (30, 80, 220), a, bands=[(-120, 26, (50, 110, 240)), (100, 30, (25, 60, 190))])
        if t > T("glass") - 0.3:
            for j in range(26):
                x = (j * 173 + (t - T("glass")) * 1400) % 1300 - 100; y = 520 + (j * 61) % 700
                poly(d, [(0, -10), (40, 0), (0, 10)], x, y, 1, (230, 245, 255, int(230 * a)))
    pill(d, "SIDEWAYS GLASS RAIN", 1380, fade(t, T("glass") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        circ(d, 540, 860, 360, fill=(30, 20, 30, int(255 * a)))
        d.pieslice([180, 500, 900, 1220], 90, 270, fill=(255, 120, 40, int(255 * a))); glow(d, 380, 860, 120, (255, 200, 80), a * 0.6)
        if t > T("rains", "melted") - 0.6:
            for j in range(14):
                x = 600 + (j * 67) % 260; y = 560 + ((j * 131) + (t - T("night")) * 220) % 600
                circ(d, x, y, 10, fill=(255, 150, 50, int(255 * a))); glow(d, x, y, 10, (255, 120, 40), a)
    pill(d, "IT RAINS MELTED IRON", 1380, fade(t, T("rains", "melted") - 0.2, DUR + 1), (239, 68, 68))
