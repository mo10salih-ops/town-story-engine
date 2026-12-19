# The Deadlier The Animal, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "PEOPLE KILLED EVERY YEAR"
START = 0.0
FMT = lambda v: big(v)
STOPS = [(T("ten", "sharks"), 10), (T("five", "hundred"), 500), (T("one", "thousand"), 1000), (T("fifty", "nine"), 59000),
         (T("one", "hundred", "thousand"), 1e5), (T("more", "than", "six"), 6e5)]
BG0, BG1 = ((120, 62, 58), (60, 26, 26)), ((26, 0, 0), (5, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 200, 190), 0, False, False, False, 0.85
YELLOW = {"sharks", "hippos", "crocodiles", "dogs", "rabies", "snakes", "mosquito", "malaria", "rice", "bite", "boats"}
RED = {"deadlier", "scarier", "kill", "deadliest", "disabled"}
SFX = [[T("boats") - 0.1, "whoosh", 0.6], [T("bite", "ever") - 0.1, "punch", 0.8], [T("deadliest") - 0.1, "thud", 1.0]]

def facts(d, t):
    lvl = math.log10(counter(t) + 1) / 5.8                     # red danger glow grows with the count
    glow(d, 540, 860, 260 + 120 * lvl, (255, 40, 40), min(1, lvl * 1.2))
    a = seg(-1, t)
    if a: emo("💀", 540, 860, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: emo("🦈", 540 + math.sin(t * 2) * 80, 860, 520, a, flip=math.cos(t * 2) < 0); emo("🎬", 850, 520, 150, a)
    pill(d, "MOVIES LIED TO YOU", 1380, fade(t, T("movies") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a:
        emo("🦛", 420, 900 - abs(math.sin(t * 7)) * 40, 460, a)
        if t > T("boats") - 0.3: emo("🛶", 860, 1130, 220, a, rot=30 * ease((t - T("boats")) / 0.5))
    pill(d, "THEY CAN OUTRUN YOU", 1380, fade(t, T("outrun") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a: emo("🐊", 540, 860, 600, a, rot=6 * max(0, math.sin(t * 5)))
    pill(d, "STRONGEST BITE EVER MEASURED", 1380, fade(t, T("bite", "ever") - 0.2, STOPS[3][0] - 0.2), (239, 68, 68))
    a = seg(3, t)
    if a:
        emo("🐕", 540, 900, 480, a)
        for j in range(5): emo("🦠", 260 + j * 140, 560 + 40 * math.sin(t * 2 + j), 110, a * ease((t - T("rabies") + 0.3) / 0.5))
    pill(d, "RABIES", 1380, fade(t, T("rabies") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a: emo("🐍", 540 + math.sin(t * 3) * 60, 860, 520, a, rot=10 * math.sin(t * 4))
    pill(d, "3 MORE LEFT DISABLED", 1380, fade(t, T("three", "more") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        emo("🦟", 540 + math.sin(t * 23) * 12, 820 + math.cos(t * 31) * 12, 560, a)
        if t > T("rice") - 0.6:
            r = a * ease((t - T("rice") + 0.6) / 0.4); d.ellipse([480, 1170, 600, 1210], fill=(250, 250, 245, int(255 * r)))
    pill(d, "THE DEADLIEST ANIMAL ON EARTH", 1380, fade(t, T("deadliest", "animal") - 0.2, T("weighs") - 0.2), (239, 68, 68))
    pill(d, "LIGHTER THAN A GRAIN OF RICE", 1380, fade(t, T("weighs") - 0.2, DUR + 1))
