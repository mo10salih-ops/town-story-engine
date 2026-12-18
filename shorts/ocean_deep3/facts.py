# The Deeper You Go, The Creepier The Ocean Gets: part 3. Runs inside shorts/make_short.py.
STOPS = [(T("ten", "meters"), 10), (T("seven", "hundred"), 700), (T("one", "thousand"), 1000),
         (T("two", "thousand", "five"), 2500), (T("four", "thousand"), 4000)]
YELLOW = {"glow", "vampire", "squid", "snow", "light", "sperm", "whales", "loudest", "hydrothermal", "vents", "four", "hundred",
          "degrees", "worms", "dumbo", "octopus", "deeper", "thousand", "twice"}
RED = {"hell", "blood", "boil", "scariest", "discovered", "dead"}
SFX = [[T("hell"), "thud", 0.7], [T("loudest"), "whoosh", 0.6], [T("discovered"), "ui_glitch", 0.5]]

def eye(d, t, te, cy=820):
    if t <= te: return
    op = ease((t - te) / 0.6); ew, eh = 300, 120 * op
    if eh > 1:
        glow(d, W / 2, cy, 330, (255, 200, 40), 0.6, 1.2)
        d.chord([W / 2 - ew, cy - eh, W / 2 + ew, cy + eh], 0, 360, fill=(240, 190, 30, 255))
        d.ellipse([W / 2 - 22, cy - min(eh, 110), W / 2 + 22, cy + min(eh, 110)], fill=(5, 5, 5, 255))

