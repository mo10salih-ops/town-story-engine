# The Longer You Stay In Space, The Weirder Your Body Gets. Runs inside shorts/make_short.py.
LABEL = "DAYS IN SPACE"
FMT = lambda v: "1 day" if round(v) == 1 else "{:,} days".format(int(round(v)))
STOPS = [(T("one", "day"), 1), (T("one", "week"), 7), (T("one", "month"), 30), (T("six", "months"), 180), (T("one", "year"), 340),
         (T("four", "hundred", "thirty"), 437), (T("one", "thousand", "days"), 1000)]
BG0, BG1 = ((20, 30, 70), (5, 10, 30)), ((40, 10, 30), (5, 0, 10))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 1.0
YELLOW = {"face", "puffy", "legs", "bird", "spine", "taller", "bones", "eyes", "scott", "kelly", "twin", "valeri", "polyakov", "mars", "days"}
RED = {"weirder", "weaker", "worse", "lose"}
SFX = [[T("bird"), "boing", 0.5], [T("mars"), "whoosh", 0.6]]

def astro(d, cx, cy, s, a, head=1.0, legs=1.0, tall=1.0):
    w, c = (240, 242, 248, int(255 * a)), (200, 205, 215, int(255 * a))
    for x in (-38, 38): d.rounded_rectangle([cx + (x - 26 * legs) * s, cy + 60 * s * tall, cx + (x + 26 * legs) * s, cy + 250 * s * tall], radius=int(16 * s), fill=c)
    d.rounded_rectangle([cx - 90 * s, cy - 90 * s * tall, cx + 90 * s, cy + 90 * s * tall], radius=int(40 * s), fill=w)
    d.rectangle([cx - 40 * s, cy - 40 * s * tall, cx + 40 * s, cy + 10 * s * tall], fill=(90, 130, 200, int(255 * a)))
    hr = 70 * s * head; hy = cy - 90 * s * tall - hr * 0.9
    circ(d, cx, hy, hr, fill=w)
    d.ellipse([cx - hr * 0.7, hy - hr * 0.45, cx + hr * 0.7, hy + hr * 0.5], fill=(30, 50, 90, int(255 * a)))

def facts(d, t):
    a = fade(t, -1, T("one", "thousand", "days") - 0.2)
    head = 1 + 0.35 * ease((t - T("puffy") + 0.2) / 0.5)
    legs = 1 - 0.55 * ease((t - T("skinny") + 0.2) / 0.5)
    tall = 1 + 0.18 * ease((t - T("spine") + 0.2) / 0.8)
    if t < T("bones") - 0.2 and a:
        astro(d, W / 2, 820 + math.sin(t * 1.2) * 20, 1.4, a, head, legs, tall)
    pill(d, "PUFFY FACE, BIRD LEGS", 1250, fade(t, T("bird") - 0.2, T("one", "week") - 0.2))
    pill(d, "UP TO 5 CM TALLER", 1250, fade(t, T("taller") - 0.2, T("one", "month") - 0.2))
    a = fade(t, T("bones") - 0.3, T("six", "months") - 0.2)
    if a:
        k = ease((t - T("lose") + 0.3) / 1.2); c = (245, 240, 225, int(255 * a * (1 - 0.5 * k)))
        d.rounded_rectangle([W / 2 - 260, 790, W / 2 + 260, 850], radius=20, fill=c)
        for x in (-260, 260):
            for dy in (-40, 40): circ(d, W / 2 + x, 820 + dy, 55, fill=c)
        for k2 in range(6): circ(d, W / 2 - 180 + k2 * 72, 820 + (k2 % 2) * 10 - 5, 8 + 6 * k, fill=(40, 40, 60, int(200 * a * k)))
    pill(d, "-1% BONE EVERY MONTH", 1180, fade(t, T("lose") - 0.2, T("six", "months") - 0.2), (239, 68, 68))
    a = fade(t, T("eyes") - 0.3, T("one", "year") - 0.2)
    if a:
        bl = ease((t - T("worse") + 0.3) / 0.6) * 24
        for ox in ((-bl, 0, bl) if bl > 1 else (0,)):
            d.ellipse([W / 2 - 300 + ox, 680, W / 2 + 300 + ox, 960], fill=(255, 255, 255, int(255 * a / (3 if bl > 1 else 1))))
            circ(d, W / 2 + ox, 820, 110, fill=(80, 140, 220, int(255 * a / (3 if bl > 1 else 1))))
            circ(d, W / 2 + ox, 820, 50, fill=(10, 10, 20, int(255 * a / (3 if bl > 1 else 1))))
    pill(d, "EYESIGHT GETS WORSE", 1180, fade(t, T("worse") - 0.2, T("one", "year") - 0.2), (239, 68, 68))
    a = fade(t, T("scott") - 0.3, T("four", "hundred", "thirty") - 0.2)
    if a:
        astro(d, W / 2 - 220, 880, 1.05, a, tall=1.0 + 0.15 * ease((t - T("taller", n=1) + 0.3) / 0.6))
        astro(d, W / 2 + 220, 880, 1.05, a)
    pill(d, "TALLER THAN HIS TWIN", 1300, fade(t, T("taller", n=1) - 0.2, T("four", "hundred", "thirty") - 0.2))
    a = fade(t, T("valeri") - 0.4, T("mars") - 0.2)
    if a:
        k = ease((t - T("valeri") + 0.4) / 2.0)
        d.rounded_rectangle([W / 2 - 330, 560, W / 2 + 330, 1080], radius=30, fill=(245, 245, 250, int(255 * a)))
        d.rectangle([W / 2 - 330, 560, W / 2 + 330, 660], fill=(239, 68, 68, int(255 * a)))
        n = int(42 * k)
        for i in range(n):
            x, y = W / 2 - 290 + (i % 7) * 85, 690 + (i // 7) * 62
            d.line([(x, y), (x + 50, y + 40)], fill=(239, 68, 68, int(255 * a)), width=8); d.line([(x + 50, y), (x, y + 40)], fill=(239, 68, 68, int(255 * a)), width=8)
    pill(d, "437 DAYS IN A ROW", 1180, fade(t, T("valeri") - 0.1, T("mars") - 0.2))
    a = fade(t, T("mars") - 0.3, DUR + 1)
    if a:
        earth(d, 220, 1000, 70, a)
        planet(d, 820, 640, 150, (200, 90, 50), a, spots=[(-40, -30, 30, (160, 70, 40)), (50, 40, 22, (170, 75, 45))])
        for k in range(12):
            x, y = 290 + k * 42, 960 - k * 27
            circ(d, x, y, 6, fill=(255, 255, 255, int(220 * a)))
    pill(d, "~1,000 DAYS", 1250, fade(t, T("one", "thousand", "days") - 0.1, T("would") - 0.2))
    pill(d, "WOULD YOU GO?", 1250, fade(t, T("would") - 0.1, DUR + 1), (250, 204, 21), 96)
