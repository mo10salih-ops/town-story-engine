# The Spicier It Gets, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "SCOVILLE HEAT UNITS"
START = 0.0
FMT = lambda v: big(v)
STOPS = [(T("zero"), 0), (T("five", "thousand"), 5000), (T("two", "hundred", "thousand"), 2e5), (T("one", "million"), 1e6), (T("two", "point", "seven"), 2.7e6),
         (T("five", "million"), 5e6), (T("sixteen", "million"), 1.6e7), (T("sixteen", "billion"), 1.6e10)]
BG0, BG1 = ((150, 85, 40), (75, 32, 15)), ((45, 0, 0), (9, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (255, 200, 120), 1, False, False, False, 1.0
YELLOW = {"bell", "jalapeno", "habanero", "ghost", "pepper", "elephants", "x", "spray", "capsaicin", "resiniferatoxin", "morocco"}
RED = {"spicier", "scarier", "pain", "burn", "hottest", "nerves"}
SFX = [[T("ghost") - 0.1, "whoosh", 0.6], [T("pain", "for") - 0.1, "thud", 0.7], [T("resiniferatoxin") - 0.1, "thud", 1.0], [T("stop", "pain") - 0.1, "sparkle", 0.7]]

def flames(d, t, a):
    h = math.log10(counter(t) + 1) / 10.2                        # the fire at the bottom grows with the heat
    for j in range(9):
        emo("🔥", 60 + j * 120, 1330 - 80 * h + 15 * math.sin(t * 9 + j), 60 + 260 * h * (0.8 + 0.2 * math.sin(t * 7 + j * 2)), a)

def facts(d, t):
    flames(d, t, 1)
    a = seg(-1, t)
    if a: emo("🌶", 540, 820, 520 * (0.7 + 0.3 * ease(t / 0.5)), a, rot=20)
    a = seg(0, t)
    if a: emo("🫑", 540, 820, 440, a)
    a = seg(1, t)
    if a: emo("🌶", 470, 820, 400, a, rot=30); emo("🙂", 820, 560, 160, a)
    a = seg(2, t)
    if a: emo("🌶", 470, 820, 440, a, rot=30); emo("😅", 820, 560, 170, a)
    pill(d, "40x HOTTER THAN A JALAPENO", 1380, fade(t, T("forty", "times") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a:
        emo("🌶", 400, 760, 380, a, rot=30); emo("👻", 760, 600, 180, a)
        if t > T("elephants") - 0.4:
            for x in range(80, 1000, 120): d.line([(x, 1000), (x, 1240)], fill=(140, 100, 60, int(255 * a)), width=14)
            d.line([(60, 1060), (1020, 1060)], fill=(200, 40, 30, int(255 * a)), width=10)
            emo("🐘", 870 + 60 * ease((t - T("elephants")) / 1.0), 1060, 260, a, flip=True)
    pill(d, "IT KEEPS ELEPHANTS AWAY", 1380, fade(t, T("elephants") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a: glow(d, 540, 800, 220, (255, 90, 30), a); emo("🌶", 470, 800, 480, a, rot=30); emo("😭", 830, 520, 180, a)
    pill(d, "HOTTEST PEPPER EVER GROWN", 1380, fade(t, T("hottest") - 0.2, T("in", "pain") - 0.2), (239, 68, 68))
    pill(d, "3.5 HOURS OF PAIN", 1380, fade(t, T("in", "pain") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        d.rounded_rectangle([200, 700, 340, 1100], radius=30, fill=(40, 40, 50, int(255 * a))); d.rectangle([230, 650, 310, 700], fill=(200, 30, 30, int(255 * a)))
        k = 0.5 + 0.5 * math.sin(t * 6)
        d.polygon([(320, 690), (950, 520 - 60 * k), (950, 860 + 60 * k)], fill=(255, 150, 60, int(110 * a)))
    pill(d, "POLICE PEPPER SPRAY", 1380, fade(t, T("police") - 0.2, STOPS[6][0] - 0.2))
    a = seg(6, t)
    if a: emo("🧪", 460, 820, 420, a, rot=-15); emo("🥽", 820, 560, 200, a)
    pill(d, "HANDLED IN PROTECTIVE SUITS", 1380, fade(t, T("protective") - 0.2, STOPS[7][0] - 0.2))
    a = seg(7, t)
    if a:
        emo("🌵", 540, 820, 520, a)
        if t > T("burn", "through") - 0.3 and t < T("and", "yet"): emo("☠", 830, 520, 170, a)
        if t > T("stop", "pain") - 0.3: emo("💊", 830, 520, 170, a)
    pill(d, "1,000x HOTTER THAN CAPSAICIN", 1380, fade(t, T("thousand", "times") - 0.2, T("stop", "pain") - 0.2), (239, 68, 68))
    pill(d, "...TO STOP PAIN", 1380, fade(t, T("stop", "pain") - 0.2, DUR + 1), (130, 230, 120))
