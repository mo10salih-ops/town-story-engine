# The Deadlier The Poison, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "PEOPLE IT COULD KILL"
START = 0.0
FMT = lambda v: big(v)
STOPS = [(T("ten", "the"), 10), (T("twenty", "six"), 26), (T("sixty", "the"), 60), (T("one", "hundred", "the"), 100), (T("one", "million"), 1e6)]
BG0, BG1 = ((60, 110, 70), (25, 55, 30)), ((10, 20, 6), (2, 5, 1))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (200, 255, 180), 0, False, False, True, 0.85
YELLOW = {"golden", "frog", "blue", "ringed", "octopus", "box", "jellyfish", "inland", "taipan", "botulinum", "botox", "shy", "faces"}
RED = {"deadlier", "scarier", "kill", "antivenom", "deadliest"}
SFX = [[T("antivenom") - 0.1, "thud", 0.7], [T("botox") - 0.1, "ding", 0.7]]

def people(d, n, a):
    n = int(min(100, n))
    for i in range(n): circ(d, 150 + (i % 20) * 41, 1170 + (i // 20) * 34, 12, fill=(239, 68, 68, int(230 * a)))

def facts(d, t):
    people(d, counter(t), 1)
    a = seg(-1, t)
    if a: emo("☠", 540, 820, 460 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        glow(d, 540, 800, 180, (255, 220, 60), a); emo("🐸", 540, 800, 400, a)
        if t > T("thumb") - 0.3: emo("👍", 850, 560, 160, a)
    pill(d, "ENOUGH TO KILL 10 MEN", 1380, fade(t, T("ten", "grown") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a:
        emo("🐙", 540, 800, 480, a)
        if math.sin(t * 6) > 0:
            for dx, dy in ((-120, -60), (60, -120), (130, 40), (-60, 90), (0, -10)): circ(d, 540 + dx, 800 + dy, 26, outline=(40, 120, 255, int(255 * a)), width=8)
    pill(d, "AND NO ANTIVENOM", 1380, fade(t, T("antivenom") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a:
        for j in range(8): d.line([(400 + j * 40, 760), (400 + j * 40 + 40 * math.sin(t * 2 + j), 1130)], fill=(200, 220, 255, int(160 * a)), width=5)
        emo("🪼", 540, 700, 380, a)
    pill(d, "3 METER TENTACLES", 1380, fade(t, T("tentacles") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🐍", 540, 800, 460, a)
        if t > T("shy") - 0.3: emo("🙈", 850, 560, 160, a)
    pill(d, "THE MOST VENOMOUS SNAKE", 1380, fade(t, T("most", "venomous") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        for j in range(7): emo("🦠", 260 + (j * 137) % 560, 600 + (j * 97) % 400, 110, a, rot=t * 40 + j * 50)
        if t > T("inject") - 0.4: emo("💉", 540, 820, 400, a, rot=-30)
    pill(d, "1 GRAM COULD KILL A MILLION", 1380, fade(t, T("one", "gram") - 0.2, T("botox") - 0.4), (239, 68, 68))
    pill(d, "IT'S CALLED BOTOX", 1380, fade(t, T("botox") - 0.4, DUR + 1), (250, 204, 21))
