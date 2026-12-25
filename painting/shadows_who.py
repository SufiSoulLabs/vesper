# Who they are. Read by shadows.py. One small moment each; nobody just stands there.
DOWN_L, DOWN_R = (.12, -1, .02), (-.12, -1, .02)
STILL = dict(thigh_l=(.05, -1, 0), thigh_r=(-.05, -1, 0), calf_l=(.02, -1, -.03), calf_r=(-.02, -1, -.03))


def shoulders(c):          # a child up on somebody's shoulders
    c.near(1.12, .30)
    a = Person("male", "young", "averagemuscle-averageweight", 1.52, hair="short", turn=22, head=(4, 0, 0), arm_l=(.55, -.75, .35), fore_l=(-.25, .75, .75), arm_r=(-.55, -.75, .35), fore_r=(.25, .75, .75), **STILL); a.draw(c)
    p = a.spot("head", (0, -.03, -.06)); b = Person("female", "child", tall=.98, coat=.014, legs=.012, hair="bun", turn=22, base=0, head=(-8, 0, 6), thigh_l=(.42, -.25, .9), calf_l=(.02, -1, .05), thigh_r=(-.42, -.25, .9), calf_r=(-.02, -1, .05), arm_l=(.8, .75, .1), fore_l=(.35, 1, .05), arm_r=(-.45, -.55, .6), fore_r=(.3, -.35, .8)); q = b.spot("pelvis"); b.out += p - q + [0, .06, 0]; b.off = b.off + p - q + [0, .06, 0]; b.draw(c)
def cane(c):               # an old man and his stick, hat on, as if it were Sunday
    c.near(1.30, .15, -.06)
    a = Person("male", "old", "averagemuscle-averageweight", 1.62, coat=.03, legs=.03, hair="cap", turn=58, hips=(8, 0), lean=(24, 0), head=(-20, 0, 0), arm_r=(-.15, -.9, .5), fore_r=(.0, -.55, .85), hand_r=(0, -.5, .8), arm_l=(.15, -1, -.25), fore_l=(-.25, -.8, -.5), thigh_l=(.05, -1, .1), calf_l=(0, -1, -.12), thigh_r=(-.05, -1, .22), calf_r=(0, -1, -.1)); a.draw(c)
    h = a.spot("middle_01_r"); c.line([h + [-.04, .02, 0], h + [.05, .03, 0]], .032); c.line([h + [.03, .025, 0], [h[0] + .11, 0, 0]], .024)
def embrace(c):            # two people who thought they had lost each other
    c.near(1.55, .55, .01); a = Person("male", "young", "averagemuscle-averageweight", 1.78, hair="short", at=(-.205, 0), turn=82, lean=(5, 0), head=(30, 0, 0), arm_l=(.3, -.8, .5), fore_l=(-.1, -.1, .9), hand_l=(-.3, -.8, .1), arm_r=(-.45, -.8, .42), fore_r=(.1, .02, .95), hand_r=(.2, -.9, .15), **STILL); a.draw(c)
    b = Person("female", "young", "averagemuscle-averageweight", 1.60, hair="bun", skirt=1, at=(.125, 0), turn=-82, lean=(-2, 0), head=(-14, 0, 0), arm_l=(.5, .15, .62), fore_l=(-.1, .45, .72), hand_l=(-.2, -.7, .4), arm_r=(-.4, .1, .62), fore_r=(.1, .35, .72), hand_r=(.1, -.8, .3), **STILL); b.draw(c)
def violin(c):             # she never stopped practising
    c.near(1.42, .45, -.06)
    a = Person("female", "young", "averagemuscle-averageweight", 1.66, hair="bun", skirt=1, turn=40, lean=(-4, -3), head=(8, 34, 16), arm_l=(.55, -.45, .75), fore_l=(.25, .62, .75), hand_l=(-.1, .7, .5), arm_r=(-.95, -.12, .45), fore_r=(.35, .12, .95), hand_r=(.4, -.1, .8), **STILL); a.draw(c)
    n, h, k = a.spot("neck_01", (.07, .035, .05)), a.spot("hand_l"), a.spot("middle_01_r"); u = h - n; u = u / np.linalg.norm(u); s = np.array([-u[1], u[0], 0]); L = .36
    c.hull([n + u * x + s * y for x, y in ((.0, -.05), (0, .05), (.05, .072), (.13, .055), (.13, -.055), (.05, -.072))]); c.hull([n + u * x + s * y for x, y in ((.11, -.05), (.11, .05), (.17, .06), (.23, .04), (.23, -.04), (.17, -.06))]); c.line([n + u * .2, n + u * .50], .026); c.ball(n + u * .51, .022)
    m = n + u * .17; w = m - k; w = w / np.linalg.norm(w); c.line([k - w * .03, k + w * .62], .013)
