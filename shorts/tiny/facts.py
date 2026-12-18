# The Smaller You Go, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "SIZE"
START, EPS = 1.7, 0.0
def FMT(v):
    for unit, f in (("m", 1), ("mm", 1e-3), ("µm", 1e-6), ("nm", 1e-9), ("pm", 1e-12), ("fm", 1e-15)):
        if v >= f * 0.1:
            x = v / f
            return (("%.2f" % x).rstrip("0").rstrip(".") if x < 10 else "%.0f" % x) + " " + unit
    e = math.floor(math.log10(v))
    return "%.1f x 10^%d m" % (v / 10 ** e, e)
STOPS = [(T("half"), 5e-4), (T("quarter"), 2.5e-4), (T("hundredth"), 1e-5), (T("micrometer"), 1e-6), (T("tenth"), 1e-10),
         (T("even", "smaller"), 1e-15), (T("smallest", "length"), 1.6e-35)]
BG0, BG1 = ((70, 40, 110), (25, 12, 50)), ((10, 0, 25), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (210, 190, 255), 0, False, False, False, 0.9
YELLOW = {"smaller", "tardigrade", "space", "dust", "mites", "millions", "cell", "thirty", "trillion", "bacteria", "atom",
          "sugar", "cube", "nucleus", "stadium", "pea", "planck", "smallest", "millimeter", "micrometer", "nanometer"}
RED = {"weirder", "creepy", "empty", "nothing", "bed", "boiling", "freezing"}
SFX = [[T("sugar"), "ding", 0.5], [T("mostly"), "ui_glitch", 0.5]]

def oval(d, cx, cy, rx, ry, ang, col, w):
    pts = [(cx + rx * math.cos(u) * math.cos(ang) - ry * math.sin(u) * math.sin(ang), cy + rx * math.cos(u) * math.sin(ang) + ry * math.sin(u) * math.cos(ang))
           for u in np.linspace(0, 2 * math.pi, 60)]
    d.line(pts, fill=col, width=w)

def tardigrade(d, cx, cy, s, a, t):
    c, dk = (226, 190, 170, int(255 * a)), (180, 140, 125, int(255 * a))
    for k in range(4):                                             # 8 stubby legs
        for side in (-1, 1):
            x = cx + (-150 + k * 100) * s + math.sin(t * 4 + k) * 6
            d.ellipse([x - 26 * s, cy + 60 * s, x + 26 * s, cy + (120 + side * 0) * s], fill=dk)
    d.rounded_rectangle([cx - 230 * s, cy - 90 * s, cx + 230 * s, cy + 95 * s], radius=int(90 * s), fill=c)
    for k in range(1, 4): d.arc([cx + (-230 + k * 115) * s - 30 * s, cy - 90 * s, cx + (-230 + k * 115) * s + 30 * s, cy + 95 * s], 270, 90, fill=dk, width=int(5 * s))
    circ(d, cx + 215 * s, cy - 10 * s, 34 * s, fill=dk); circ(d, cx + 215 * s, cy - 10 * s, 14 * s, fill=(90, 60, 55, int(255 * a)))
    circ(d, cx + 160 * s, cy - 45 * s, 9 * s, fill=(30, 20, 20, int(255 * a)))

def mite(d, cx, cy, s, a, t):
    c = (235, 215, 195, int(255 * a))
    for k in range(4):
        for side in (-1, 1):
            ang = math.radians(-60 + k * 40) + math.sin(t * 6 + k) * 0.1
            x1, y1 = cx + side * 90 * s * math.cos(ang) * 1.1, cy + 90 * s * math.sin(ang)
            d.line([(cx + side * 60 * s * math.cos(ang), cy + 50 * s * math.sin(ang)), (x1, y1), (x1 + side * 70 * s, y1 + 60 * s)], fill=c, width=int(9 * s))
    d.ellipse([cx - 110 * s, cy - 140 * s, cx + 110 * s, cy + 150 * s], fill=c)
    d.ellipse([cx - 45 * s, cy - 190 * s, cx + 45 * s, cy - 120 * s], fill=(210, 180, 160, int(255 * a)))

def facts(d, t):
    a = fade(t, -1, T("half") - 0.1)
    if a:
        r = 180 + 60 * ease(t / 2)
        circ(d, W / 2, 800, r, outline=(255, 255, 255, int(230 * a)), width=22)
        d.line([(W / 2 + r * 0.72, 800 + r * 0.72), (W / 2 + r * 1.5, 800 + r * 1.5)], fill=(255, 255, 255, int(230 * a)), width=40)
    a = fade(t, T("tardigrade") - 0.3, T("quarter") - 0.2)
    if a: tardigrade(d, W / 2, 820, 1.4, a, t)
    pill(d, "SURVIVES OUTER SPACE", 1180, fade(t, T("outer") - 0.1, T("quarter") - 0.2))
    a = fade(t, T("dust") - 0.3, T("hundredth") - 0.2)
    if a: mite(d, W / 2, 820, 1.5, a, t)
    pill(d, "MILLIONS IN YOUR BED", 1180, fade(t, T("millions") - 0.1, T("hundredth") - 0.2), (239, 68, 68))
    a = fade(t, T("cell") - 0.3, T("micrometer") - 0.2)
    if a:
        circ(d, W / 2, 820, 330, fill=(240, 140, 170, int(110 * a)), outline=(255, 180, 200, int(255 * a)), width=10)
        circ(d, W / 2 + 40, 800, 110, fill=(140, 70, 190, int(255 * a)))
        for ox, oy in ((-180, 120), (150, 180), (-120, -170), (200, -100), (-30, 230)):
            d.ellipse([W / 2 + ox - 40, 820 + oy - 18, W / 2 + ox + 40, 820 + oy + 18], fill=(250, 200, 90, int(220 * a)))
    pill(d, "30 TRILLION OF THEM IN YOU", 1180, fade(t, T("thirty") - 0.1, T("micrometer") - 0.2))
    a = fade(t, T("bacteria") - 0.3, T("tenth") - 0.2)
    if a:
        for k, (ox, oy, vert) in enumerate(((-260, -150, 0), (120, -230, 1), (180, 80, 0), (-200, 160, 1), (-40, 0, 0), (300, 260, 1))):
            x, y = W / 2 + ox + math.sin(t + k) * 15, 820 + oy + math.cos(t * 1.3 + k) * 15
            box = [x - 25, y - 85, x + 25, y + 85] if vert else [x - 85, y - 25, x + 85, y + 25]
            d.rounded_rectangle(box, radius=25, fill=(110, 210, 110, int(240 * a)))
            tail = [(x, y + 85 + j * 14, ) if vert else (x - 85 - j * 14, y) for j in range(6)]
            d.line([(px + (math.sin(t * 8 + j) * 8 if vert else 0), py + (0 if vert else math.sin(t * 8 + j) * 8)) for j, (px, py) in enumerate(tail)], fill=(110, 210, 110, int(240 * a)), width=4)
    pill(d, "AS MANY AS YOUR OWN CELLS", 1180, fade(t, T("many") - 0.1, T("tenth") - 0.2), (239, 68, 68))
    a = fade(t, T("atom") - 0.3, T("sugar") - 0.2)
    if a:
        for k in range(3):
            ang = k * math.pi / 3 + t * 0.2
            oval(d, W / 2, 820, 330, 110, ang, (120, 200, 255, int(220 * a)), 5)
            u = t * 3 + k * 2
            circ(d, W / 2 + 330 * math.cos(u) * math.cos(ang) - 110 * math.sin(u) * math.sin(ang), 820 + 330 * math.cos(u) * math.sin(ang) + 110 * math.sin(u) * math.cos(ang), 16, fill=(150, 230, 255, int(255 * a)))
        for ox, oy, c in ((-12, -8, (239, 68, 68)), (12, 6, (96, 165, 250)), (2, -16, (96, 165, 250)), (-6, 12, (239, 68, 68))):
            circ(d, W / 2 + ox, 820 + oy, 14, fill=c + (int(255 * a),))
    pill(d, "99.9999% EMPTY", 1180, fade(t, T("empty") - 0.1, T("sugar") - 0.2), (239, 68, 68))
    a = fade(t, T("sugar") - 0.3, T("nucleus") - 0.2)
    if a:
        cx, cy, r = W / 2, 820, 170
        d.polygon([(cx - r, cy - r * 0.4), (cx, cy - r * 0.9), (cx + r, cy - r * 0.4), (cx, cy + r * 0.1)], fill=(255, 255, 255, int(255 * a)))
        d.polygon([(cx - r, cy - r * 0.4), (cx, cy + r * 0.1), (cx, cy + r * 1.1), (cx - r, cy + r * 0.6)], fill=(215, 220, 230, int(255 * a)))
        d.polygon([(cx + r, cy - r * 0.4), (cx, cy + r * 0.1), (cx, cy + r * 1.1), (cx + r, cy + r * 0.6)], fill=(185, 190, 205, int(255 * a)))
    pill(d, "ALL 8 BILLION OF US", 1180, fade(t, T("sugar") - 0.1, T("nucleus") - 0.2))
    a = fade(t, T("nucleus") - 0.3, T("smallest", "length") - 0.2)
    if a:
        d.ellipse([W / 2 - 440, 820 - 250, W / 2 + 440, 820 + 250], fill=(120, 120, 135, int(255 * a)))
        d.ellipse([W / 2 - 330, 820 - 170, W / 2 + 330, 820 + 170], fill=(60, 160, 80, int(255 * a)))
        if t > T("pea") - 0.2:
            circ(d, W / 2, 820, 60, outline=(250, 204, 21, 255), width=6); circ(d, W / 2, 820, 8, fill=(130, 255, 90, 255))
    pill(d, "THE NUCLEUS = A PEA", 1180, fade(t, T("pea") - 0.1, T("smallest", "length") - 0.2))
    a = fade(t, T("smallest", "length") - 0.3, T("mostly") - 0.2)
    if a:
        rs2 = np.random.RandomState(int(t * 12))
        for _ in range(60):
            x, y = rs2.randint(0, 12) * 80 + 60, rs2.randint(0, 10) * 80 + 420
            d.rectangle([x, y, x + 76, y + 76], fill=(rs2.randint(80, 255), rs2.randint(0, 120), rs2.randint(120, 255), int(170 * a)))
    pill(d, "SMALLEST LENGTH IN PHYSICS", 1180, fade(t, T("planck") - 0.1, T("mostly") - 0.2))
    a = fade(t, T("mostly") - 0.3, DUR + 1)
    if a: circ(d, W / 2, 820, 300 + 20 * math.sin(t * 2), outline=(255, 255, 255, int(120 * a)), width=4)
    pill(d, "MOSTLY NOTHING", 1180, a, (239, 68, 68), 90)
