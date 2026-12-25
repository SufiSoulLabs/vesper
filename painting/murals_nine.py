# The poem, one wall at a time. Read by murals.py. Picture above, line below, and never more than one idea on a wall.
Y = "young"; AVG = "averagemuscle-averageweight"


def water(w):               # painted upside down: only the water can read it
    w.disc(512, 400, 250, CORAL, .06); m = w.disc(512, 400, 188, PEACH, .08); boat(w, 512, 470, 330)
    def waves(d):
        for k in range(5): d.line([(120 + k * 26 + x, 545 + k * 26 + 9 * np.sin(x * .03 + k)) for x in range(0, 784 - k * 52, 6)], fill=255, width=9 - k)
    w.cut(waves, BLUE, 1.4); w.words(["the water kept", "our lights on"], 512, 760, 150); w.flip()
def quiet(w):               # nobody left
    w.disc(512, 370, 290, BLUE, .06); c = Cut(480, 1010, 540); a = Person("female", "old", AVG, 1.62, coat=.03, hair="bun", skirt=1, turn=62, lean=(6, 0), head=(10, 0, 0), arm_l=(.15, -.75, .60), fore_l=(-.10, .95, .30), hand_l=(-.05, .9, -.25), arm_r=(-.2, -.95, .25), fore_r=(.4, -.05, .85), **STILL); c.person(a, .60, .34, .26); c.spray(w, INK, ROSE, CREAM, .24)
    w.a[640:] *= np.clip((740 - np.arange(640, N)) / 100, 0, 1)[:, None]; w.words(["nobody left", "we only went quiet"], 512, 800, 122)
def fed(w):                 # carrying the dark home
    w.disc(512, 420, 320, PEACH, .05); c = Cut(560, 712, 330); a = Person("male", Y, AVG, 1.62, coat=.026, hair="curls", turn=68, hips=(14, 0), lean=(30, 0), head=(-6, 0, 0), arm_l=(.25, .55, -.75), fore_l=(-.2, .55, -.65), arm_r=(-.25, .55, -.75), fore_r=(.2, .55, -.65), thigh_l=(.05, -1, .45), calf_l=(0, -1, -.15), thigh_r=(-.05, -1, -.25), calf_r=(0, -.85, -.55)); c.person(a, .75, .45, .08); x, y = c.at(a.spot("spine_03")); x -= 150; y -= 128
    m = w.disc(x, y, 160, (22, 14, 36), .03); w.disc(x - 55, y - 58, 40, NIGHT, .5, .8); w.runs(m, (22, 14, 36), 7, 170); c.spray(w, INK, CORAL, CREAM); w.words(["i carried the dark home", "and it was hungry"], 512, 835, 112)
def walk(w):                # it learned my walk
    P = dict(turn=72, lean=(8, 0), head=(4, 0, 0), arm_l=(.1, -.9, .55), fore_l=(0, -.5, .9), arm_r=(-.1, -.9, -.5), fore_r=(0, -1, -.05), thigh_l=(.03, -1, -.45), calf_l=(0, -.8, -.62), thigh_r=(-.03, -1, .52), calf_r=(0, -1, -.02))
    w.disc(620, 380, 285, ROSE, .06); c = Cut(330, 700, 372); c.person(Person("male", Y, AVG, 1.72, coat=.026, hair="curls", **P), .7, .4, .08); c.spray(w, (20, 12, 34), (20, 12, 34), CORAL, .3, .66)
    c = Cut(650, 700, 372); c.person(Person("male", Y, AVG, 1.72, coat=.026, hair="curls", **P), .85, .5, .08); c.spray(w, NIGHT, BLUE, CREAM); w.words(["it learned my walk"], 512, 850, 150)
