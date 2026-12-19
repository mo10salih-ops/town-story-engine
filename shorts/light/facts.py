# The Further You Look, The Further Back In Time You See. Runs inside shorts/make_short.py.
LABEL = "THE LIGHT LEFT THIS LONG AGO"
START = 0.1
FMT = lambda v: "%.1f SECONDS" % v if v < 60 else "%d MINUTES" % round(v / 60) if v < 3600 else "%d HOURS" % round(v / 3600) if v < 86000 else ("1 DAY" if v < 1.5 * 86400 else "%d DAYS" % round(v / 86400)) if v < 3.156e7 else big(v / 3.156e7, " YEARS")
STOPS = [(T("one", "point", "three"), 1.3), (T("eight", "minutes"), 499), (T("one", "day"), 86400), (T("four", "years"), 1.34e8),
         (T("twenty", "six"), 26000 * 3.156e7), (T("two", "and", "a", "half"), 7.9e13), (T("thirteen", "and", "a", "half"), 4.26e17)]
BG0, BG1 = ((40, 50, 100), (15, 18, 45)), ((3, 2, 10), (0, 0, 2))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (240, 240, 255), 0, False, False, False, 0.95
YELLOW = {"moon", "sun", "voyager", "proxima", "centauri", "galaxy", "andromeda", "webb", "ice", "age", "eyes"}
RED = {"vanished", "gone", "species", "baby"}
SFX = [[T("vanished") - 0.1, "ui_glitch", 0.6], [T("gone") - 0.1, "thud", 0.8]]

def beam(d, x0, y0, x1, y1, t, a, sp=1.0):
    for j in range(10):
        u = ((t * sp * 0.4) + j / 10) % 1.0; circ(d, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 7, fill=(255, 250, 200, int(220 * a)))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🔭", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: circ(d, 760, 560, 120, fill=(220, 220, 225, int(255 * a))); earth(d, 300, 1150, 110, a); beam(d, 700, 640, 360, 1060, t, a)
    a = seg(1, t)
    if a:
        tv = T("vanished"); sa = a * (1 - ease((t - tv) / 0.3)) if t > tv else a
        glow(d, 780, 560, 160, (255, 210, 80), sa); circ(d, 780, 560, 160, fill=(255, 215, 80, int(255 * sa))); earth(d, 260, 1180, 90, a)
        beam(d, 700, 660, 320, 1110, t, a if t < tv + 8 else 0)
    pill(d, "YOU WOULDN'T KNOW FOR 8 MINUTES", 1380, fade(t, T("vanished") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        earth(d, 200, 1180, 90, a)
        x, y = 830, 560
        d.line([(x - 120, y), (x + 120, y)], fill=(200, 200, 210, int(255 * a)), width=6); circ(d, x, y + 40, 70, fill=(230, 230, 235, int(255 * a))); circ(d, x, y + 40, 50, fill=(180, 180, 190, int(255 * a)))
        beam(d, 260, 1120, 780, 620, t, a, 0.4)
    pill(d, "A WHOLE DAY FOR A MESSAGE", 1380, fade(t, T("whole", "day") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a: glow(d, 540, 820, 140, (255, 90, 60), a); circ(d, 540, 820, 140, fill=(255, 120, 80, int(255 * a)))
    pill(d, "THE CLOSEST STAR", 1380, fade(t, T("closest") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a:
        for i in range(500):
            kk = i / 500; ang = kk * 12 + (i % 2) * math.pi + t * 0.1; r = 420 * kk
            circ(d, 540 + math.cos(ang) * r, 760 + math.sin(ang) * r * 0.5, 3, fill=(255, 250, 230, int(200 * a)))
        glow(d, 540, 760, 60, (255, 240, 200), a)
        if t > T("ice", "age") - 0.3: emo("🦣", 540, 1150, 260, a * ease((t - T("ice", "age") + 0.3) / 0.4))
    pill(d, "LIGHT FROM THE ICE AGE", 1380, fade(t, T("ice", "age") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        d.ellipse([140, 640, 940, 980], fill=(200, 190, 230, int(70 * a))); d.ellipse([300, 720, 780, 900], fill=(230, 220, 250, int(110 * a)))
        glow(d, 540, 810, 50, (255, 245, 230), a); emo("👁", 540, 1150, 200, a)
    pill(d, "BEFORE OUR SPECIES EXISTED", 1380, fade(t, T("species") - 0.2, STOPS[6][0] - 0.2), (239, 68, 68))
    a = seg(6, t)
    if a:
        for k in range(7):
            ang = k * math.pi / 3; x, y = (540, 780) if k == 6 else (540 + 110 * math.cos(ang), 780 + 110 * math.sin(ang))
            d.regular_polygon((x, y, 58), 6, fill=(230, 180, 60, int(255 * a)))
        g = 1 - ease((t - T("gone") + 0.2) / 0.6) if t > T("gone") - 0.2 else 1
        glow(d, 820, 1130, 20, (255, 80, 60), a * g); circ(d, 820, 1130, 10, fill=(255, 100, 80, int(255 * a * g)))
    pill(d, "THE FARTHEST GALAXY EVER SEEN", 1380, fade(t, T("distant") - 0.2, T("today") - 0.2))
    pill(d, "IT COULD BE GONE", 1380, fade(t, T("today") - 0.2, DUR + 1), (239, 68, 68))
