# The Older It Gets, The Creepier It Gets. Runs inside shorts/make_short.py.
LABEL = "AGE"
def FMT(v):
    if v >= 5e11: return "FOREVER?"
    if v < 1e6: return "{:,} years".format(int(round(v)))
    if v < 1e9: return "{:,} million years".format(int(round(v / 1e6)))
    return "%.0f billion years" % (v / 1e9)
STOPS = [(T("one", "hundred", "twenty", "two"), 122), (T("one", "hundred", "ninety"), 190), (T("five", "hundred", "seven"), 507),
         (T("four", "thousand", "eight"), 4850), (T("nine", "thousand", "five"), 9550), (T("twelve", "billion"), 1.2e10), (T("immortal"), 1e12)]
BG0, BG1 = ((80, 60, 40), (35, 25, 18)), ((10, 5, 30), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 230, 180), 1, False, False, False, 0.95
YELLOW = {"person", "car", "jonathan", "tortoise", "light", "bulb", "clam", "ming", "methuselah", "tree", "pyramid", "tjikko",
          "writing", "star", "universe", "immortal", "jellyfish", "baby"}
RED = {"creepier", "killed", "secret", "never", "die"}
SFX = [[T("killed"), "thud", 0.7], [T("baby"), "sparkle", 0.5]]

def jelly(d, cx, cy, s, a, t):
    c = (190, 140, 255, int(150 * a))
    d.chord([cx - 130 * s, cy - 110 * s, cx + 130 * s, cy + 90 * s], 180, 360, fill=c)
    glow(d, cx, cy - 30 * s, 50 * s, (230, 120, 160), a)
    for k in range(7):
        x = cx + (-100 + k * 33) * s
        d.line([(x + math.sin(t * 3 + k + j) * 12 * s, cy - 10 * s + j * 30 * s) for j in range(8)], fill=(200, 160, 255, int(180 * a)), width=max(2, int(5 * s)))

