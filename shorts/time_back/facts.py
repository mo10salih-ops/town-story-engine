# The Further Back In Time You Go, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "YEARS AGO"
def FMT(v):
    if v < 1e6: return "{:,}".format(int(round(v, -1) if v > 100 else round(v)))
    if v < 1e9: return "{:,} million".format(int(round(v / 1e6)))
    return "{:.1f} billion".format(v / 1e9)
STOPS = [(T("two", "thousand"), 2000), (T("four", "thousand", "five"), 4500), (T("three", "hundred", "thousand"), 3e5),
         (T("sixty", "six"), 66e6), (T("four", "and", "a", "half"), 4.5e9), (T("thirteen"), 13.8e9)]
BG0, BG1 = ((120, 90, 60), (50, 35, 20)), ((10, 5, 20), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 225, 170), 1, False, False, False, 0.95
YELLOW = {"rome", "romans", "concrete", "pyramid", "cleopatra", "iphone", "mammoths", "humans", "asteroid", "dinosaurs", "t",
          "rex", "stegosaurus", "earth", "mars", "moon", "big", "bang", "atom", "thousand", "million", "billion"}
RED = {"weirder", "alive", "wipes", "smashed", "nobody", "before"}
SFX = [[T("dinosaurs"), "thud", 1.0], [T("smashed"), "thud", 0.9], [T("big", "bang"), "whoosh", 1.0], [T("nobody"), "ui_glitch", 0.5]]

def timeline(d, a, marks, hi):
    """marks: (x 0..1, label); hi: index of the highlighted mark"""
    d.line([(200, 1000), (880, 1000)], fill=(255, 255, 255, int(220 * a)), width=8)
    for k, (x, lab) in enumerate(marks):
        px = 200 + 680 * x; c = (250, 204, 21) if k == hi else (255, 255, 255)
        circ(d, px, 1000, 18, fill=c + (int(255 * a),))
        d.text((px, 1060), lab, font=font(34), fill=c + (int(255 * a),), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))

