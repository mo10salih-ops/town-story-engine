# The Bigger The Wave, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "WAVE HEIGHT"
START = 1.0
FMT = lambda v: "{:,} m".format(int(round(v)))
STOPS = [(T("twenty", "five"), 25.6), (T("twenty", "six"), 26.2), (T("forty", "meters"), 40.5), (T("five", "hundred", "twenty"), 524), (T("one", "and", "a", "half"), 1500)]
BG0, BG1 = ((90, 160, 220), (40, 90, 150)), ((14, 20, 40), (4, 6, 14))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 240, 255), -1, False, False, False, 0.9
YELLOW = {"rogue", "wave", "surfed", "portugal", "tsunami", "japan", "building", "lituya", "alaska", "landslide", "tallest", "empire",
          "state", "asteroid", "dinosaurs", "twice", "world", "meters"}
RED = {"scarier", "nowhere", "killed", "nobody"}
SFX = [[T("measured") - 0.2, "thud", 0.6], [T("landslide"), "thud", 0.9], [T("hit", n=1), "thud", 1.0]]

def swell(d, h, a, t, col=(30, 110, 190)):
    base = 1300
    pts = [(x, base - h * math.sin(math.pi * min(1, x / 760)) ** 2 * (1 if x < 760 else max(0, 1 - (x - 760) / 320)) + math.sin(x / 50 + t * 3) * 8) for x in range(0, W + 41, 40)]
    d.polygon([(0, H), (0, base)] + pts + [(W, base), (W, H)], fill=col + (int(255 * a),))
    d.line(pts, fill=(235, 248, 255, int(255 * a)), width=14)
    cx, cy = 380 + h * 0.12, base - h
    d.arc([cx - h * 0.18, cy, cx + h * 0.18, cy + h * 0.36], 200, 340, fill=(235, 248, 255, int(255 * a)), width=max(8, int(h * 0.05)))

def building(d, x, w, h, a, base=1300):
    d.rectangle([x, base - h, x + w, base], fill=(70, 75, 90, int(255 * a)))
    for r in range(int(h // 40)):
        for c in range(int(w // 30)): d.rectangle([x + 8 + c * 30, base - h + 10 + r * 40, x + 20 + c * 30, base - h + 26 + r * 40], fill=(250, 220, 120, int(200 * a)))

def facts(d, t):
    a = fade(t, -1, T("twenty", "five") - 0.1)
    if a: swell(d, 140 + 60 * ease(t / 2), a, t)
    a = fade(t, T("rogue") - 0.3, T("twenty", "six") - 0.2)
    if a:
        h = 260 + 360 * ease((t - T("nowhere") + 0.3) / 1.0)
        swell(d, h, a, t)
        bx, by = 300, 1300 - h * math.sin(math.pi * 300 / 760) ** 2 - 20
        d.polygon([(bx - 70, by), (bx + 70, by), (bx + 50, by + 30), (bx - 50, by + 30)], fill=(150, 60, 40, int(255 * a)))
        d.line([(bx, by), (bx, by - 120)], fill=(240, 240, 240, int(255 * a)), width=6)
        d.polygon([(bx + 4, by - 115), (bx + 60, by - 30), (bx + 4, by - 30)], fill=(250, 250, 250, int(255 * a)))
    pill(d, "THE STORIES WERE TRUE", 1380, fade(t, T("measured") - 0.2, T("twenty", "six") - 0.2), (239, 68, 68))
    a = fade(t, T("twenty", "six") - 0.3, T("forty", "meters") - 0.2)
    if a:
        h = 640; swell(d, h, a, t)
        sx, sy = 520 + math.sin(t) * 20, 1300 - h * math.sin(math.pi * 520 / 760) ** 2 - 30
        d.line([(sx - 60, sy + 20), (sx + 60, sy)], fill=(250, 204, 21, int(255 * a)), width=12)
        circ(d, sx, sy - 60, 14, fill=(30, 30, 30, int(255 * a)))
        d.line([(sx, sy - 46), (sx, sy + 6)], fill=(30, 30, 30, int(255 * a)), width=8)
        d.line([(sx - 30, sy - 30), (sx + 30, sy - 40)], fill=(30, 30, 30, int(255 * a)), width=6)
    pill(d, "BIGGEST WAVE EVER SURFED", 1380, fade(t, T("surfed") - 0.2, T("forty", "meters") - 0.2))
    a = fade(t, T("forty", "meters") - 0.3, T("five", "hundred", "twenty") - 0.2)
    if a:
        building(d, 820, 150, 400, a)
        swell(d, 560, a, t, (40, 90, 140))
    pill(d, "AS HIGH AS A 10 STORY BUILDING", 1380, fade(t, T("ten") - 0.2, T("five", "hundred", "twenty") - 0.2))
    a = fade(t, T("five", "hundred", "twenty") - 0.3, T("one", "and", "a", "half") - 0.2)
    if a:
        d.polygon([(0, 1300), (0, 500), (300, 380), (500, 700), (520, 1300)], fill=(80, 75, 70, int(255 * a)))
        if t > T("landslide") - 0.2:
            k = ease((t - T("landslide") + 0.2) / 0.8)
            for j in range(10): circ(d, 260 + j * 25 + k * 120, 600 + j * 30 + k * 300, 30, fill=(110, 100, 90, int(255 * a)))
        if t > T("empire") - 0.4:
            ea = a * ease((t - T("empire") + 0.4) / 0.4)
            d.rectangle([880, 760, 960, 1300], fill=(60, 64, 80, int(255 * ea)))
            d.rectangle([900, 680, 940, 760], fill=(60, 64, 80, int(255 * ea))); d.line([(920, 680), (920, 600)], fill=(60, 64, 80, int(255 * ea)), width=6)
        swell(d, 760 * ease((t - T("landslide")) / 1.5), a, t, (40, 100, 160))
    pill(d, "TALLEST WAVE EVER RECORDED", 1380, fade(t, T("tallest") - 0.2, T("one", "and", "a", "half") - 0.2), (239, 68, 68))
    a = fade(t, T("sixty") - 0.3, T("around") - 0.2)
    if a:
        th = T("hit", n=1)
        if t < th + 0.2:
            k = ease((t - T("sixty") + 0.3) / (th - T("sixty") + 0.3))
            x, y = 150 + k * 500, 300 + k * 900
            d.polygon([(x - 50, y - 30), (x - 300, y - 400), (x + 30, y - 50)], fill=(255, 140, 40, int(200 * a)))
            circ(d, x, y, 70, fill=(110, 90, 80, int(255 * a)))
        else:
            swell(d, 900 * ease((t - th) / 1.5), a, t, (30, 70, 120))
            d.rectangle([930, 1300 - 420, 950, 1300], fill=(200, 210, 230, int(255 * a)))
    pill(d, "~2x THE TALLEST BUILDING", 1380, fade(t, T("twice") - 0.2, T("around") - 0.2), (239, 68, 68))
    a = fade(t, T("around") - 0.3, DUR + 1)
    if a:
        earth(d, W / 2, 820, 260, a)
        r = 260 + ((t - T("around")) * 200) % 300
        d.ellipse([W / 2 - r, 820 - r * 0.35, W / 2 + r, 820 + r * 0.35], outline=(200, 235, 255, int(230 * a)), width=10)
    pill(d, "ALL THE WAY AROUND THE WORLD", 1250, fade(t, T("around") - 0.2, DUR + 1))
