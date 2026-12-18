# The Louder It Gets, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "LOUDNESS"
START, EPS = 40.0, 30.0
FMT = lambda v: "SILENCE" if v < -25 else "%d dB" % round(v)
STOPS = [(T("minus", "twenty"), -20), (T("zero", "decibels"), 0), (T("eighty", "five"), 85), (T("one", "hundred", "twenty"), 120),
         (T("one", "hundred", "fifty"), 150), (T("one", "hundred", "seventy", "two"), 172), (T("one", "hundred", "ninety", "four"), 194), (T("silence"), -29.9)]
BG0, BG1 = ((30, 30, 60), (10, 10, 25)), ((90, 10, 20), (20, 0, 5))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 255, 255), 0, False, False, False, 0.9
YELLOW = {"quietest", "room", "heart", "decibels", "thunderclap", "jet", "engine", "krakatoa", "volcano", "loudest", "shockwave", "space"}
RED = {"scarier", "damage", "forever", "hurt", "burst", "eardrums", "scream", "exploded"}
SFX = [[T("thunderclap"), "thud", 0.8], [T("exploded"), "thud", 1.0], [T("shockwave"), "whoosh", 0.9]]

def rings(d, cx, cy, t, a, sp=300, n=4, mx=420, col=(255, 255, 255)):
    for k in range(n):
        r = (t * sp + k * mx / n) % mx
        circ(d, cx, cy, r, outline=col + (int(220 * a * (1 - r / mx)),), width=8)

