# The Further Into The Future, The Creepier It Gets. Runs inside shorts/make_short.py.
LABEL = "YEARS FROM NOW"
def FMT(v):
    if v < 1e6: return "{:,}".format(int(round(v)))
    if v < 9.995e8: return "{:,} million".format(int(round(v / 1e6)))
    if v < 1e12: return ("%.1f" % (v / 1e9)).replace(".0", "") + " billion"
    if v < 1e15: return "{:,} trillion".format(int(round(v / 1e12)))
    return "A GOOGOL" if v >= 9e99 else "10^%d" % int(math.log10(v))
STOPS = [(T("fifty", "thousand"), 5e4), (T("one", "hundred", "thousand"), 1e5), (T("six", "hundred", "million"), 6e8), (T("one", "billion"), 1e9),
         (T("four", "and", "a", "half"), 4.5e9), (T("five", "billion"), 5e9), (T("one", "hundred", "trillion"), 1e14), (T("googol"), 1e100)]
BG0, BG1 = ((40, 60, 110), (15, 20, 45)), ((0, 0, 0), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 0.8
YELLOW = {"niagara", "falls", "stars", "constellation", "moon", "sun", "eclipses", "oceans", "galaxy", "andromeda", "red", "giant",
          "googol", "black", "holes", "billion", "million", "trillion", "thousand"}
RED = {"creepier", "gone", "boil", "crash", "swallow", "dark", "forever", "ever"}
SFX = [[T("crash"), "thud", 0.8], [T("swallow"), "thud", 0.8], [T("dark"), "ui_glitch", 0.5]]

def facts(d, t):
    a = fade(t, -1, T("fifty", "thousand") - 0.1)
    if a:
        circ(d, W / 2, 820, 260, outline=(220, 235, 255, int(255 * a)), width=16)
        for ang, L in ((t * 9, 200), (t * 2, 130)):
            d.line([(W / 2, 820), (W / 2 + L * math.sin(ang), 820 - L * math.cos(ang))], fill=(220, 235, 255, int(255 * a)), width=14)
    a = fade(t, T("niagara") - 0.3, T("one", "hundred", "thousand") - 0.2)
    if a:
        d.rectangle([0, 600, W, 700], fill=(90, 110, 80, int(255 * a))); d.rectangle([0, 1080, W, 1160], fill=(60, 90, 70, int(255 * a)))
        d.rectangle([180, 700, 900, 1080], fill=(80, 70, 60, int(255 * a)))
        wa = a * (1 - ease((t - T("gone")) / 0.8))
        for k in range(12):
            x = 200 + k * 58; off = (t * 400 + k * 40) % 80
            d.line([(x, 700 + off - 80), (x, 1080)], fill=(160, 210, 255, int(230 * wa)), width=30)
    pill(d, "NIAGARA FALLS: GONE", 1250, fade(t, T("gone") - 0.2, T("one", "hundred", "thousand") - 0.2), (239, 68, 68))
    a = fade(t, T("stars") - 0.3, T("six", "hundred", "million") - 0.2)
    if a:
        k = ease((t - T("different") + 0.6) / 1.5)
        pts0 = [(220, 620), (380, 600), (500, 680), (640, 720), (700, 880), (880, 900), (860, 740)]
        pts1 = [(260, 760), (330, 560), (560, 640), (600, 900), (820, 820), (900, 980), (780, 600)]
        pts = [(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k) for (x0, y0), (x1, y1) in zip(pts0, pts1)]
        d.line(pts + [pts[3]], fill=(150, 190, 255, int(160 * a)), width=4)
        for x, y in pts: glow(d, x, y, 10, (255, 255, 255), a, 2.4); circ(d, x, y, 10, fill=(255, 255, 255, int(255 * a)))
    pill(d, "EVERY CONSTELLATION CHANGES", 1180, fade(t, T("different") - 0.3, T("six", "hundred", "million") - 0.2))
    a = fade(t, T("moon") - 0.3, T("one", "billion") - 0.2)
    if a:
        glow(d, W / 2, 820, 220, (255, 220, 120), a, 1.5); circ(d, W / 2, 820, 220, fill=(255, 220, 120, int(255 * a)))
        circ(d, W / 2, 820, 180, fill=(12, 14, 24, int(255 * a)))
    pill(d, "NO MORE TOTAL ECLIPSES", 1180, fade(t, T("eclipses") - 0.3, T("one", "billion") - 0.2), (239, 68, 68))
    a = fade(t, T("one", "billion") - 0.2, T("four", "and", "a", "half") - 0.2)
    if a:
        glow(d, W / 2 + 260, 560, 170, (255, 230, 150), a, 1.6); circ(d, W / 2 + 260, 560, 120, fill=(255, 235, 170, int(255 * a)))
        earth(d, W / 2, 900, 240, a)
        for k in range(10):
            y = 760 - ((t * 120 + k * 50) % 400)
            circ(d, W / 2 - 200 + k * 45, y, 30 + (760 - y) * 0.08, fill=(255, 255, 255, int(150 * a * (y - 360) / 400)))
    pill(d, "THE OCEANS BOIL AWAY", 1250, fade(t, T("boil") - 0.2, T("four", "and", "a", "half") - 0.2), (239, 68, 68))
    a = fade(t, T("galaxy") - 0.3, T("five", "billion") - 0.2)
    if a:
        k = ease((t - T("galaxy") + 0.3) / 2.5)
        for cx, cy, col in ((300 + 150 * k, 700 + 60 * k, (200, 190, 255)), (800 - 150 * k, 960 - 60 * k, (255, 200, 200))):
            rs2 = np.random.RandomState(int(cx) % 7)
            for i in range(220):
                u = rs2.uniform(0, 1) ** 0.7; ang = (i % 2) * math.pi + u * 6 + t * 0.2
                circ(d, cx + math.cos(ang) * u * 220, cy + math.sin(ang) * u * 110, 3, fill=col + (int(220 * a),))
            glow(d, cx, cy, 30, (255, 240, 220), a, 2)
    pill(d, "OUR GALAXY MIGHT CRASH", 1250, fade(t, T("crash") - 0.2, T("five", "billion") - 0.2), (239, 68, 68))
    a = fade(t, T("five", "billion") - 0.2, T("one", "hundred", "trillion") - 0.2)
    if a:
        r = 160 + 420 * ease((t - T("red")) / 2.5)
        glow(d, W / 2 - 120, 820, r, (255, 90, 50), a, 1.3); circ(d, W / 2 - 120, 820, r, fill=(220, 70, 40, int(255 * a)))
        if r < 560: earth(d, W / 2 + 380, 820, 26, a)
    pill(d, "IT MIGHT SWALLOW EARTH", 1300, fade(t, T("swallow") - 0.2, T("one", "hundred", "trillion") - 0.2), (239, 68, 68))
    a = fade(t, T("one", "hundred", "trillion") - 0.2, T("googol") - 0.2)
    if a:
        for k, (x, y) in enumerate(((300, 650), (720, 600), (520, 860), (260, 1000), (820, 980))):
            ka = a * (1 - ease((t - T("last") - k * 0.35) / 0.4))
            glow(d, x, y, 22, (255, 120, 80), ka, 2.2); circ(d, x, y, 18, fill=(255, 140, 100, int(255 * ka)))
    pill(d, "THE LAST STARS DIE", 1250, fade(t, T("burn") - 0.2, T("googol") - 0.2), (239, 68, 68))
    a = fade(t, T("googol") - 0.3, T("dark") - 0.2)
    if a:
        for k, (x, y, r) in enumerate(((330, 700, 90), (760, 860, 120), (480, 1020, 60))):
            rr = r * max(0.05, 1 - (t - T("googol")) / 3)
            circ(d, x, y, rr * 1.4, outline=(255, 150, 60, int(200 * a)), width=5); circ(d, x, y, rr, fill=(0, 0, 0, int(255 * a)))
    pill(d, "GOOGOL = 1 + 100 ZEROS", 1250, fade(t, T("googol") - 0.1, T("dark") - 0.2))
    a = fade(t, T("dark") - 0.4, DUR + 1, 0.8)
    if a: d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(255 * a)))
    pill(d, "FOREVER.", 1180, fade(t, T("forever") - 0.1, DUR + 1), (239, 68, 68), 96)
