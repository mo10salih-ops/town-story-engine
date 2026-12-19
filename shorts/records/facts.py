# The Longer It Grows, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "LENGTH"
START, EPS = 0.01, 0.001
FMT = lambda v: "%.1f CM" % (v * 100) if v < 1 else "%.2f M" % v
STOPS = [(T("twenty", "and", "a", "half"), 0.205), (T("two", "point", "seven"), 2.72), (T("five", "point", "three"), 5.33), (T("five", "point", "six"), 5.63), (T("eight", "point", "six"), 8.65)]
BG0, BG1 = ((150, 120, 170), (80, 60, 100)), ((22, 12, 30), (6, 2, 10))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (250, 235, 255), 0, False, False, False, 1.05
YELLOW = {"eyelash", "robert", "wadlow", "beard", "museum", "hair", "china", "fingernails", "lee", "redmond", "thirteen"}
RED = {"weirder", "died", "accident", "lost"}
SFX = [[T("accident") - 0.1, "thud", 0.8]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("📏", 540, 840, 460 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=-30)
    a = seg(0, t)
    if a:
        emo("👁", 540, 900, 420, a)
        k = ease((t - STOPS[0][0] + 0.3) / 1.2)
        d.arc([380, 420, 720 + 200 * k, 900], 200, 300, fill=(30, 20, 20, int(255 * a)), width=10)
    pill(d, "THE LONGEST EYELASH EVER", 1380, fade(t, T("longest", "eyelash") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        ppm = 330; d.line([(0, 1250), (W, 1250)], fill=(255, 255, 255, int(150 * a)), width=4)
        emo("🧍", 380, 1250 - 2.72 * ppm / 2, 2.72 * ppm, a); emo("🧍", 760, 1250 - 1.7 * ppm / 2, 1.7 * ppm, a)
    pill(d, "STILL GROWING WHEN HE DIED", 1380, fade(t, T("still", "growing") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        k = ease((t - STOPS[2][0] + 0.3) / 1.5)
        d.polygon([(470, 520), (610, 520), (560 + 30 * math.sin(t), 520 + 800 * k), (520 + 30 * math.sin(t), 520 + 800 * k)], fill=(120, 80, 50, int(255 * a)))
        emo("🧔", 540, 440, 260, a)
    pill(d, "NOW KEPT IN A MUSEUM", 1380, fade(t, T("museum") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        k = ease((t - STOPS[3][0] + 0.3) / 1.5)
        for j in range(7): d.line([(470 + j * 22, 500), (450 + j * 25 + 20 * math.sin(t + j), 500 + 840 * k)], fill=(120, 85, 60, int(255 * a)), width=14)
        emo("👩", 540, 440, 260, a)
    pill(d, "GROWING SINCE SHE WAS 13", 1380, fade(t, T("thirteen") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        emo("✋", 540, 600, 300, a)
        for j in range(5):
            x0 = 440 + j * 50; pts = []
            for i in range(60):
                u = i / 59; r = 40 + 160 * u; ang = u * 9 + j
                pts.append((x0 + math.cos(ang) * r * 0.6, 760 + u * 420 + math.sin(ang) * r * 0.3))
            d.line(pts, fill=(250, 220, 170, int(255 * a)), width=10)
    pill(d, "NOT CUT FOR NEARLY 30 YEARS", 1380, fade(t, T("cut") - 0.2, T("accident") - 0.4))
    pill(d, "LOST IN A CAR ACCIDENT", 1380, fade(t, T("accident") - 0.4, DUR + 1), (239, 68, 68))
