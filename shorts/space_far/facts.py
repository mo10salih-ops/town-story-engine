# The Further You Get From Earth, The Creepier Space Gets. Runs inside shorts/make_short.py.
LY = 9.461e12
LABEL = "DISTANCE FROM EARTH"
def FMT(v):
    if v < 1e9: return "{:,} km".format(int(round(v)))
    if v < 1e12: return "{:,} billion km".format(int(round(v / 1e9)))
    ly = v / LY
    if ly < 1000: return "{:.1f} light years".format(ly)
    if ly < 1e6: return "{:,} light years".format(int(round(ly, -2)))
    if ly < 1e9: return "{:,} million light years".format(int(round(ly / 1e6)))
    return "{:.1f} billion light years".format(ly / 1e9)
STOPS = [(T("four", "hundred"), 400), (T("three", "hundred", "eighty"), 384400), (T("twenty", "four"), 2.4e10),
         (T("four", "light"), 4.24 * LY), (T("twenty", "six"), 26000 * LY), (T("seven", "hundred"), 7e8 * LY), (T("forty", "six"), 4.65e10 * LY)]
BG0, BG1 = ((40, 80, 160), (8, 16, 48)), ((0, 0, 4), (6, 0, 14))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), -1, False, False, False, 1.12
YELLOW = {"space", "station", "sixteen", "sunrises", "moon", "footprints", "millions", "voyager", "farthest", "golden", "record",
          "star", "seventy", "galaxy", "black", "hole", "four", "million", "nothing", "empty", "edge", "light", "years", "kilometers"}
RED = {"creepier", "nobody", "beyond", "heavier"}
SFX = [[T("black", "hole"), "thud", 0.8], [T("nobody"), "ui_glitch", 0.5]]

def facts(d, t):
    a = fade(t, -1, T("four", "hundred") + 1.5)                    # Earth falls away below us
    if a: earth(d, W / 2, 1900 + 2200 * ease(t / 5), 1000, a)
    a = fade(t, T("space", "station") - 0.3, T("three", "hundred", "eighty") - 0.2)
    if a:
        iss(d, W / 2 + math.sin(t * 0.5) * 30, 820, 1.8, a)
    pill(d, "16 SUNRISES A DAY", 1180, fade(t, T("sixteen") - 0.1, T("three", "hundred", "eighty") - 0.2))
    a = fade(t, T("moon") - 0.4, T("twenty", "four") - 0.2)
    if a:
        planet(d, W / 2, 820, 280, (176, 176, 186), a, spots=[(-90, -60, 50, (140, 140, 152)), (80, 50, 70, (150, 150, 160)), (-40, 130, 34, (135, 135, 148)), (120, -120, 30, (145, 145, 156))])
        if t > T("footprints") - 0.2:
            for k in range(4):
                x, y = W / 2 - 90 + k * 55, 860 + (k % 2) * 34
                d.ellipse([x - 13, y - 22, x + 13, y + 22], fill=(90, 90, 100, int(255 * a * ease((t - T("footprints") - k * 0.15) / 0.2))))
    pill(d, "FOOTPRINTS LAST MILLIONS OF YEARS", 1180, fade(t, T("footprints") - 0.1, T("twenty", "four") - 0.2))
    a = fade(t, T("voyager") - 0.3, T("four", "light") - 0.2)
    if a:
        cx, cy = W / 2 + math.sin(t * 0.4) * 20, 800
        d.line([(cx, cy), (cx + 300, cy + 120)], fill=(200, 200, 210, int(255 * a)), width=6)
        d.rectangle([cx - 50, cy - 30, cx + 50, cy + 40], fill=(170, 170, 180, int(255 * a)))
        d.chord([cx - 140, cy - 230, cx + 140, cy - 10], 0, 180, fill=(235, 235, 240, int(255 * a)))
        if t > T("golden") - 0.2:
            ga = a * ease((t - T("golden") + 0.2) / 0.4)
            circ(d, cx - 150, cy + 170, 90, fill=(220, 170, 40, int(255 * ga)))
            for r in (70, 50, 30): circ(d, cx - 150, cy + 170, r, outline=(170, 120, 20, int(255 * ga)), width=3)
    pill(d, "FARTHEST HUMAN-MADE OBJECT", 1180, fade(t, T("farthest") - 0.1, T("golden") - 0.1))
    pill(d, "SOUNDS FROM EARTH", 1180, fade(t, T("golden"), T("four", "light") - 0.2))
    a = fade(t, T("closest") - 0.4, T("twenty", "six") - 0.2)
    if a:
        glow(d, W / 2, 820, 150, (255, 240, 200), a, 2.2); circ(d, W / 2, 820, 120, fill=(255, 250, 230, int(255 * a)))
    pill(d, "70,000+ YEARS TO GET THERE", 1180, fade(t, T("seventy") - 0.1, T("twenty", "six") - 0.2))
    a = fade(t, T("middle") - 0.3, T("seven", "hundred") - 0.2)
    if a:
        sp = t * 40
        d.ellipse([W / 2 - 380, 820 - 90, W / 2 + 380, 820 + 90], outline=(255, 150, 40, int(255 * a)), width=34)
        glow(d, W / 2, 820, 170, (255, 120, 40), a)
        circ(d, W / 2, 820, 150, fill=(0, 0, 0, int(255 * a)))
        d.arc([W / 2 - 380, 820 - 90, W / 2 + 380, 820 + 90], 180 + sp % 30, 360, fill=(255, 200, 90, int(255 * a)), width=34)
    pill(d, "4 MILLION SUNS HEAVY", 1180, fade(t, T("four", "million") - 0.1, T("seven", "hundred") - 0.2), (239, 68, 68))
    a = fade(t, T("great", "nothing") - 0.4, T("forty", "six") - 0.2)
    if a:
        rs2 = np.random.RandomState(9)
        for _ in range(90):
            ang, r = rs2.uniform(0, 2 * math.pi), rs2.uniform(380, 900)
            x, y = W / 2 + math.cos(ang) * r, 820 + math.sin(ang) * r * 1.2
            d.ellipse([x - 18, y - 7, x + 18, y + 7], fill=(215, 205, 255, int(255 * a)))
        d.ellipse([W / 2 - 320, 820 - 320, W / 2 + 320, 820 + 320], outline=(255, 255, 255, int(120 * a)), width=4)
    pill(d, "THE GREAT NOTHING", 1180, fade(t, T("great", "nothing") - 0.1, T("forty", "six") - 0.2))
    a = fade(t, T("edge") - 0.4, DUR + 1)
    if a:
        rs2 = np.random.RandomState(4)
        for _ in range(160):
            ang, r = rs2.uniform(0, 2 * math.pi), 380 * math.sqrt(rs2.uniform(0, 1))
            circ(d, W / 2 + math.cos(ang) * r, 820 + math.sin(ang) * r, 4, fill=(220, 210, 255, int(200 * a)))
        circ(d, W / 2, 820, 400, outline=(120, 200, 255, int(220 * a)), width=8)
    q = fade(t, T("beyond") - 0.1, DUR + 1)
    if q: d.text((W / 2, 820), "?", font=font(420), fill=(239, 68, 68, int(255 * q)), anchor="mm", stroke_width=20, stroke_fill=(0, 0, 0, int(255 * q)))
