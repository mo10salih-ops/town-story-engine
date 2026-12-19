# The More Brain Cells, The Smarter It Gets? Runs inside shorts/make_short.py.
LABEL = "BRAIN CELLS"
START = 0.0
FMT = lambda v: big(v)
STOPS = [(T("zero"), 0), (T("three", "hundred", "two"), 302), (T("one", "million"), 1e6), (T("five", "hundred", "million"), 5e8),
         (T("eighty", "six"), 8.6e10), (T("two", "hundred", "fifty"), 2.57e11)]
BG0, BG1 = ((120, 80, 140), (55, 30, 70)), ((18, 6, 26), (4, 0, 8))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (240, 210, 255), 0, False, False, False, 1.0
YELLOW = {"sponge", "worm", "honeybee", "octopus", "you", "elephant", "faces", "arms", "galaxy", "count"}
RED = {"smarter", "zero", "three"}
SFX = [[T("faces") - 0.1, "ding", 0.6], [T("who's") - 0.1, "ui_question", 0.7]]

def net(d, t, a, cx, cy, R, n=40):
    rs2 = np.random.RandomState(9); pts = [(cx + rs2.uniform(-R, R), cy + rs2.uniform(-R * 0.7, R * 0.7)) for _ in range(n)]
    for i in range(n):
        for j in (i + 1, i + 3):
            if j < n: d.line([pts[i], pts[j]], fill=(255, 220, 255, int(90 * a)), width=3)
    for i, (x, y) in enumerate(pts): circ(d, x, y, 8, fill=(255, 240, 255, int(255 * a * (0.5 + 0.5 * math.sin(t * 5 + i)))))

def facts(d, t):
    a = seg(-1, t)
    if a: emo("🧠", 540, 830, 500 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a: emo("🧽", 540, 860, 440, a)
    pill(d, "NOT ONE BRAIN CELL", 1380, fade(t, T("not", "a") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a: emo("🪱", 540, 860, 440, a, rot=10 * math.sin(t * 2))
    pill(d, "EVERY CELL MAPPED", 1380, fade(t, T("mapped") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        emo("🐝", 540, 820, 420, a, rot=8 * math.sin(t * 6))
        if t > T("faces") - 0.3:
            for j in range(3): emo("🙂", 260 + j * 280, 1150, 140, a * ease((t - T("faces") + 0.3 - j * 0.15) / 0.3))
    pill(d, "BEES CAN COUNT", 1380, fade(t, T("count") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        glow(d, 540, 1000, 300, (255, 120, 200), a * (0.5 + 0.3 * math.sin(t * 4)))
        emo("🐙", 540, 860, 540, a)
    pill(d, "2/3 OF ITS BRAIN IS IN ITS ARMS", 1380, fade(t, T("two", "thirds") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a: emo("🧠", 540, 840, 520, a); net(d, t, a, 540, 840, 300)
    pill(d, "MORE CONNECTIONS THAN STARS", 1380, fade(t, T("connections") - 0.2, STOPS[5][0] - 0.2))
    a = seg(5, t)
    if a:
        emo("🐘", 540, 900, 560, a)
        if t > T("back", "of") - 0.3: glow(d, 380, 720, 90, (255, 230, 120), a)
    pill(d, "3x MORE THAN YOU", 1380, fade(t, T("three", "times") - 0.2, T("who's") - 0.2), (250, 204, 21))
    pill(d, "WHO'S SMARTER?", 1380, fade(t, T("who's") - 0.2, DUR + 1), (239, 68, 68))
