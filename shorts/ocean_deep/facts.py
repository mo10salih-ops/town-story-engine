# The Deeper You Go, The Creepier The Ocean Gets (part 1). Runs inside shorts/make_short.py.
STOPS = [(T("two", "hundred"), 200), (T("one", "thousand"), 1000), (T("two", "thousand"), 2000),
         (T("four", "thousand"), 4000), (T("eleven", "thousand"), 10935)]
YELLOW = {"ocean", "creepier", "shark", "america", "greenland", "four", "hundred", "years", "washington", "squid", "eyes",
          "dinner", "plates", "lakes", "bottom", "bloop", "mariana", "trench", "thousand", "mars", "quarter", "sunlight", "loud"}
RED = {"pitch", "black", "forever", "toxic", "never", "crush", "creepiest", "found", "probably", "gone"}
SFX = [[T("bloop"), "thud", 0.9], [T("crush"), "thud", 0.8], [T("found") - 0.9, "ui_glitch", 0.5]]

def shark(d, cx, cy, s, a, t):
    col = (66, 86, 92, int(255 * a))
    sw = math.sin(t * 2.2) * 12
    poly(d, [(-200, 0), (-120, -35), (0, -55), (120, -42), (200, -12), (222, 6), (190, 26), (100, 40), (0, 46), (-120, 30)], cx, cy, s, col)
    poly(d, [(-10, -50), (35, -115), (65, -44)], cx, cy, s, col)
    poly(d, [(-190, 0), (-265, -75 + sw), (-238, 0), (-265, 62 + sw)], cx, cy, s, col)
    poly(d, [(40, 30), (-5, 95), (85, 36)], cx, cy, s, col)
    circ(d, cx + 165 * s, cy - 12 * s, 7, fill=(150, 230, 210, int(200 * a)))

def squid(d, cx, cy, s, a, t):
    col = (120, 30, 40, int(235 * a))
    poly(d, [(-300, 0), (-260, -40), (-120, -70), (40, -60), (70, 0), (40, 60), (-120, 70), (-260, 40)], cx, cy, s, col)
    poly(d, [(-300, 0), (-360, -60), (-330, 0), (-360, 60)], cx, cy, s, col)
    for k in range(8):
        y0 = -45 + k * 13
        pts = [(cx + (60 + j * 30) * s, cy + (y0 + math.sin(t * 2 + j * 0.6 + k) * (6 + j * 2.5) + (y0 * j * 0.08)) * s) for j in range(10 if k in (3, 4) else 7)]
        d.line(pts, fill=col, width=max(3, int(12 * s)))
    r = 34 * s; ey = cy - 10 * s
    circ(d, cx, ey, r * 1.8, fill=(120, 200, 255, int(36 * a * (0.75 + 0.25 * math.sin(t * 3)))))
    circ(d, cx, ey, r, fill=(220, 240, 255, int(255 * a)))
    circ(d, cx, ey, r * 0.5, fill=(10, 10, 20, int(255 * a)))

