# The Colder It Gets, The Weirder It Gets. Runs inside shorts/make_short.py.
LABEL = "TEMPERATURE"
START, EPS = 20.0, 273.15                 # the counter eases in kelvin (v + 273.15), which never reaches zero
def FMT(v):
    k = v + EPS
    if k > 0.5: return "%d °C" % round(v)
    if k >= 1e-5: return "-273.15 °C"
    return "%.*f °C" % (min(12, int(-math.log10(k)) + 1), v)      # more 9s the closer it gets
STOPS = [(T("minus", "forty"), -40), (T("minus", "eighty"), -89.2), (T("minus", "one", "hundred", "seventy"), -173),
         (T("minus", "two", "hundred", "thirty"), -235), (T("minus", "two", "hundred", "seventy", "two"), -272),
         (T("minus", "two", "hundred", "seventy", "three"), -273.15 + 2e-5), (T("thirty", "eight"), -273.15 + 3.8e-11)]
BG0, BG1 = ((60, 110, 170), (20, 40, 80)), ((0, 8, 20), (0, 0, 0))
DOTS, RISE, RAYS, SURFACE, PING, PITCH = (230, 245, 255), -1, False, False, False, 1.2
YELLOW = {"celsius", "fahrenheit", "antarctica", "moon", "two", "weeks", "triton", "neptune", "volcanoes", "boomerang",
          "nebula", "absolute", "zero", "atoms", "trillionths", "lab", "minus"}
RED = {"weirder", "coldest", "wrong", "nothing", "never"}
SFX = [[T("absolute"), "thud", 0.7], [T("lab"), "ding", 0.5]]

def facts(d, t):
    a = fade(t, -1, T("minus", "forty") - 0.1)
    if a:
        d.rounded_rectangle([W / 2 - 45, 450, W / 2 + 45, 1000], radius=45, outline=(255, 255, 255, int(255 * a)), width=10)
        lvl = 560 + 420 * ease(t / 2.5)
        d.rounded_rectangle([W / 2 - 25, lvl, W / 2 + 25, 1010], radius=25, fill=(96, 165, 250, int(255 * a)))
        circ(d, W / 2, 1040, 85, fill=(96, 165, 250, int(255 * a)), outline=(255, 255, 255, int(255 * a)), width=10)
    pill(d, "-40 °C = -40 °F", 820, fade(t, T("celsius") - 0.1, T("minus", "eighty") - 0.2), (120, 200, 255), 110)
    a = fade(t, T("coldest") - 0.4, T("minus", "one", "hundred", "seventy") - 0.2)
    if a:
        d.polygon([(0, 900), (300, 820), (620, 880), (W, 800), (W, 1300), (0, 1300)], fill=(235, 245, 255, int(255 * a)))
        d.polygon([(0, 1000), (400, 960), (W, 1010), (W, 1300), (0, 1300)], fill=(200, 225, 245, int(255 * a)))
    pill(d, "ANTARCTICA, 1983", 1180, fade(t, T("antarctica") - 0.1, T("minus", "one", "hundred", "seventy") - 0.2))
    a = fade(t, T("moon") - 0.3, T("minus", "two", "hundred", "thirty") - 0.2)
    if a:
        planet(d, W / 2, 820, 280, (170, 170, 180), a, spots=[(-90, -60, 50, (140, 140, 152)), (80, 50, 70, (150, 150, 160))])
        d.chord([W / 2 - 280, 540, W / 2 + 280, 1100], 90, 270, fill=(20, 22, 30, int(200 * a)))
    pill(d, "1 NIGHT = 2 WEEKS", 1180, fade(t, T("weeks") - 0.3, T("minus", "two", "hundred", "thirty") - 0.2))
    a = fade(t, T("triton") - 0.3, T("minus", "two", "hundred", "seventy", "two") - 0.2)
    if a:
        planet(d, W / 2 + 330, 560, 200, (70, 110, 230), a, bands=[(-60, 20, (90, 130, 240)), (50, 26, (60, 95, 210))])
        planet(d, W / 2 - 60, 900, 190, (225, 200, 205), a, spots=[(-50, 40, 40, (200, 175, 180)), (60, -50, 30, (205, 180, 185))])
        for k, x in enumerate((-160, -60, 40)):
            h = 160 + 40 * math.sin(t * 3 + k)
            d.line([(W / 2 - 60 + x, 720), (W / 2 - 60 + x + 10, 720 - h)], fill=(240, 240, 255, int(200 * a)), width=10)
    pill(d, "ICE VOLCANOES", 1180, fade(t, T("volcanoes") - 0.2, T("wrong") - 0.3), (120, 200, 255))
    pill(d, "IT ORBITS BACKWARDS", 1180, fade(t, T("wrong") - 0.3, T("minus", "two", "hundred", "seventy", "two") - 0.2), (239, 68, 68))
    a = fade(t, T("boomerang") - 0.3, T("minus", "two", "hundred", "seventy", "three") - 0.2)
    if a:
        for sx in (-1, 1):
            for k in range(4):
                r = 120 + k * 50
                d.ellipse([W / 2 + sx * (60 + r * 0.9) - r, 820 - r * 0.55, W / 2 + sx * (60 + r * 0.9) + r, 820 + r * 0.55], fill=(120, 170, 255, int(40 * a)))
        glow(d, W / 2, 820, 30, (220, 235, 255), a, 2.5)
    pill(d, "COLDER THAN EMPTY SPACE", 1180, fade(t, T("empty") - 0.2, T("minus", "two", "hundred", "seventy", "three") - 0.2))
    a = fade(t, T("absolute") - 0.3, T("thirty", "eight") - 0.2)
    if a:
        jig = max(0.05, 1 - (t - T("absolute")) / 2.5) * 40
        rs2 = np.random.RandomState(int(t * 20))
        for k in range(25):
            x, y = 260 + (k % 5) * 140, 540 + (k // 5) * 130
            circ(d, x + rs2.uniform(-1, 1) * jig, y + rs2.uniform(-1, 1) * jig, 34, fill=(140, 200, 255, int(230 * a)))
    pill(d, "NOTHING CAN EVER REACH IT", 1300, fade(t, T("nothing") - 0.1, T("thirty", "eight") - 0.2), (239, 68, 68))
    a = fade(t, T("twenty", "twenty") - 0.3, DUR + 1)
    if a:
        for x0, y0, x1, y1 in ((0, 520, W, 1120), (W, 520, 0, 1120), (0, 820, W, 820)):
            d.line([(x0, y0), (x1, y1)], fill=(255, 60, 80, int(150 * a)), width=8)
        glow(d, W / 2, 820, 20, (160, 220, 255), a, 3); circ(d, W / 2, 820, 14, fill=(200, 240, 255, int(255 * a)))
    pill(d, "THE COLDEST PLACE: A LAB", 1180, fade(t, T("lab") - 0.3, DUR + 1), (120, 200, 255))
