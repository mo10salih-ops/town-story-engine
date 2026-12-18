# The Closer You Get To A Black Hole, The Scarier It Gets. Runs inside shorts/make_short.py.
LY = 9.461e12
LABEL = "DISTANCE TO THE BLACK HOLE"
START, EPS = 1.5e17, 0.0
def FMT(v):
    if v >= 1e12: return "{:,} light years".format(int(round(v / LY, -1)))
    return "{:,} km".format(int(round(v))) if v >= 0.5 else "0 km"
STOPS = [(T("one", "thousand", "five"), 1500 * LY), (T("one", "million"), 1e6), (T("one", "thousand", "kilometers"), 1000),
         (T("five", "hundred", "kilometers"), 500), (T("thirty", "kilometers"), 30), (T("inside"), 0.3)]
BG0, BG1 = ((25, 12, 45), (6, 0, 16)), ((0, 0, 0), (12, 0, 4))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 0.75
YELLOW = {"black", "hole", "closest", "ten", "heavier", "light", "bends", "warped", "vacuum", "orbiting", "time", "slow", "slower",
          "noodle", "spaghettification", "event", "horizon"}
RED = {"scarier", "stretched", "no", "return", "nothing", "nobody", "freezing"}
SFX = [[T("spaghettification"), "boing", 0.6], [T("return"), "thud", 0.9], [T("nobody"), "ui_glitch", 0.5]]

def bh(d, cx, cy, r, a, t):
    d.ellipse([cx - r * 2.5, cy - r * 0.6, cx + r * 2.5, cy + r * 0.6], outline=(255, 150, 40, int(255 * a)), width=max(4, int(r * 0.22)))
    glow(d, cx, cy, r * 1.15, (255, 120, 40), a, 1.5)
    circ(d, cx, cy, r, fill=(0, 0, 0, int(255 * a)))
    d.arc([cx - r * 1.05, cy - r * 1.05, cx + r * 1.05, cy + r * 1.05], 0, 360, fill=(255, 220, 150, int(200 * a)), width=max(2, int(r * 0.05)))
    d.arc([cx - r * 2.5, cy - r * 0.6, cx + r * 2.5, cy + r * 0.6], 0, 180, fill=(255, 200, 90, int(255 * a)), width=max(4, int(r * 0.22)))

def facts(d, t):
    p = prog(t); r = 14 + 300 * p ** 1.4
    a = fade(t, -1, T("inside") + 0.2)
    if a:
        if T("bends") - 0.3 < t < T("one", "thousand", "kilometers"):
            for k in range(10):
                ang = k * 0.63 + t * 0.1
                d.arc([W / 2 - r * 3, 820 - r * 3, W / 2 + r * 3, 820 + r * 3], math.degrees(ang), math.degrees(ang) + 18, fill=(230, 230, 255, int(200 * a)), width=5)
        bh(d, W / 2, 820, r, a, t)
    pill(d, "THE CLOSEST ONE WE KNOW", 1180, fade(t, T("closest") - 0.1, T("one", "million") - 0.2))
    pill(d, "IT BENDS LIGHT", 1180, fade(t, T("bends") - 0.1, T("weird") - 0.2))
    pill(d, "IT'S NOT A VACUUM", 1180, fade(t, T("vacuum") - 0.3, T("orbiting") - 0.3), (239, 68, 68))
    pill(d, "EARTH WOULD KEEP ORBITING", 1180, fade(t, T("orbiting") - 0.3, T("one", "thousand", "kilometers") - 0.2))
    a = fade(t, T("time") - 0.3, T("five", "hundred", "kilometers") - 0.2)
    if a:
        spd = max(0.05, 1 - (t - T("time")) * 0.35); ang = 6 * spd * t
        circ(d, W / 2 + 330, 1150, 90, fill=(10, 10, 30, int(230 * a)), outline=(255, 255, 255, int(255 * a)), width=8)
        d.line([(W / 2 + 330, 1150), (W / 2 + 330 + 70 * math.sin(ang), 1150 - 70 * math.cos(ang))], fill=(255, 255, 255, int(255 * a)), width=8)
    pill(d, "TIME SLOWS DOWN", 1320, fade(t, T("time") - 0.1, T("five", "hundred", "kilometers") - 0.2))
    a = fade(t, T("feet") - 0.3, T("thirty", "kilometers") - 0.2)
    if a:
        st = 1 + 1.5 * ease((t - T("feet")) / 3)
        cx, top = W / 2 + 380, 800
        circ(d, cx, top - 40 * st - 40, 34, fill=(255, 230, 200, int(255 * a)))
        d.rounded_rectangle([cx - 30 / st ** 0.5, top - 40 * st, cx + 30 / st ** 0.5, top + 160 * st], radius=10, fill=(96, 165, 250, int(255 * a)))
    pill(d, "SPAGHETTIFICATION", 1300, fade(t, T("spaghettification") - 0.1, T("thirty", "kilometers") - 0.2), (239, 68, 68), 80)
    pill(d, "THE POINT OF NO RETURN", 1180, fade(t, T("point") - 0.1, T("inside") - 0.2), (239, 68, 68))
    a = fade(t, T("inside") - 0.2, DUR + 1, 0.5)
    if a: d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(255 * a)))
    q = fade(t, T("nobody") - 0.1, DUR + 1)
    if q: d.text((W / 2, 820), "?", font=font(420), fill=(239, 68, 68, int(255 * q)), anchor="mm", stroke_width=20, stroke_fill=(0, 0, 0, int(255 * q)))