def facts(d, t):
    pill(d, "PART 3", 1160, fade(t, 0.1, T("ten", "meters") - 0.2), (239, 68, 68), 90)
    a = fade(t, T("ten", "meters") - 0.3, T("seven", "hundred") - 0.2)
    if a:
        r = 220 - 80 * ease((t - T("squeezing")) / 0.8)
        circ(d, W / 2, 820, r, fill=(239, 68, 68, int(230 * a)))
        d.polygon([(W / 2 - 18, 820 + r - 4), (W / 2 + 18, 820 + r - 4), (W / 2, 820 + r + 30)], fill=(239, 68, 68, int(230 * a)))
    pill(d, "2x THE PRESSURE", 1180, fade(t, T("twice") - 0.1, T("seven", "hundred") - 0.2))
    a = fade(t, T("vampire") - 0.3, T("one", "thousand") - 0.2)
    if a:
        cx, cy = W / 2, 800 + math.sin(t * 1.5) * 20
        fl = 0.8 + 0.2 * math.sin(t * 2)
        d.polygon([(cx, cy - 230)] + [(cx + math.sin(u) * 300 * fl, cy + 60 + math.cos(u) * 40 + 120 * abs(math.sin(u * 2))) for u in np.linspace(-1.4, 1.4, 15)], fill=(110, 20, 40, int(240 * a)))
        d.ellipse([cx - 90, cy - 260, cx + 90, cy - 20], fill=(140, 30, 50, int(255 * a)))
        for ex in (-45, 45):
            glow(d, cx + ex, cy - 90, 22, (90, 160, 255), a, 2)
            circ(d, cx + ex, cy - 90, 22, fill=(120, 190, 255, int(255 * a)))
    pill(d, "VAMPIRE SQUID FROM HELL", 1180, fade(t, T("hell") - 0.2, T("snow") - 0.3), (239, 68, 68))
    pill(d, "IT EATS MARINE SNOW", 1180, fade(t, T("snow") - 0.2, T("one", "thousand") - 0.2))
    a = fade(t, T("light") - 0.6, T("sperm") - 0.2)
    if a:
        rs2 = np.random.RandomState(6)
        for k in range(14):
            x, y = rs2.uniform(120, 960), rs2.uniform(480, 1150) + math.sin(t + k) * 15
            c = [(80, 255, 200), (120, 160, 255), (255, 120, 220), (200, 255, 120)][k % 4]
            g = a * (0.5 + 0.5 * math.sin(t * 3 + k * 1.7))
            glow(d, x, y, 24, c, g, 2.2)
            d.chord([x - 30, y - 30, x + 30, y + 20], 180, 360, fill=c + (int(230 * g),))
            for j in range(3): d.line([(x - 15 + j * 15, y), (x - 15 + j * 15 + math.sin(t * 4 + j) * 6, y + 50)], fill=c + (int(200 * g),), width=3)
    pill(d, "MOST MAKE THEIR OWN LIGHT", 1300, fade(t, T("light") - 0.1, T("sperm") - 0.2))
    a = fade(t, T("sperm") - 0.3, T("two", "thousand", "five") - 0.2)
    if a:
        cx, cy, c = W / 2 - 40, 820, (80, 86, 98, int(255 * a))
        d.rounded_rectangle([cx - 20, cy - 110, cx + 330, cy + 90], radius=60, fill=c)
        poly(d, [(0, -100), (-300, -40), (-380, 0), (-300, 40), (0, 90)], cx, cy, 1, c)
        poly(d, [(-370, 0), (-460, -70 + math.sin(t * 2) * 20), (-430, 0), (-460, 70 + math.sin(t * 2) * 20)], cx, cy, 1, c)
        circ(d, cx + 200, cy + 10, 8, fill=(20, 20, 20, int(255 * a)))
        if t > T("clicks") - 0.2:
            for k in range(4):
                r = ((t - T("clicks")) * 500 + k * 90) % 360
                d.arc([cx + 330 - r, cy - r, cx + 330 + r, cy + r], -50, 50, fill=(255, 255, 255, int(200 * a * (1 - r / 360))), width=8)
    pill(d, "THE LOUDEST ANIMAL ON EARTH", 1180, fade(t, T("loudest") - 0.1, T("two", "thousand", "five") - 0.2))
    a = fade(t, T("hydrothermal") - 0.3, T("four", "thousand") - 0.2)
    if a:
        d.polygon([(0, 1100), (W, 1080), (W, H), (0, H)], fill=(24, 20, 18, int(255 * a)))
        d.polygon([(W / 2 - 110, 1100), (W / 2 - 40, 640), (W / 2 + 40, 640), (W / 2 + 110, 1100)], fill=(96, 78, 64, int(255 * a)))
        for k in range(8):
            y = 640 - ((t * 140 + k * 60) % 480); r = 40 + (640 - y) * 0.25
            circ(d, W / 2 + math.sin(t + k) * 30, y, r, fill=(90, 90, 100, int(200 * a * (y - 160) / 480)))
        glow(d, W / 2, 650, 40, (255, 140, 40), a)
        if t > T("worms") - 0.4:
            for k in range(9):
                x = W / 2 - 360 + k * 90 + (k > 4) * 220; h = 180 + (k * 37 % 80)
                d.line([(x, 1100), (x + math.sin(t + k) * 10, 1100 - h)], fill=(240, 240, 230, int(255 * a)), width=14)
                circ(d, x + math.sin(t + k) * 10, 1100 - h, 16, fill=(230, 40, 50, int(255 * a)))
    pill(d, "400 °C, BUT IT CAN'T BOIL", 1250, fade(t, T("boil") - 0.2, T("worms") - 0.3), (239, 68, 68))
    a = fade(t, T("dumbo") - 0.3, T("scariest") - 0.2)
    if a:
        cx, cy = W / 2, 820 + math.sin(t * 2) * 20; fl = math.sin(t * 5) * 0.5
        c = (245, 160, 170, int(255 * a))
        for sx in (-1, 1):
            d.polygon([(cx + sx * 110, cy - 120), (cx + sx * 230, cy - 200 - fl * 60 * sx), (cx + sx * 200, cy - 60)], fill=c)
        d.ellipse([cx - 150, cy - 260, cx + 150, cy + 60], fill=c)
        for k in range(8):
            x = cx - 140 + k * 40
            d.line([(x, cy + 30), (x + math.sin(t * 3 + k) * 15, cy + 150)], fill=c, width=22)
        for ex in (-55, 55): circ(d, cx + ex, cy - 80, 18, fill=(30, 20, 30, int(255 * a)))
    pill(d, "THE DEEPEST OCTOPUS", 1250, fade(t, T("deeper") - 0.2, T("scariest") - 0.2))
    pill(d, "MOST HAVEN'T BEEN FOUND YET", 1180, fade(t, T("discovered") - 0.1, DUR + 1), (239, 68, 68))
    eye(d, t, T("who") - 0.3)