def facts(d, t):
    a = fade(t, -1, T("one", "hundred", "twenty", "two") - 0.1)
    if a:
        c = (240, 220, 180, int(255 * a)); k = ease(t / 2.5)
        d.polygon([(W / 2 - 200, 560), (W / 2 + 200, 560), (W / 2, 820)], outline=c, width=10)
        d.polygon([(W / 2 - 200, 1080), (W / 2 + 200, 1080), (W / 2, 820)], outline=c, width=10)
        d.polygon([(W / 2 - 150 * (1 - k), 820 - 260 * (1 - k)), (W / 2 + 150 * (1 - k), 820 - 260 * (1 - k)), (W / 2, 820)], fill=(250, 204, 21, int(255 * a)))
        d.polygon([(W / 2 - 200 * k, 1080), (W / 2 + 200 * k, 1080), (W / 2, 1080 - 200 * k)], fill=(250, 204, 21, int(255 * a)))
    a = fade(t, T("person") - 0.3, T("one", "hundred", "ninety") - 0.2)
    if a:
        d.rounded_rectangle([W / 2 - 260, 860, W / 2 + 260, 1060], radius=20, fill=(240, 150, 180, int(255 * a)))
        d.rounded_rectangle([W / 2 - 190, 720, W / 2 + 190, 870], radius=20, fill=(250, 200, 215, int(255 * a)))
        for x in (-110, 0, 110):
            d.rectangle([W / 2 + x - 10, 620, W / 2 + x + 10, 720], fill=(120, 200, 255, int(255 * a)))
            glow(d, W / 2 + x, 600, 14, (255, 200, 80), a, 2); circ(d, W / 2 + x, 600, 12, fill=(255, 220, 90, int(255 * a)))
    pill(d, "BORN BEFORE THE FIRST CAR", 1180, fade(t, T("car") - 0.2, T("one", "hundred", "ninety") - 0.2))
    a = fade(t, T("jonathan") - 0.3, T("five", "hundred", "seven") - 0.2)
    if a:
        cx, cy = W / 2, 860
        for x in (-170, -80, 80, 170): d.rounded_rectangle([cx + x - 30, cy + 40, cx + x + 30, cy + 150], radius=20, fill=(150, 140, 110, int(255 * a)))
        circ(d, cx + 290 + math.sin(t) * 10, cy + 20, 60, fill=(150, 140, 110, int(255 * a)))
        d.chord([cx - 280, cy - 230, cx + 280, cy + 170], 180, 360, fill=(110, 95, 55, int(255 * a)))
        for k in range(5): d.line([(cx - 220 + k * 110, cy - 30), (cx - 180 + k * 90, cy - 160)], fill=(80, 65, 35, int(255 * a)), width=8)
    pill(d, "BORN BEFORE THE LIGHT BULB", 1180, fade(t, T("light") - 0.2, T("five", "hundred", "seven") - 0.2))
    a = fade(t, T("ming") - 0.3, T("four", "thousand", "eight") - 0.2)
    if a:
        for k in range(7):
            d.pieslice([W / 2 - 260, 640, W / 2 + 260, 1040], 180 + k * 25.7, 180 + (k + 1) * 25.7, fill=(225 - k * 8, 205 - k * 8, 175, int(255 * a)), outline=(150, 130, 100, int(255 * a)), width=4)
        d.rectangle([W / 2 - 260, 838, W / 2 + 260, 846], fill=(120, 100, 80, int(255 * a)))
    pill(d, "507 YEARS OLD", 1180, fade(t, T("ming") - 0.1, T("killed") - 0.2))
    pill(d, "KILLED BY ACCIDENT", 1180, fade(t, T("killed") - 0.1, T("four", "thousand", "eight") - 0.2), (239, 68, 68))
    a = fade(t, T("methuselah") - 0.3, T("nine", "thousand", "five") - 0.2)
    if a:
        c = (120, 95, 75, int(255 * a))
        d.polygon([(W / 2 - 80, 1150), (W / 2 - 40, 860), (W / 2 - 160, 640), (W / 2 - 100, 630), (W / 2, 820), (W / 2 + 90, 600), (W / 2 + 150, 620), (W / 2 + 40, 880), (W / 2 + 90, 1150)], fill=c)
        for x, y, r in ((-170, 600, 70), (110, 580, 80), (190, 640, 50)): circ(d, W / 2 + x, y, r, fill=(70, 110, 60, int(255 * a)))
    pill(d, "OLDER THAN THE PYRAMIDS", 1250, fade(t, T("pyramid") - 0.2, T("secret") - 0.3))
    pill(d, "ITS LOCATION IS SECRET", 1250, fade(t, T("secret") - 0.2, T("nine", "thousand", "five") - 0.2), (239, 68, 68))
    a = fade(t, T("sweden") - 0.3, T("twelve", "billion") - 0.2)
    if a:
        d.rectangle([W / 2 - 22, 980, W / 2 + 22, 1150], fill=(110, 80, 60, int(255 * a)))
        for k in range(4):
            y = 980 - k * 120; w = 230 - k * 45
            d.polygon([(W / 2 - w, y), (W / 2, y - 200), (W / 2 + w, y)], fill=(40, 110 + k * 10, 60, int(255 * a)))
    pill(d, "ROOTS OLDER THAN WRITING", 1250, fade(t, T("writing") - 0.3, T("twelve", "billion") - 0.2))
    a = fade(t, T("twelve", "billion") - 0.3, T("immortal") - 0.2)
    if a: glow(d, W / 2, 820, 120, (255, 240, 200), a, 2.4); circ(d, W / 2, 820, 90, fill=(255, 250, 230, int(255 * a)))
    pill(d, "\"OLDER THAN THE UNIVERSE\"", 1180, fade(t, T("universe") - 0.3, T("immortal") - 0.2))
    a = fade(t, T("immortal") - 0.3, DUR + 1)
    if a:
        tb = T("baby"); s = 1.6
        if t > tb - 0.2: s = 1.6 - 1.2 * ease((t - tb + 0.2) / 0.6) + 1.2 * ease((t - tb - 1.2) / 1.5)
        jelly(d, W / 2, 820, s, a, t)
    pill(d, "IT TURNS BACK INTO A BABY", 1250, fade(t, T("baby") - 0.2, T("never") - 0.3))
    pill(d, "IT MIGHT NEVER DIE", 1250, fade(t, T("never") - 0.2, DUR + 1), (239, 68, 68))