def facts(d, t):
    a = fade(t, -1, T("two", "thousand") - 0.1)
    if a:                                                          # a clock spinning backwards
        circ(d, W / 2, 820, 260, outline=(255, 240, 210, int(255 * a)), width=16)
        for ang, L in ((-t * 9, 200), (-t * 2, 130)):
            d.line([(W / 2, 820), (W / 2 + L * math.sin(ang), 820 - L * math.cos(ang))], fill=(255, 240, 210, int(255 * a)), width=14)
    a = fade(t, T("rome") - 0.3, T("four", "thousand", "five") - 0.2)
    if a:
        c = (235, 228, 210, int(255 * a))
        d.polygon([(W / 2 - 380, 640), (W / 2, 460), (W / 2 + 380, 640)], fill=c)
        for k in range(6): d.rectangle([W / 2 - 330 + k * 125, 660, W / 2 - 290 + k * 125, 960], fill=c)
        d.rectangle([W / 2 - 400, 960, W / 2 + 400, 1010], fill=c)
    pill(d, "STILL STANDING TODAY", 1180, fade(t, T("still") - 0.1, T("four", "thousand", "five") - 0.2))
    a = fade(t, T("great", "pyramid") - 0.4, T("mammoths") - 0.3)
    if a:
        d.polygon([(W / 2 - 400, 900), (W / 2, 450), (W / 2 + 400, 900)], fill=(222, 184, 120, int(255 * a)))
        d.polygon([(W / 2, 450), (W / 2 + 400, 900), (W / 2 + 60, 900)], fill=(186, 146, 88, int(255 * a)))
        if t > T("cleopatra") - 0.3:
            timeline(d, a * ease((t - T("cleopatra") + 0.3) / 0.4), [(0, "PYRAMID"), (0.554, "CLEOPATRA"), (1, "iPHONE")], 1)
    pill(d, "CLOSER TO THE iPHONE", 1180, fade(t, T("iphone") - 0.1, T("mammoths") - 0.3))
    a = fade(t, T("mammoths") - 0.3, T("three", "hundred", "thousand") - 0.2)
    if a:
        c = (120, 78, 50, int(255 * a)); cx, cy = W / 2, 820
        for x in (-150, -70, 80, 160): d.rectangle([cx + x - 28, cy + 60, cx + x + 28, cy + 230], fill=c)
        d.ellipse([cx - 230, cy - 150, cx + 210, cy + 140], fill=c)
        circ(d, cx + 210, cy - 90, 110, fill=c)
        d.line([(cx + 290, cy - 40), (cx + 320, cy + 80), (cx + 290, cy + 200)], fill=c, width=40)
        d.arc([cx + 180, cy - 40, cx + 400, cy + 160], 300, 90, fill=(245, 240, 225, int(255 * a)), width=22)
    pill(d, "STILL ALIVE", 1180, fade(t, T("alive") - 0.1, T("three", "hundred", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("first") - 0.3, T("sixty", "six") - 0.2)
    if a:
        glow(d, W / 2, 920, 160, (255, 170, 60), a)
        for k in range(5):
            fx = W / 2 + (k - 2) * 36; fh = 200 + 60 * math.sin(t * 9 + k * 2)
            d.polygon([(fx - 40, 1000), (fx, 1000 - fh), (fx + 40, 1000)], fill=(255, 150 - k * 10, 40, int(230 * a)))
        c = (30, 22, 18, int(255 * a))
        for x in (-300, 300):
            circ(d, W / 2 + x, 640, 55, fill=c); d.rounded_rectangle([W / 2 + x - 60, 700, W / 2 + x + 60, 1000], radius=40, fill=c)
    a = fade(t, T("asteroid") - 0.4, T("t", "rex") - 0.2)
    if a:
        k = ease((t - T("asteroid") + 0.4) / (T("dinosaurs") - T("asteroid") + 0.4))
        x, y = 200 + k * 500, 350 + k * 600
        d.polygon([(x - 60, y - 40), (x - 420, y - 430), (x + 40, y - 60)], fill=(255, 140, 40, int(200 * a)))
        circ(d, x, y, 80, fill=(110, 90, 80, int(255 * a)))
        if t > T("dinosaurs"):
            r = (t - T("dinosaurs")) * 1400
            circ(d, 700, 950, r, fill=(255, 230, 170, int(255 * a * max(0, 1 - r / 1400))))
    a = fade(t, T("t", "rex") - 0.3, T("four", "and", "a", "half") - 0.2)
    if a: timeline(d, a, [(0, "STEGOSAURUS"), (0.553, "T-REX"), (1, "US")], 1)
    pill(d, "T-REX: CLOSER TO US", 1180, fade(t, T("closer", n=1) - 0.1, T("four", "and", "a", "half") - 0.2))
    a = fade(t, T("earth", "is", "born") - 0.3, T("thirteen") - 0.2)
    if a:
        planet(d, W / 2, 860, 260, (200, 70, 30), a, spots=[(-80, -60, 60, (255, 160, 40)), (90, 70, 80, (120, 30, 20)), (40, -140, 40, (255, 190, 60))])
        ts = T("smashed")
        if t > ts - 1.0:
            k = ease((t - ts + 1.0) / 1.0)
            circ(d, 120 + k * 560, 420 + k * 260, 130, fill=(150, 110, 90, int(255 * a * (1 if t < ts + 0.2 else 0))))
            if t > ts: glow(d, W / 2 + 160, 700, 80 + (t - ts) * 150, (255, 230, 160), a * max(0, 1 - (t - ts) / 0.6), 1.6)
        if t > T("moon") - 0.3: planet(d, W / 2 + 330, 520, 70, (190, 190, 200), a * ease((t - T("moon") + 0.3) / 0.4))
    a = fade(t, T("big", "bang") - 0.3, T("nobody") - 0.2)
    if a:
        r = 60 + (t - T("big", "bang") + 0.3) * 700
        k = t - T("big", "bang") + 0.3
        glow(d, W / 2, 820, 60 + 140 * ease(k / 0.4), (255, 255, 240), a * max(0, 1 - k / 1.0), 1.6)
        circ(d, W / 2, 820, 50 * max(0, 1 - k / 1.5), fill=(255, 255, 255, int(255 * a)))
        rs2 = np.random.RandomState(5)
        for _ in range(80):
            ang, sp = rs2.uniform(0, 2 * math.pi), rs2.uniform(0.3, 1)
            circ(d, W / 2 + math.cos(ang) * r * sp, 820 + math.sin(ang) * r * sp, 7, fill=(rs2.randint(150, 255), rs2.randint(120, 255), 255, int(255 * a)))
    pill(d, "SMALLER THAN AN ATOM", 1180, fade(t, T("atom") - 0.1, T("nobody") - 0.2))
    q = fade(t, T("nobody") - 0.1, DUR + 1)
    if q: d.text((W / 2, 820), "?", font=font(420), fill=(239, 68, 68, int(255 * q)), anchor="mm", stroke_width=20, stroke_fill=(0, 0, 0, int(255 * q)))