def coat(w):                # and wore my coat
    w.disc(512, 420, 310, CORAL, .05); c = Cut(490, 735, 385); a = Person("male", Y, AVG, 1.76, coat=.03, hair="curls", turn=-30, lean=(-3, 0), head=(-8, 10, 0), arm_l=(.50, -.85, .1), fore_l=(-.45, -.55, .45), arm_r=(-.55, -.8, .1), fore_r=(.4, -.6, .45), thigh_l=(.22, -1, .05), calf_l=(.1, -1, -.05), thigh_r=(-.22, -1, .05), calf_r=(-.1, -1, -.05)); x, y = c.at(a.spot("spine_03", (0, .1, 0)))
    def edge(f, a, b): return (1 - f) * np.array(a, float) + f * np.array(b, float)
    def fold(f, q): top = edge(f, (x - 58, y - 4), (x + 60, y - 14)); low = edge(f, (x - 120, y + 455), (x + 400, y + 330)) + [0, 24 * np.sin(f * 15)]; bend = np.array([90 * f, 120 - 200 * f]) * np.sin(q * np.pi) * .8; return tuple(top + (low - top) * q + bend)
    q = np.linspace(0, 1, 40); m = w.cut(lambda d: d.polygon([fold(0, v) for v in q] + [fold(v, 1) for v in q] + [fold(1, v) for v in q[::-1]], fill=255), GOLD, 2)
    for f in (.22, .42, .62, .82): w.cut(lambda d: d.polygon([fold(f, v) for v in q] + [fold(f + .10 * v, v) for v in q[::-1]], fill=255), (226, 134, 56), 2, .9)  # noqa: B023
    w.runs(m, GOLD, 6, 90); c.person(a, .14, .10, .03, .85); c.spray(w, (22, 13, 38), (96, 44, 92), PEACH, .085, .46); w.words(["it wore my coat", "better than i did"], 512, 825, 122)
def waved(w):               # somebody waved
    w.disc(500, 370, 300, GOLD, .06); c = Cut(560, 860, 520); a = Person("female", "child", tall=1.14, coat=.016, legs=.014, hair="bun", skirt=1, turn=-62, lean=(-3, 0), head=(-10, 0, 0), arm_r=(-.35, .95, .45), fore_r=(-.10, 1, .30), hand_r=(-.1, 1, .1), arm_l=(.15, -.95, -.2), fore_l=(.05, -1, .1), **STILL); c.person(a, .62, .4, .08); c.spray(w, INK, CORAL, CREAM)
    w.a[640:] *= np.clip((740 - np.arange(640, N)) / 100, 0, 1)[:, None]; w.words(["somebody waved", "i looked behind me"], 512, 810, 122)
def heavy(w):               # heavy things also shine
    w.disc(512, 400, 330, NIGHT, .06)
    def rays(d):
        for k in range(28): a = k / 28 * 6.283; r0, r1 = 190 + 14 * (k % 2), 262 + 60 * (k % 2); d.line([(512 + np.cos(a) * r0, 380 + np.sin(a) * r0), (512 + np.cos(a) * r1, 380 + np.sin(a) * r1)], fill=255, width=9)
    w.cut(rays, GOLD, 1.5); c = Cut(512, 725, 370); a = Person("male", Y, AVG, 1.76, coat=.026, hair="curls", turn=30, lean=(-4, 0), head=(26, 0, 6), arm_l=(.42, -.9, .1), fore_l=(.22, -1, .15), arm_r=(-.42, -.9, .1), fore_r=(-.22, -1, .15), thigh_l=(.14, -1, 0), calf_l=(.05, -1, -.03), thigh_r=(-.14, -1, 0), calf_r=(-.05, -1, -.03)); c.person(a, .5, .5, .1, .9, 1.02); m = c.spray(w, (24, 14, 40), GOLD, (255, 244, 200), .20, .66); w.runs(m, GOLD, 8, 120); w.words(["heavy things", "also shine"], 512, 800, 146)
