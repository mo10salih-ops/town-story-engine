# The More They Sleep, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "SLEEP EVERY DAY"
START, EPS = 0.1, 0.01
FMT = lambda v: "%d MINUTES" % round(v * 60) if v < 1 else "%d HOURS" % round(v)
STOPS = [(T("forty", "two"), 0.7), (T("two", "hours"), 2), (T("eight", "hours"), 8), (T("fifteen", "hours"), 15), (T("twenty", "hours"), 20), (T("twenty", "two"), 22)]
BG0, BG1 = ((60, 70, 140), (25, 28, 70)), ((6, 6, 24), (1, 1, 6))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 230, 255), 0, False, False, False, 0.9
YELLOW = {"frigatebird", "elephants", "you", "cat", "bat", "koala", "eucalyptus", "dolphins", "brain", "flying"}
RED = {"weirder", "never", "awake"}
SFX = [[T("dolphins") - 0.1, "sparkle", 0.7]]

def dayring(d, t, a):
    """a 24-hour ring: the blue part is the time spent asleep"""
    v = counter(t); cx, cy, r = 540, 820, 390
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 230, 150, int(110 * a)), width=34)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * v / 24, fill=(90, 140, 255, int(255 * a)), width=34)

def facts(d, t):
    a = seg(-1, t)
    if a: emo("😴", 540, 820, 480 * (0.7 + 0.3 * ease(t / 0.5)), a)
    if t > STOPS[0][0] - 0.3 and t < T("dolphins") - 0.2: dayring(d, t, fade(t, STOPS[0][0] - 0.3, T("dolphins") - 0.2))
    a = seg(0, t)
    if a:
        d.rectangle([0, 1100, W, 1340], fill=(30, 90, 160, int(200 * a)))
        emo("🐦", 540 + math.sin(t) * 60, 800 + math.sin(t * 2) * 30, 360, a)
        d.text((680, 600 - (t * 40) % 80), "z", font=font(70), fill=(255, 255, 255, int(220 * a)))
    pill(d, "IT SLEEPS WHILE FLYING", 1380, fade(t, T("sleeps", "while") - 0.2, STOPS[1][0] - 0.2))
    a = seg(1, t)
    if a: emo("🐘", 540, 820, 460, a)
    pill(d, "AWAKE FOR 2 WHOLE DAYS", 1380, fade(t, T("stay", "awake") - 0.2, STOPS[2][0] - 0.2), (239, 68, 68))
    a = seg(2, t)
    if a: emo("🛌", 540, 830, 480, a)
    pill(d, "A THIRD OF YOUR LIFE", 1380, fade(t, T("third") - 0.2, STOPS[3][0] - 0.2))
    a = seg(3, t)
    if a: emo("🐈", 540, 840, 460, a)
    pill(d, "ALMOST 2/3 OF ITS LIFE", 1380, fade(t, T("two", "thirds") - 0.2, STOPS[4][0] - 0.2))
    a = seg(4, t)
    if a: d.line([(250, 520), (830, 520)], fill=(110, 75, 45, int(255 * a)), width=24); emo("🦇", 540, 760, 420, a, rot=180)
    pill(d, "UPSIDE DOWN, ALMOST ALL DAY", 1380, fade(t, T("upside") - 0.2, STOPS[5][0] - 0.2))
    a = fade(t, STOPS[5][0] - 0.3, T("dolphins") - 0.2)
    if a:
        emo("🐨", 540, 820, 460, a)
        if t > T("eucalyptus") - 0.3: emo("🌿", 820, 1080, 200, a); emo("🌿", 260, 1080, 200, a, flip=True)
    pill(d, "ITS FOOD HAS ALMOST NO ENERGY", 1380, fade(t, T("eucalyptus") - 0.2, T("dolphins") - 0.2))
    a = fade(t, T("dolphins") - 0.3, DUR + 1)
    if a:
        d.rectangle([0, 1000, W, 1340], fill=(30, 100, 170, int(200 * a)))
        emo("🐬", 540 + math.sin(t * 1.5) * 120, 1080 + math.cos(t * 3) * 30, 300, a, flip=math.cos(t * 1.5) < 0)
        emo("🧠", 540, 640, 340, a)
        d.pieslice([360, 470, 720, 810], 90, 270, fill=(20, 25, 70, int(170 * a)))
        d.text((420, 520), "z", font=font(80), fill=(255, 255, 255, int(230 * a)))
    pill(d, "HALF ITS BRAIN SLEEPS", 1380, fade(t, T("half", "of", "their") - 0.2, DUR + 1), (90, 160, 255))