def facts(d, t):
    a = fade(t, T("shark") - 0.3, T("one", "thousand") - 0.2)
    if a: shark(d, -300 + (t - T("shark") + 0.3) * 120, 820, 2.0, a, t)
    pill(d, "UP TO ~400 YEARS", 1160, fade(t, T("four", "hundred"), T("one", "thousand") - 0.2))
    pill(d, "BORN BEFORE 1776?", 1270, fade(t, T("washington") - 0.2, T("one", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("squid") - 0.3, T("two", "thousand") - 0.2)
    if a: squid(d, 560 - (t - T("squid")) * 25, 820, 1.25, a, t)
    pill(d, "EYES = DINNER PLATES", 1160, fade(t, T("plates") - 0.3, T("two", "thousand") - 0.2))
    a = fade(t, T("lakes") - 0.4, T("four", "thousand") - 0.2)
    if a:
        d.polygon([(0, 1080), (300, 1040), (700, 1060), (W, 1030), (W, H), (0, H)], fill=(22, 18, 16, int(255 * a)))
        sh = math.sin(t * 2) * 6
        d.ellipse([170, 1040 + sh, 910, 1170 - sh], fill=(40, 170, 170, int(200 * a)))
        d.ellipse([260, 1070, 820, 1110], fill=(140, 240, 230, int(80 * a)))
        tn = T("never")
        fa = a * (1 if t < tn + 0.4 else max(0, 1 - (t - tn - 0.4) / 0.4))
        if fa: fish(d, 120 + min(1, (t - T("salty") + 0.2) / 2.5) * 420, 900 + max(0, t - tn) * 260, 2.2, fa)
    pill(d, "NEVER SWIMS OUT", 1300, fade(t, T("never"), T("four", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("microphones") - 0.3, T("eleven", "thousand") - 0.4)
    if a:
        tb = T("bloop")
        for k in range(6):
            r = ((t * 260 + k * 140) % 840)
            circ(d, W / 2, 820, r, outline=(120, 200, 255, int(160 * a * (1 - r / 840))), width=6)
        amp = 30 + (160 if tb - 0.1 < t < tb + 0.9 else 0) * math.exp(-max(0, t - tb) * 2)
        d.line([(x, 820 + math.sin(x / 24 + t * 14) * amp * math.sin(x / W * math.pi)) for x in range(0, W + 1, 12)], fill=(200, 235, 255, int(230 * a)), width=6)
    pill(d, "THE BLOOP · 1997", 1160, fade(t, T("bloop") - 0.1, T("eleven", "thousand") - 0.4), size=74)
    a = fade(t, T("eleven", "thousand") - 0.2, T("creepiest") - 0.3)
    if a:
        d.polygon([(0, 700), (330, 760), (470, 1450), (610, 1450), (750, 760), (W, 700), (W, H), (0, H)], fill=(12, 14, 18, int(255 * a)))
        pill(d, "MARIANA TRENCH", 560, a, (200, 230, 255), 60)
    pill(d, "1,000x PRESSURE", 1160, fade(t, T("pressure"), T("crush") - 0.15))
    a = fade(t, T("crush") - 0.4, T("things") - 0.1)
    if a:
        h = 300 * (1 - 0.55 * ease((t - T("crush")) / 0.25)); cx = W / 2
        d.rounded_rectangle([cx - 95, 1000 - h, cx + 95, 1000], radius=26, fill=(200, 205, 215, int(255 * a)))
        d.rectangle([cx - 95, 1000 - h * 0.65, cx + 95, 1000 - h * 0.35], fill=(220, 38, 38, int(255 * a)))
    a = fade(t, T("things") - 0.2, T("creepiest") - 0.3)
    if a: fish(d, 300 + (t - T("things")) * 160, 1250, 1.3, a, (150, 255, 220))
    a = fade(t, T("mapped") - 0.3, T("mars") - 0.1)
    if a:
        d.rounded_rectangle([140, 780, 940, 880], radius=24, outline=(255, 255, 255, int(220 * a)), width=6)
        d.rounded_rectangle([152, 792, 152 + 776 * 0.25 * ease((t - T("mapped")) / 0.8), 868], radius=18, fill=(250, 204, 21, int(255 * a)))
        pill(d, "ONLY ~25% MAPPED", 1000, a)
    a = fade(t, T("mars") - 0.15, T("found") - 0.6)
    if a:
        circ(d, W / 2, 820, 230, fill=(196, 88, 52, int(255 * a)))
        for ox, oy, cr in ((-80, -60, 40), (70, 40, 55), (-30, 110, 28), (110, -110, 24)):
            circ(d, W / 2 + ox, 820 + oy, cr, fill=(150, 62, 38, int(255 * a)))
    eye(d, t, T("found") - 0.9)

def eye(d, t, te, cy=820):
    """something opens a yellow eye in the dark at te, and blinks once"""
    if t <= te: return
    op = ease((t - te) / 0.6) * (1 - 0.9 * max(0, math.sin((t - te - 1.6) * 6)) * (te + 1.6 < t < te + 1.6 + math.pi / 6))
    ew, eh = 300, 120 * op
    if eh > 1:
        d.ellipse([W / 2 - ew - 60, cy - eh - 60, W / 2 + ew + 60, cy + eh + 60], fill=(255, 200, 40, 30))
        d.chord([W / 2 - ew, cy - eh, W / 2 + ew, cy + eh], 0, 360, fill=(240, 190, 30, 255))
        d.ellipse([W / 2 - 22, cy - min(eh, 110), W / 2 + 22, cy + min(eh, 110)], fill=(5, 5, 5, 255))
