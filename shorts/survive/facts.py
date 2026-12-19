# The Longer You Go Without, The Scarier It Gets. Runs inside shorts/make_short.py.
LABEL = "TIME WITHOUT IT"
START, EPS = 0.5, 0.01
FMT = lambda v: "%d SECONDS" % round(v * 60) if v < 1 else "%d MINUTES" % round(v) if v < 60 else "%d HOURS" % round(v / 60) if v < 2880 else "%d DAYS" % round(v / 1440)
STOPS = [(T("three", "minutes"), 3), (T("over", "twenty", "minutes"), 20), (T("three", "days"), 4320), (T("eleven", "days"), 15840),
         (T("eighteen", "days"), 25920), (T("three", "hundred", "eighty"), 550080)]
BG0, BG1 = ((70, 82, 105), (30, 36, 52)), ((10, 10, 18), (2, 2, 5))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (220, 230, 255), 0, False, False, True, 0.85
YELLOW = {"air", "breath", "oxygen", "water", "randy", "gardner", "austria", "scotland", "vitamins", "awake", "walls"}
RED = {"scarier", "damaged", "dangerous", "forgot", "never"}
SFX = [[T("forgot") - 0.1, "metal_heavy", 0.7], [T("never", "try") - 0.1, "thud", 0.9]]

def facts(d, t):
    a = seg(-1, t)
    if a: emo("⏱", 540, 840, 500 * (0.7 + 0.3 * ease(t / 0.5)), a)
    a = seg(0, t)
    if a:
        emo("🫁", 540, 820, 460 * (1 + 0.05 * math.sin(t * 3)), a)
        if t > T("brain") - 0.3: glow(d, 820, 540, 90, (255, 60, 60), a); emo("🧠", 820, 540, 200, a)
    pill(d, "BRAIN DAMAGE IN MINUTES", 1380, fade(t, T("brain") - 0.2, STOPS[1][0] - 0.2), (239, 68, 68))
    a = seg(1, t)
    if a:
        d.rectangle([0, 330, W, 1340], fill=(20, 90, 160, int(160 * a)))
        emo("🤿", 540, 820, 420, a)
        for j in range(8): circ(d, 520 + 40 * math.sin(j + t), 600 - ((t * 120 + j * 60) % 300), 14, outline=(230, 250, 255, int(200 * a)), width=4)
    pill(d, "AFTER BREATHING PURE OXYGEN", 1380, fade(t, T("pure") - 0.2, STOPS[2][0] - 0.2))
    a = seg(2, t)
    if a:
        d.ellipse([-400, 1100, W + 400, 1900], fill=(225, 185, 110, int(255 * a)))
        emo("☀", 820, 480, 240, a); emo("💧", 480, 860, 300 * (1 - 0.4 * ease((t - STOPS[2][0]) / 4)), a)
    a = seg(3, t)
    if a:
        emo("😵", 540, 860, 420, a)
        for j in range(3):
            g = a * max(0, math.sin(t * 1.5 + j * 2)) * ease((t - T("seeing") + 0.3) / 0.5)
            emo("👻", 220 + j * 320, 520 + (j % 2) * 140, 160, g * 0.7)
    pill(d, "HE SAW THINGS THAT WEREN'T THERE", 1380, fade(t, T("seeing") - 0.2, T("today") - 0.2), (239, 68, 68))
    pill(d, "TOO DANGEROUS FOR RECORDS", 1380, fade(t, T("today") - 0.2, STOPS[4][0] - 0.2), (239, 68, 68))
    a = seg(4, t)
    if a:
        d.rectangle([180, 450, 900, 1330], fill=(60, 60, 70, int(255 * a)))
        emo("🧍", 540, 1050, 380, a)
        for j in range(4):
            y = 520 + ((t * 90 + j * 170) % 600); emo("💧", 230 + (j % 2) * 600, y, 60, a)
        for x in range(200, 900, 70): d.rectangle([x, 450, x + 18, 1330], fill=(150, 155, 165, int(255 * a)))
    pill(d, "FORGOTTEN IN A POLICE CELL", 1380, fade(t, T("forgot") - 0.2, STOPS[5][0] - 0.2), (239, 68, 68))
    a = seg(5, t)
    if a:
        emo("🍽", 540, 800, 440, a)
        emo("🩺", 860, 520, 180, a * ease((t - T("doctors") + 0.3) / 0.5))
    pill(d, "382 DAYS WITHOUT FOOD", 1380, fade(t, STOPS[5][0] + 0.8, T("he", "went") - 0.2))
    pill(d, "200+ KG -> 80 KG", 1380, fade(t, T("he", "went") - 0.2, T("never", "try") - 0.2))
    pill(d, "NEVER TRY THIS", 1380, fade(t, T("never", "try") - 0.2, DUR + 1), (239, 68, 68))