def sill(c):               # leaning on the sill, chin in hand, looking down at the street
    c.near(1.95, .98, .10); a = Person("female", "young", "averagemuscle-averageweight", 1.66, hair="curls", turn=62, hips=(10, 0), lean=(30, 0), head=(-14, 0, 0), arm_l=(.12, -.80, .62), fore_l=(-.12, .97, .16), hand_l=(-.05, .6, -.5), arm_r=(-.15, -.78, .62), fore_r=(.02, -.12, 1), hand_r=(.1, -.2, 1), **STILL); a.draw(c)
def baby(c):               # holding the small one up to see the light
    c.near(1.35, .42, -.12); a = Person("female", "young", "averagemuscle-averageweight", 1.64, hair="bun", skirt=1, turn=62, lean=(-8, 0), head=(-12, 0, 0), arm_l=(.1, .10, 1), fore_l=(-.05, .62, .8), arm_r=(-.1, .02, 1), fore_r=(.05, .60, .8), **STILL); a.draw(c); h = (a.spot("hand_l") + a.spot("hand_r")) / 2
    b = Person("female", "baby", tall=.66, coat=.012, legs=.012, hair="crop", turn=-80, base=0, head=(6, 0, 0), arm_l=(.5, .25, .8), fore_l=(.2, .4, .8), arm_r=(-.5, .25, .8), fore_r=(-.2, .5, .8), thigh_l=(.3, -.6, .7), calf_l=(.05, -1, .1), thigh_r=(-.3, -.75, .5), calf_r=(-.05, -1, -.1)); q = b.spot("spine_02"); b.out += h - q + [.05, .06, 0]; b.draw(c)
def glass(c):              # both hands on the glass, not sure it is true
    c.near(1.42, .48)
    a = Person("male", "young", "minmuscle-averageweight", 1.70, hair="curls", turn=12, lean=(8, 0), head=(-6, 10, 5), arm_l=(.60, -.05, .7), fore_l=(.18, .95, .35), hand_l=(.05, 1, .05), arm_r=(-.62, -.35, .7), fore_r=(-.10, .95, .35), hand_r=(-.05, 1, .05), **STILL); a.draw(c)
def cat(c):                # the cat, who was here the whole time, and a plant that made it
    c.near(1.12, 0)
    p = lambda x, y: np.array([x - .22, y, 0]); B = lambda x, y, r, q=None: c.ball(p(x, y), r, q)  # noqa: E731
    c.curve([p(-.10, .06), p(-.12, .20), p(-.06, .36), p(.03, .50)], .30, .15); B(-.10, .13, .17, .13); c.curve([p(.03, .44), p(.055, .24), p(.05, .02)], .13, .07); c.curve([p(-.02, .40), p(.0, .2), p(-.01, .02)], .12, .07); B(.055, .585, .088, .078); B(.12, .565, .038, .030)
    c.poly([p(-.022, .60), p(-.030, .735), p(.050, .655)]); c.poly([p(.060, .655), p(.120, .740), p(.128, .605)]); c.curve([p(-.20, .06), p(-.40, .03), p(-.50, .10), p(-.47, .22), p(-.40, .25)], .055, .035)
    q = lambda x, y: np.array([x + .52, y, 0]); c.poly([q(-.12, .22), q(.12, .22), q(.09, 0), q(-.09, 0)]); c.poly([q(-.14, .25), q(.14, .25), q(.14, .20), q(-.14, .20)])  # noqa: E731
    for a, l, bend in ((-.9, .52, -.2), (-.5, .74, -.12), (-.12, .92, .04), (.25, .84, .12), (.6, .66, .2), (1.0, .48, .22)):
        tip = np.array([np.sin(a) * l * .75, .24 + np.cos(a) * l]); half = np.array([np.sin(a) * l * .28, .24 + l * .50 * np.cos(a * .5)]); c.curve([q(0, .2), q(*half), q(*tip)], .014, .010)
        for t in (.35, .5, .65, .8, .95):
            m = (1 - t) ** 2 * np.array([0, .2]) + 2 * t * (1 - t) * (2 * half - .5 * (np.array([0, .2]) + tip)) + t * t * tip
            for s in (-1, 1): e = np.array([np.cos(-a + s * 1.0 + 1.57), np.sin(-a + s * 1.0 + 1.57)]) * .115 * (1.15 - t * .5); n = np.array([-e[1], e[0]]) * .30; c.poly([q(*m), q(*(m + e * .45 + n)), q(*(m + e)), q(*(m + e * .45 - n))])