def facts(d, t):
    a = fade(t, -1, T("minus", "twenty") - 0.1)
    if a:
        c = (255, 255, 255, int(255 * a))
        d.rectangle([W / 2 - 220, 740, W / 2 - 140, 900], fill=c)
        d.polygon([(W / 2 - 140, 740), (W / 2 - 20, 640), (W / 2 - 20, 1000), (W / 2 - 140, 900)], fill=c)
        for k in range(3): d.arc([W / 2 - 80 - k * 70, 720 - k * 70, W / 2 + 80 + k * 70, 920 + k * 70], -45, 45, fill=c, width=14)
    a = fade(t, T("quietest", "room") - 0.4, T("zero", "decibels") - 0.2)
    if a:
        for row in range(6):
            for col in range(7):
                x, y = 80 + col * 140, 450 + row * 140
                d.polygon([(x, y), (x + 140, y), (x + 70, y + 120)], fill=(70, 80, 100, int(255 * a)))
        if t > T("heart") - 0.3:
            bt = 1 + 0.12 * max(0, math.sin(t * 7))
            cx, cy, r = W / 2, 820, 70 * bt
            circ(d, cx - r * 0.7, cy - r * 0.3, r, fill=(239, 68, 68, int(255 * a))); circ(d, cx + r * 0.7, cy - r * 0.3, r, fill=(239, 68, 68, int(255 * a)))
            d.polygon([(cx - r * 1.6, cy), (cx + r * 1.6, cy), (cx, cy + r * 1.9)], fill=(239, 68, 68, int(255 * a)))
    pill(d, "YOU CAN HEAR YOUR HEART", 1250, fade(t, T("heart") - 0.2, T("zero", "decibels") - 0.2), (239, 68, 68))
    a = fade(t, T("zero", "decibels") - 0.3, T("eighty", "five") - 0.2)
    if a:
        d.arc([W / 2 - 160, 620, W / 2 + 160, 1020], 200, 160, fill=(255, 210, 190, int(255 * a)), width=40)
        d.arc([W / 2 - 70, 720, W / 2 + 70, 920], 220, 140, fill=(230, 180, 160, int(255 * a)), width=24)
    pill(d, "THE QUIETEST YOU CAN HEAR", 1180, fade(t, T("quietest", "sound") - 0.1, T("eighty", "five") - 0.2))
    a = fade(t, T("eighty", "five") - 0.3, T("one", "hundred", "twenty") - 0.2)
    if a:
        c = (40, 40, 50, int(255 * a))
        d.arc([W / 2 - 240, 560, W / 2 + 240, 1040], 180, 360, fill=(230, 230, 240, int(255 * a)), width=34)
        d.rounded_rectangle([W / 2 - 280, 760, W / 2 - 170, 980], radius=40, fill=(239, 68, 68, int(255 * a)))
        d.rounded_rectangle([W / 2 + 170, 760, W / 2 + 280, 980], radius=40, fill=(239, 68, 68, int(255 * a)))
        rings(d, W / 2, 870, t, a * 0.6, 200, 3, 200)
    pill(d, "CAN DAMAGE YOUR HEARING", 1180, fade(t, T("damage") - 0.1, T("one", "hundred", "twenty") - 0.2), (239, 68, 68))
    a = fade(t, T("thunderclap") - 0.3, T("one", "hundred", "fifty") - 0.2)
    if a:
        fl = max(0, 1 - (t - T("thunderclap")) / 0.3) if t > T("thunderclap") else 0
        if fl: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(140 * fl * a)))
        for dx, r in ((-160, 120), (0, 170), (170, 130), (-60, 110), (90, 120)): circ(d, W / 2 + dx, 620 + (r < 125) * 40, r, fill=(70, 74, 90, int(255 * a)))
        d.polygon([(560, 760), (460, 1000), (560, 1000), (480, 1200), (680, 900), (580, 900), (650, 760)], fill=(255, 245, 160, int(255 * a)))
    pill(d, "THIS IS WHERE IT HURTS", 1300, fade(t, T("hurt") - 0.2, T("one", "hundred", "fifty") - 0.2), (239, 68, 68))
    a = fade(t, T("jet") - 0.3, T("one", "hundred", "seventy", "two") - 0.2)
    if a:
        circ(d, W / 2, 820, 320, fill=(150, 155, 170, int(255 * a)))
        circ(d, W / 2, 820, 270, fill=(40, 42, 50, int(255 * a)))
        for k in range(14):
            ang = t * 12 + k * 2 * math.pi / 14
            d.polygon([(W / 2, 820), (W / 2 + 260 * math.cos(ang), 820 + 260 * math.sin(ang)), (W / 2 + 260 * math.cos(ang + 0.2), 820 + 260 * math.sin(ang + 0.2))], fill=(190, 195, 205, int(255 * a)))
        circ(d, W / 2, 820, 60, fill=(220, 222, 230, int(255 * a)))
    pill(d, "BURSTS YOUR EARDRUMS", 1250, fade(t, T("burst") - 0.1, T("one", "hundred", "seventy", "two") - 0.2), (239, 68, 68))
    a = fade(t, T("krakatoa") - 0.4, T("one", "hundred", "ninety", "four") - 0.2)
    if a:
        te = T("exploded")
        if t > te: rings(d, W / 2, 700, t - te, a, 500, 5, 900, (255, 200, 120))
        d.polygon([(W / 2 - 420, 1150), (W / 2 - 90, 720), (W / 2 + 90, 720), (W / 2 + 420, 1150)], fill=(90, 70, 60, int(255 * a)))
        if t > te - 0.1:
            k = ease((t - te + 0.1) / 1.2)
            for j in range(6):
                circ(d, W / 2 + math.sin(j * 2.1) * 100 * k, 700 - j * 45 * k, (50 + j * 10) * k, fill=(120, 110, 110, int(230 * a)))
            glow(d, W / 2, 720, 80, (255, 120, 40), a)
    pill(d, "HEARD ~4,800 KM AWAY", 1250, fade(t, T("heard") - 0.1, T("loudest") - 0.2))
    pill(d, "LOUDEST SOUND IN HISTORY", 1250, fade(t, T("loudest") - 0.1, T("one", "hundred", "ninety", "four") - 0.2), (239, 68, 68))
    a = fade(t, T("one", "hundred", "ninety", "four") - 0.3, T("space") - 0.2)
    if a:
        rings(d, W / 2, 820, t, a, 600, 6, 700, (255, 120, 100))
        glow(d, W / 2, 820, 80, (255, 220, 200), a, 2.5)
    pill(d, "IT BECOMES A SHOCKWAVE", 1180, fade(t, T("shockwave") - 0.2, T("space") - 0.2), (239, 68, 68))
    a = fade(t, T("space") - 0.3, DUR + 1)
    if a: d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(220 * a))); earth(d, W / 2, 820, 120, a)
    pill(d, "NO ONE CAN HEAR YOU SCREAM", 1180, fade(t, T("scream") - 0.3, DUR + 1), (239, 68, 68))
