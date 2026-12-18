# The Closer You Get To The Sun, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "DISTANCE TO THE SUN"
START = 1.496e8
FMT = lambda v: "{:,} km".format(int(round(v, -3) if v > 1e5 else round(v)))
STOPS = [(T("one", "hundred", "fifty"), 1.496e8), (T("one", "hundred", "eight"), 1.08e8), (T("fifty", "eight"), 5.8e7),
         (T("six", "million"), 6.1e6), (T("one", "million", "kilometers"), 1e6), (T("zero", "kilometers"), 0)]
BG0, BG1 = ((20, 20, 50), (10, 8, 25)), ((210, 110, 30), (150, 40, 10))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 230, 180), 0, False, False, False, 1.0
YELLOW = {"earth", "eight", "minutes", "venus", "day", "year", "mercury", "parker", "probe", "shield", "corona", "surface", "core",
          "light", "sunlight", "cities", "million", "degrees"}
RED = {"scarier", "nobody", "hotter", "escape"}
SFX = [[T("corona"), "whoosh", 0.6], [T("cities"), "ding", 0.5]]

def facts(d, t):
    p = prog(t); r = 40 + 760 * p ** 2.2; cy = 360 + 300 * p
    if t < T("core") - 0.2:
        if t > T("corona") - 0.3:
            for k in range(24):
                ang = k * math.pi / 12 + t * 0.1; L = r * (1.25 + 0.25 * math.sin(t * 3 + k * 1.7))
                d.line([(W / 2 + math.cos(ang) * r, cy + math.sin(ang) * r), (W / 2 + math.cos(ang) * L, cy + math.sin(ang) * L)], fill=(255, 240, 200, 120), width=10)
        glow(d, W / 2, cy, r, (255, 190, 60), 1, 1.5)
        circ(d, W / 2, cy, r, fill=(255, 210, 80, 255))
        if p > 0.8:
            rs2 = np.random.RandomState(2)
            for _ in range(60):
                x, y = rs2.uniform(0, W), rs2.uniform(0, H)
                circ(d, x, y, 30 * (1 + 0.3 * math.sin(t * 3 + x)), fill=(255, 170, 50, 90))
    a = fade(t, T("earth") - 0.3, T("one", "hundred", "eight") - 0.2)
    if a: earth(d, W / 2, 1050, 110, a)
    pill(d, "SUNLIGHT: 8 MINUTES OLD", 1250, fade(t, T("eight", "minutes") - 0.1, T("one", "hundred", "eight") - 0.2))
    a = fade(t, T("venus") - 0.3, T("fifty", "eight") - 0.2)
    if a: planet(d, W / 2, 1050, 110, (230, 180, 90), a, bands=[(-40, 16, (245, 205, 120)), (30, 18, (210, 150, 70))])
    pill(d, "1 DAY IS LONGER THAN 1 YEAR", 1250, fade(t, T("longer") - 0.2, T("fifty", "eight") - 0.2))
    a = fade(t, T("mercury") - 0.3, T("six", "million") - 0.2)
    if a:
        planet(d, W / 2, 1050, 100, (170, 160, 150), a, spots=[(-30, -30, 18, (140, 130, 120))])
        d.chord([W / 2 - 100, 950, W / 2 + 100, 1150], 270, 90, fill=(30, 30, 40, int(220 * a)))
    pill(d, "400 °C DAY, -170 °C NIGHT", 1250, fade(t, T("night") - 0.3, T("six", "million") - 0.2))
    a = fade(t, T("parker") - 0.3, T("one", "million", "kilometers") - 0.2)
    if a:
        cx, cy2 = W / 2, 1100
        d.ellipse([cx - 160, cy2 - 40, cx + 160, cy2 + 10], fill=(240, 240, 235, int(255 * a)))
        d.rectangle([cx - 60, cy2, cx + 60, cy2 + 130], fill=(150, 150, 160, int(255 * a)))
        d.line([(cx - 160, cy2 + 70), (cx - 60, cy2 + 70)], fill=(60, 90, 160, int(255 * a)), width=26)
        d.line([(cx + 60, cy2 + 70), (cx + 160, cy2 + 70)], fill=(60, 90, 160, int(255 * a)), width=26)
    pill(d, "SHIELD: OVER 1,000 °C", 1320, fade(t, T("shield") - 0.2, T("room") - 0.3), (239, 68, 68))
    pill(d, "BEHIND IT: ROOM TEMPERATURE", 1320, fade(t, T("room") - 0.3, T("one", "million", "kilometers") - 0.2))
    pill(d, "OVER 1,000,000 °C", 1250, fade(t, T("corona") - 0.1, T("nobody") - 0.3), (239, 68, 68))
    pill(d, "NOBODY KNOWS WHY", 1250, fade(t, T("nobody") - 0.1, T("zero", "kilometers") - 0.2), (239, 68, 68))
    pill(d, "5,500 °C", 1250, fade(t, T("zero", "kilometers") + 0.6, T("core") - 0.2), (255, 255, 255), 96)
    a = fade(t, T("core") - 0.3, DUR + 1)
    if a:
        for rr, c in ((520, (255, 170, 40)), (360, (255, 210, 80)), (190, (255, 245, 200))):
            circ(d, W / 2, 820, rr, fill=c + (int(255 * a),))
        k = ease((t - T("light") + 0.2) / 3.0); rs2 = np.random.RandomState(4)
        x, y, pts = W / 2, 820, [(W / 2, 820)]
        for i in range(int(160 * k)):
            ang = rs2.uniform(0, 2 * math.pi); x += math.cos(ang) * 26 + 3.2; y += math.sin(ang) * 26
            pts.append((x, y))
        if len(pts) > 1: d.line(pts, fill=(255, 255, 255, int(255 * a)), width=5)
    pill(d, "100,000+ YEARS TO ESCAPE", 1450 - 100, fade(t, T("escape") - 0.2, T("skin") - 0.3), (239, 68, 68))
    pill(d, "OLDER THAN THE FIRST CITIES", 1350, fade(t, T("cities") - 0.3, DUR + 1))