def combing(c):            # letting her hair down
    c.near(1.55, .50, -.02); a = Person("female", "young", "averagemuscle-averageweight", 1.66, hair="short", skirt=1, turn=70, lean=(-10, 0), head=(-20, 0, 0), arm_l=(.2, .80, .75), fore_l=(-.15, .55, -.85), hand_l=(-.1, -.4, -.9), arm_r=(-.3, .45, .85), fore_r=(.1, .85, -.45), hand_r=(.1, .2, -1), **STILL); a.draw(c)
    for k in range(9): u = k / 8; e = a.onhead((0, .06 - u * .10, -.085)); c.curve([e, e + [-.09 - .05 * (1 - u), -.12, 0], e + [-.10 - .09 * (1 - u), -.36, 0], e + [-.12 - .05 * (1 - u) + .02 * np.sin(k * 2.4), -.66 + .07 * np.sin(k * 1.9), 0]], .080, .014)
def dance(c):              # there is music again
    c.near(1.30, .22); a = Person("male", "young", "averagemuscle-averageweight", 1.74, hair="short", at=(-.24, 0), turn=66, lean=(-2, 5), head=(6, 0, -4), arm_l=(.75, .25, .75), fore_l=(.05, .62, .75), arm_r=(-.55, -.55, .62), fore_r=(.35, .02, .92), thigh_l=(.05, -1, .28), calf_l=(0, -1, -.05), thigh_r=(-.05, -1, -.12), calf_r=(0, -1, -.35)); a.draw(c)
    b = Person("female", "young", "averagemuscle-averageweight", 1.62, hair="bun", skirt=1, at=(.24, 0), turn=-66, lean=(-20, -6), head=(-22, 0, 0), arm_r=(-.75, .40, .72), fore_r=(-.05, .70, .65), arm_l=(.45, .05, .9), fore_l=(-.1, .25, .9), thigh_l=(.05, -1, .35), calf_l=(0, -1, -.1), thigh_r=(-.05, -1, -.25), calf_r=(0, -.8, -.7)); b.draw(c); q = lambda x, y: b.spot("pelvis") + [x, y, 0]  # noqa: E731
    c.poly([q(-.10, .02), q(.13, .02), q(.26, -.30), q(.44, -.62), q(.30, -.70), q(.10, -.72), q(-.14, -.66)])
def watering(c):           # the plants first
    c.near(1.18, 0, .0)
    a = Person("female", "old", "averagemuscle-averageweight", 1.56, coat=.026, hair="bun", skirt=1, at=(-.30, 0), turn=74, hips=(5, 0), lean=(14, 0), head=(12, 0, 0), arm_l=(.1, -.35, .9), fore_l=(0, .02, 1), arm_r=(-.1, -.55, .8), fore_r=(.05, -.05, 1), **STILL); a.draw(c); h = a.spot("middle_01_l"); H = lambda x, y: h + [x, y, 0]  # noqa: E731
    c.poly([H(-.03, .03), H(.13, .03), H(.12, -.13), H(-.02, -.13)]); c.curve([H(-.03, 0), H(-.09, .02), H(-.08, -.09), H(-.02, -.11)], .016); c.line([H(.11, -.10), H(.27, .045)], .026); c.poly([H(.25, .06), H(.29, .015), H(.32, .055), H(.29, .09)])
    x = h[0] + .40; q = lambda a, b: np.array([x + a, b, 0]); c.poly([q(-.10, .62), q(.10, .62), q(.075, .44), q(-.075, .44)]); c.poly([q(-.17, .44), q(.17, .44), q(.17, .40), q(-.17, .40)]); [c.line([q(s * .13, .41), q(s * .17, 0)], .024) for s in (-1, 1)]  # noqa: E731
    for t, l in ((-.95, .24), (-.5, .33), (0, .37), (.45, .33), (.95, .25)): e = np.array([np.sin(t), np.cos(t)]) * l; n = np.array([e[1], -e[0]]) * .20; c.poly([q(0, .60), q(*(e * .5 + n + [0, .61])), q(*(e + [0, .61])), q(*(e * .5 - n + [0, .61]))])