def hands(w):               # open your hands
    w.disc(512, 400, 300, PEACH, .06); K = dict(coat=.02, hair="short", turn=0, arm_l=(-.05, .45, .85), fore_l=(-.02, .95, .30), hand_l=(.25, .95, .25), arm_r=(.05, .45, .85), fore_r=(.02, .95, .30), hand_r=(-.25, .95, .25), **STILL); a = Person("female", Y, AVG, 1.7, **K); c = Cut(512, 0, 1180); h = (a.spot("hand_l") + a.spot("hand_r")) / 2; c.foot = 610 + h[1] * 1180; c.cx = 512 - h[0] * 1180
    keep = W[:, [k for k, b in enumerate(BONES) if b.split("_")[0] in ("lowerarm", "hand", "index", "middle", "ring", "pinky", "thumb")]].sum(1) > .5; c.mesh(a.out, [np.array(f) for f in FACE if BODY[f[0]] and all(keep[i] for i in f)], 1.); c.spray(w, INK, CORAL, CREAM, .34, .66)
    def birds(d):
        for x, y, k, t in ((520, 372, 84, .12), (392, 292, 56, -.25), (640, 262, 64, .3), (508, 196, 44, 0), (730, 176, 34, .3), (318, 186, 30, -.2)):
            for s_, lift in ((-1, .62), (1, .80)):
                for q in np.linspace(0, 1, 60): a, b, r = s_ * 1.25 * q, lift * np.sin(q * 2.2) * (1 - .25 * q), .17 * (1 - q) ** .7 + .015; X, Y_ = x + (a * np.cos(t) - b * np.sin(t)) * k, y - (a * np.sin(t) + b * np.cos(t)) * k; d.ellipse((X - r * k, Y_ - r * k, X + r * k, Y_ + r * k), fill=255)
            d.ellipse((x - .15 * k, y - .30 * k, x + .15 * k, y + .34 * k), fill=255); d.polygon([(x - .10 * k, y + .2 * k), (x + .10 * k, y + .2 * k), (x + .16 * k, y + .62 * k), (x, y + .5 * k), (x - .16 * k, y + .62 * k)], fill=255)
    w.cut(birds, NIGHT, 1.3); w.a[700:] *= np.clip((780 - np.arange(700, N)) / 80, 0, 1)[:, None]; w.words(["open your hands"], 512, 845, 168)
def lamp(w):                # it was only ever us
    m = w.cut(lambda d: d.rectangle((262, 90, 762, 690), fill=255), GOLD, 3); w.disc(560, 300, 190, CREAM, .9, .85); c = Cut(512, 760, 372); c.person(Person("male", Y, AVG, 1.78, coat=.026, hair="curls", at=(-.205, 0), turn=82, lean=(5, 0), head=(30, 0, 0), arm_l=(.3, -.8, .5), fore_l=(-.1, -.1, .9), hand_l=(-.3, -.8, .1), arm_r=(-.45, -.8, .42), fore_r=(.1, .02, .95), hand_r=(.2, -.9, .15), **STILL), .8, .4, .06)
    c.person(Person("female", Y, AVG, 1.60, coat=.02, hair="bun", skirt=1, at=(.125, 0), turn=-82, lean=(-2, 0), head=(-14, 0, 0), arm_l=(.5, .15, .62), fore_l=(-.1, .45, .72), hand_l=(-.2, -.7, .4), arm_r=(-.4, .1, .62), fore_r=(.1, .35, .72), hand_r=(.1, -.8, .3), **STILL), .55, .5, .06); c.spray(w, INK, CORAL, CREAM)
    w.a[690:] = 0; w.cut(lambda d: (d.rectangle((250, 78, 774, 702), outline=255, width=20), d.line([(512, 80), (512, 700)], fill=255, width=12), d.line([(252, 330), (772, 330)], fill=255, width=12)), INK, 1.4, .95); w.words(["it was only ever us", "leaving a lamp on"], 512, 820, 124)
NINE = [water, quiet, fed, walk, coat, waved, heavy, hands, lamp]
