# The Bigger The Snake, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "LENGTH"
START = 0.02
FMT = lambda v: "%d CM" % round(v * 100) if v < 1 else ("%.2f" % v).rstrip("0").rstrip(".") + " M"
STOPS = [(T("ten", "centimeters"), 0.1), (T("two", "and", "a", "half"), 2.5), (T("five", "point", "eight"), 5.8), (T("seven", "point", "six"), 7.67), (T("thirteen", "meters"), 13)]
BG0, BG1 = ((110, 150, 90), (55, 85, 40)), ((16, 24, 8), (4, 6, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 255, 210), 0, False, False, False, 0.85
YELLOW = {"threadsnake", "coin", "mamba", "cobra", "python", "medusa", "giraffe", "titanoboa", "crocodiles", "car", "jog"}
RED = {"scarier", "venomous", "fastest"}
SFX = [[T("titanoboa") - 0.1, "thud", 1.0], [T("crocodiles") - 0.1, "punch", 0.8]]

def snake(d, x0, y, L, th, col, t, amp=40, sp=3.0, a=1):
    n = 40; pts = [(x0 + L * i / n, y + amp * math.sin(i / n * 8 + t * sp)) for i in range(n + 1)]
    d.line(pts, fill=col + (int(255 * a),), width=int(th)); hx, hy = pts[-1]
    circ(d, hx, hy, th * 0.8, fill=col + (int(255 * a),)); circ(d, hx + th * 0.3, hy - th * 0.3, max(3, th * 0.15), fill=(255, 255, 255, int(255 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🐍", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        emo("🪙", 540, 860, 420, a)
        pts = [(540 + math.cos(u * 12) * (20 + 70 * u), 860 + math.sin(u * 12) * (20 + 70 * u)) for u in (i / 60 for i in range(61))]
        d.line(pts, fill=(90, 60, 40, int(255 * a)), width=12)
    pill(d, "IT FITS ON A COIN", 1380, fade(t, T("coin") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        x = -800 + ((t - STOPS[1][0]) * 500) % 1900
        snake(d, x, 1000, 750, 34, (130, 130, 135), t, 50, 9, a)
        if t > T("jog") - 0.4: emo("🏃", 860, 700, 220, a)
    pill(d, "FASTER THAN YOU CAN JOG", 1380, fade(t, T("jog") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        snake(d, 60, 1200, 380, 40, (120, 100, 50), t, 20, 2, a)
        d.line([(440, 1200), (460, 760)], fill=(120, 100, 50, int(255 * a)), width=44)
        d.ellipse([380, 640, 540, 820], fill=(140, 115, 60, int(255 * a))); circ(d, 440, 700, 8, fill=(20, 20, 20, int(255 * a))); circ(d, 480, 700, 8, fill=(20, 20, 20, int(255 * a)))
        emo("🧍", 760, 1200 - 230, 460, a)
    pill(d, "IT CAN LOOK YOU IN THE EYE", 1380, fade(t, T("eye") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        snake(d, 40, 1000, 1000, 46, (170, 140, 80), t, 90, 2, a)
        if t > T("giraffe") - 0.4: emo("🦒", 870, 680, 380, a)
    pill(d, "LONGER THAN A GIRAFFE IS TALL", 1380, fade(t, T("giraffe") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        d.rectangle([0, 1100, W, 1340], fill=(50, 70, 40, int(255 * a)))
        snake(d, -100, 860, 1250, 120, (70, 90, 50), t, 120, 1.2, a)
        if t > T("car") - 0.4: emo("🚗", 280, 1200, 220, a)
        if t > T("crocodiles") - 0.4: emo("🐊", 800, 1220, 240, a)
    pill(d, "AS HEAVY AS A CAR", 1380, fade(t, T("car") - 0.2, T("crocodiles") - 0.4))
    pill(d, "IT MAY HAVE EATEN CROCODILES", 1380, fade(t, T("crocodiles") - 0.4, DUR + 1), (239, 68, 68))