def reading(c):            # reading to somebody small
    c.near(1.32, 0, .02)
    a = Person("female", "old", "averagemuscle-averageweight", 1.62, coat=.03, hair="bun", skirt=1, at=(-.18, 0), turn=62, hips=(-6, 0), lean=(12, 0), head=(22, 0, 0), arm_l=(.15, -.75, .55), fore_l=(-.10, .15, 1), arm_r=(-.15, -.75, .55), fore_r=(.12, .15, 1), thigh_l=(.1, -.05, 1), calf_l=(0, -1, .05), thigh_r=(-.1, -.05, 1), calf_r=(0, -1, .1)); a.draw(c); p, h = a.spot("pelvis"), (a.spot("hand_l") + a.spot("hand_r")) / 2
    c.curve([[p[0] - .34, 0, 0], [p[0] - .30, .5, 0], [p[0] - .32, 1.02, 0], [p[0] - .36, 1.16, 0]], .10, .07); c.hull([[p[0] - .32, p[1] - .06, 0], [p[0] + .28, p[1] - .06, 0], [p[0] + .28, p[1] - .16, 0], [p[0] - .32, p[1] - .16, 0]]); c.line([[p[0] + .24, p[1] - .12, 0], [p[0] + .24, 0, 0]], .05); c.poly([h + [.02, -.02, 0], h + [.20, .13, 0], h + [.22, .11, 0], h + [.05, -.05, 0]]); c.poly([h + [.02, -.02, 0], h + [-.04, .17, 0], h + [-.02, .19, 0], h + [.06, -.01, 0]])
    b = Person("male", "child", tall=1.02, coat=.014, legs=.014, hair="curls", at=(.52, 0), turn=-58, lean=(6, 0), head=(-6, 0, 6), arm_l=(.1, -.6, .8), fore_l=(-.2, .1, 1), arm_r=(-.15, -1, .1), fore_r=(.1, -.8, .5), **STILL); b.draw(c)
def both(c):               # both arms up
    c.near(1.22, .42)
    a = Person("male", "young", "averagemuscle-averageweight", 1.62, hair="curls", turn=14, lean=(-8, 3), head=(-16, 0, -5), arm_l=(.70, .75, .1), fore_l=(.12, 1, .1), hand_l=(.15, 1, 0), arm_r=(-.62, .85, .1), fore_r=(-.38, 1, .1), hand_r=(-.1, 1, 0), **STILL); a.draw(c)
def wave(c):               # a big slow wave, the other hand on her heart
    c.near(1.28, .45, .06)
    a = Person("female", "young", "averagemuscle-averageweight", 1.64, hair="long", skirt=1, turn=-20, lean=(-3, -5), head=(-10, 0, 8), arm_r=(-.55, .95, .1), fore_r=(-.42, 1, .1), hand_r=(-.45, 1, .1), arm_l=(.45, -.85, .25), fore_l=(-.75, .42, .55), hand_l=(-.9, .3, .1), **STILL); a.draw(c)
def lifted(c):             # mother and daughter, hands held high together
    c.near(1.18, .35)
    a = Person("female", "young", "averagemuscle-averageweight", 1.64, hair="bob", at=(-.26, 0), turn=16, lean=(-4, 0), head=(-8, 12, -6), arm_l=(.75, .45, .15), fore_l=(.45, .85, .05), arm_r=(-.6, .9, .1), fore_r=(-.18, 1, .1), **STILL); a.draw(c)
    b = Person("female", "child", tall=1.12, coat=.014, legs=.012, hair="bun", skirt=1, at=(.38, .10), turn=-12, lean=(-8, 0), head=(-14, 0, 0), arm_r=(-.35, .95, .1), fore_r=(-.2, 1, .05), arm_l=(.65, .8, .1), fore_l=(.3, 1, .1), thigh_l=(.1, -1, .1), calf_l=(.05, -.9, -.4), thigh_r=(-.08, -1, .05), calf_r=(-.02, -1, -.35)); b.draw(c)
def hat(c):                # an old man, waving his hat
    c.near(1.20, .42, -.06)
    a = Person("male", "old", "averagemuscle-averageweight", 1.64, coat=.028, legs=.03, hair="crop", turn=24, lean=(4, 2), head=(-12, 0, -4), arm_l=(.55, .75, .2), fore_l=(.32, 1, .1), hand_l=(.35, 1, .1), arm_r=(-.40, -.85, .2), fore_r=(.35, -.35, .8), **STILL); a.draw(c); h = a.spot("middle_01_l", (0, 0, 0)); u = np.array([.94, .34, 0]); n = np.array([-.34, .94, 0])
    c.hull([h + u * x + n * y for x, y in ((-.05, .015), (.25, .015), (.25, .035), (-.05, .035))]); c.hull([h + u * x + n * y for x, y in ((.02, .03), (.18, .03), (.165, .14), (.13, .125), (.10, .115), (.06, .125), (.035, .14))])
WHO = [shoulders, cane, embrace, violin, sill, baby, glass, cat, combing, dance, watering, reading, both, wave, lifted, hat]
