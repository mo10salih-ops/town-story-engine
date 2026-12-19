# How High Could You Jump On Other Worlds. Runs inside shorts/make_short.py.
LABEL = "JUMP HEIGHT"
START, EPS = 0.5, 0.01
FMT = lambda v: "FOREVER" if v > 3e5 else "%.1f KM" % (v / 1000) if v >= 1000 else "%d CM" % round(v * 100) if v < 1 else "%.1f M" % v
STOPS = [(T("twenty", "centimeters"), 0.2), (T("one", "point", "three"), 1.3), (T("three", "meters", n=1), 3.0), (T("eight", "meters"), 8.0),
         (T("over", "two", "kilometers"), 2700), (T("and", "then", "a", "comet"), 1e6)]
BG0, BG1 = ((40, 50, 110), (15, 20, 50)), ((3, 3, 12), (0, 0, 3))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (235, 235, 255), 0, False, False, False, 1.0
YELLOW = {"jupiter", "mars", "moon", "pluto", "deimos", "comet", "fence", "kangaroos", "seconds", "house"}
RED = {"scary", "never", "float"}
SFX = [[T("never", "come") - 0.1, "ui_glitch", 0.6]]

def jumper(d, x, ground, h, a, scale=1.0):
    """a person whose jump height h (px) bobs with time"""
    emo("🧍", x, ground - 110 * scale - h, 220 * scale, a)

def hop(t, t0, period):          # 0..1..0 parabola, repeating
    p = ((t - t0) % period) / period; return 4 * p * (1 - p)

def facts(d, t):
    a = seg(-1, t)
    if a:
        d.rectangle([0, 1250, W, H], fill=(70, 150, 70, int(255 * a)))
        jumper(d, 540, 1250, 80 * hop(t, 0.2, 1.0), a)
    a = seg(0, t)
    if a:
        planet(d, 540, 2200, 1250, (200, 150, 100), a, bands=[(-1180, 30, (170, 110, 70)), (-1100, 25, (220, 180, 130))])
        jumper(d, 540, 960, 30 * hop(t, STOPS[0][0], 0.8), a, 0.9)
    pill(d, "2.5x HEAVIER", 1380, fade(t, T("two", "and", "a", "half") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a:
        d.rectangle([0, 1250, W, H], fill=(190, 90, 50, int(255 * a)))
        for x in range(360, 720, 40): d.rectangle([x, 1110, x + 22, 1250], fill=(140, 100, 70, int(255 * a)))
        d.rectangle([340, 1140, 740, 1160], fill=(140, 100, 70, int(255 * a)))
        jumper(d, 540, 1250, 420 * hop(t, STOPS[1][0], 1.6), a)
    a = seg(2, t)
    if a:
        d.rectangle([0, 1250, W, H], fill=(170, 170, 175, int(255 * a)))
        for cx, r in ((200, 60), (760, 90), (520, 40)): d.ellipse([cx - r, 1290, cx + r, 1290 + r * 0.4], fill=(130, 130, 135, int(255 * a)))
        earth(d, 850, 430, 70, a)
        jumper(d, 540, 1250, 700 * hop(t, STOPS[2][0], 3.9), a)
    pill(d, "4 SECONDS IN THE AIR", 1380, fade(t, T("four", "whole") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        d.rectangle([0, 1250, W, H], fill=(225, 210, 190, int(255 * a)))
        d.rectangle([640, 900, 960, 1250], fill=(150, 90, 70, int(255 * a))); poly(d, [(-180, 0), (0, -150), (180, 0)], 800, 900, 1, (110, 60, 50, int(255 * a)))
        k = hop(t, STOPS[3][0], 4.0)
        emo("🧍", 300 + 500 * min(1, ((t - STOPS[3][0]) % 4.0) / 2), 1140 - 780 * k, 200, a)
    pill(d, "ONTO THE ROOF OF A HOUSE", 1380, fade(t, T("roof") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        poly(d, [(-420, 80), (-300, -60), (0, -110), (330, -40), (420, 90), (100, 160), (-250, 140)], 540, 1500, 1.4, (150, 130, 115, int(255 * a)))
        planet(d, 880, 420, 110, (200, 90, 50), a)
        k = ease((t - STOPS[4][0]) / 3.0)
        emo("🧍", 540, 1250 - 950 * k, 200 * (1 - 0.75 * k), a)
    pill(d, "1 HOUR TO LAND", 1380, fade(t, T("half", "an", "hour") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        poly(d, [(-200, 30), (-120, -90), (0, -40), (90, -120), (210, -20), (160, 80), (0, 110), (-150, 90)], 540, 1300, 1.6, (90, 85, 85, int(255 * a)))
        k = ease((t - T("float")) / 4.0)
        emo("🧍", 540 + 150 * k, 1080 - 900 * k, 200 * (1 - 0.8 * k), a, rot=k * 160)
    pill(d, "GONE FOREVER", 1380, fade(t, T("never", "come") - 0.2, DUR + 1), (239, 68, 68))
