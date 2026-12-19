# The Shorter The Life, The Crazier It Gets. Runs inside shorts/make_short.py.
LABEL = "HOW LONG IT LIVES"
START, EPS = 2.3e9, 1e-27
Y, D = 3.156e7, 86400
def FMT(v):                                         # v is seconds
    if v >= Y: return "%d YEARS" % round(v / Y)
    if v >= 60 * D: return "%d MONTHS" % round(v / (30.4 * D))
    if v >= 7 * D: return "%d WEEKS" % round(v / (7 * D))
    if v >= D: return "%d DAYS" % round(v / D)
    if v >= 3600: return "%d HOURS" % round(v / 3600)
    if v >= 60: return "%d MINUTES" % round(v / 60)
    if v >= 1: return "%d SECONDS" % round(v)
    e = math.floor(math.log10(v)); return "%.0f x 10^%d SECONDS" % (v / 10 ** e, e)
STOPS = [(T("seventy", "three"), 73 * Y), (T("five", "months"), 5 * 30.4 * D), (T("four", "weeks"), 28 * D), (T("three", "days"), 3 * D), (T("five", "minutes"), 300),
         (T("and", "then", "the", "shortest"), 5e-25)]
BG0, BG1 = ((90, 130, 110), (40, 70, 55)), ((10, 4, 18), (2, 0, 5))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 255, 240), 0, False, False, False, 1.05
YELLOW = {"human", "chameleon", "housefly", "gastrotrich", "mayflies", "quark", "egg", "mouths", "particle"}
RED = {"crazier", "dies", "gone", "shortest"}
SFX = [[T("dies") - 0.1, "sad", 0.5], [T("quark") - 0.1, "ui_glitch", 0.8]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("⏳", 540, 840, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: emo("🧍", 400, 860, 480, a); emo("🎂", 760, 1000, 220, a)
    a = seg(1, t)
    if a:
        th = T("after", "it", "hatches")
        if t < th: emo("🥚", 540, 880, 360, a, rot=6 * math.sin(t * 8))
        else: emo("🦎", 540, 880, 420 * (0.5 + 0.5 * ease((t - th) / 1.5)), a)
    pill(d, "MOST OF ITS LIFE IS AN EGG", 1380, fade(t, T("inside") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a: emo("🪰", 540 + math.sin(t * 9) * 40, 860 + math.cos(t * 13) * 30, 440, a)
    a = seg(3, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(40, 120, 160, int(120 * a)))
        k = (t - STOPS[3][0]) / 5.0
        for j, s in enumerate((0.3, 0.6, 1.0)): circ(d, 400 + j * 130, 860, 50 * s * (1 + 0.3 * ease(k)), fill=(220, 240, 200, int(220 * a)))
    pill(d, "BORN, GROWN, BABIES, GONE", 1380, fade(t, T("born") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        emo("🦋", 540 + math.sin(t * 3) * 60, 820, 400, a)
        k = ease((t - STOPS[4][0]) / 6)
        d.rounded_rectangle([200, 1150, 880, 1200], radius=25, outline=(255, 255, 255, int(200 * a)), width=4)
        d.rounded_rectangle([204, 1154, 204 + 672 * (1 - k), 1196], radius=22, fill=(239, 68, 68, int(230 * a)))
    pill(d, "LESS THAN 5 MINUTES AS ADULTS", 1380, fade(t, T("less", "than", "five") - 0.2, T("mouths") - 0.4), (239, 68, 68))
    pill(d, "NO WORKING MOUTHS", 1380, fade(t, T("mouths") - 0.4, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        p = (t * 2) % 1.0
        glow(d, 540, 840, 60 if p < 0.15 else 30, (255, 120, 220), a); circ(d, 540, 840, 22 if p < 0.15 else 12, fill=(255, 200, 250, int(255 * a)))
        emo("⚛", 540, 560, 160, a, rot=t * 90)
        for j in range(6):
            ang = j * 1.05 + t; r = 60 + 250 * p
            circ(d, 540 + math.cos(ang) * r, 840 + math.sin(ang) * r, 8, fill=(200, 150, 255, int(200 * a * (1 - p))))
    pill(d, "A TRILLIONTH OF A TRILLIONTH OF A SECOND", 1380, fade(t, T("trillionth") - 0.2, DUR + 1), (239, 68, 68))
