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


# ---- the rest of the street. `one` is a person in few words: f or m, then baby, child, young or old
SLIM, SOFT, WIDE, PLAIN = "minmuscle-minweight", "averagemuscle-maxweight", "maxmuscle-maxweight", "averagemuscle-averageweight"
def one(c, who, tall, build=PLAIN, still=True, **k):
    a = Person("female" if who[0] == "f" else "male", {"b": "baby", "c": "child", "y": "young", "o": "old"}[who[1]], build if who[1] in "yo" else PLAIN, tall, **{**(STILL if still else {}), **(dict(coat=.013, legs=.013) if who[1] in "bc" else {}), **k}); a.draw(c); return a
def tail(a, c, long=.30, up=.05):       # a ponytail, tied high
    e = a.onhead((0, .05 + up, -.10)); f = a.onhead((0, .05 + up - long * .3, -.10 - long * .45)); g = a.onhead((0, .05 + up - long, -.10 - long * .40)); c.curve([e, f, g], .085 * a.k, .012)
def afro(a, c, r=.15): c.ball(a.onhead((0, .055, -.03)), r * a.k); [c.ball(a.onhead((np.sin(t) * r * .9, .055 + np.cos(t) * r * .9, -.03)), .035 * a.k) for t in np.arange(-2.2, 2.3, .4)]
def veil(a, c):                          # a scarf over the hair, falling to the shoulders
    for x, y, z, r in ((0, .05, -.02, .115), (0, .0, -.05, .11), (.03, -.08, -.04, .11), (-.03, -.08, -.04, .11), (0, -.17, -.03, .14)): c.ball(a.onhead((x, y, z)), r * a.k)
def beard(a, c, l=.10): c.curve([a.onhead((0, -.09, .07)), a.onhead((0, -.09 - l, .085))], .09 * a.k, .03)
def seat(c, x, w=.42, h=.46, back=1, tall=1.02):
    c.line([[x - w / 2, h, 0], [x + w / 2, h, 0]], .05); [c.line([[x + s * w * .45, h, 0], [x + s * w * .5, 0, 0]], .035) for s in (-1, 1)]
    if back: c.line([[x - back * w / 2, h, 0], [x - back * (w / 2 + .05), tall, 0]], .045)
SIT = dict(thigh_l=(.12, -.06, 1), calf_l=(0, -1, .06), thigh_r=(-.12, -.06, 1), calf_r=(0, -1, -.05), still=False)
def drop(a, y=.50): d = np.array([0, y - a.spot("pelvis")[1] + .05, 0]); a.off = a.off + d; a.out = a.out + d; return a
def sat(c, who, tall, h=.50, build=PLAIN, **k):    # somebody on a chair: posed first, then set down on it
    page = c.poly; hold = Page(); a = one(hold, who, tall, build, **{**SIT, **k}); drop(a, h); a.draw(c); return a
def steam(c, x, y): [c.curve([[x + s, y, 0], [x + s + .03, y + .09, 0], [x + s - .02, y + .18, 0], [x + s + .02, y + .27, 0]], .016, .004) for s in (-.05, .04)]
def pic_(c, x, y, r, n, inner=.45): c.poly([[x + np.cos(t) * r * (1 if k % 2 else inner), y + np.sin(t) * r * (1 if k % 2 else inner), 0] for k, t in enumerate(np.linspace(0, 6.283, n * 2, endpoint=False))])


def cooking(c):            # stirring something that takes all evening
    c.near(1.28, .30, -.28); a = one(c, "fy", 1.62, SOFT, hair="short", skirt=1, turn=70, lean=(9, 0), head=(16, 0, 0), arm_l=(.15, -.62, .78), fore_l=(-.1, -.05, 1), arm_r=(-.15, -.75, .45), fore_r=(.1, .05, 1)); tail(a, c, .22); h = a.spot("middle_01_l"); c.line([h + [-.01, .10, 0], h + [.09, -.16, 0]], .022); x, y = h[0] + .12, h[1] - .12; c.poly([[x - .17, y, 0], [x + .17, y, 0], [x + .15, y - .22, 0], [x - .15, y - .22, 0]]); c.line([[x - .23, y - .05, 0], [x + .23, y - .05, 0]], .022); c.line([[x - .34, y - .25, 0], [x + .36, y - .25, 0]], .05); steam(c, x + .04, y + .05)
def guitar(c):             # the song he could not play in the dark
    c.near(1.36, .10, -.22); a = sat(c, "my", 1.76, .50, hair="curls", turn=38, lean=(12, 0), head=(20, 10, 4), arm_l=(.52, -.62, .55), fore_l=(.28, .28, .85), arm_r=(-.55, -.72, .10), fore_r=(.45, -.10, .75)); beard(a, c, .05); seat(c, a.spot("pelvis")[0], .44, .46, 0); b = (a.spot("hand_r") + a.spot("spine_01")) / 2 + [.03, -.02, 0]; h = a.spot("hand_l"); u = (h - b) * [1, 1, 0]; u /= np.linalg.norm(u); c.ball(b + u * -.04, .185); c.ball(b + u * .17, .135); c.line([b, h + u * .22], .04); c.line([h + u * .20, h + u * .32], .065)
def easel(c):              # painting the window from the inside
    c.near(1.25, .20, .02); a = one(c, "fo", 1.60, SLIM, hair="bun", skirt=1, at=(-.38, 0), turn=74, lean=(2, 0), head=(-2, 0, 0), arm_l=(.12, -.05, 1), fore_l=(-.02, .30, .95), arm_r=(-.4, -.8, .35), fore_r=(.3, .1, .9)); h = a.spot("middle_01_l"); c.line([h, h + [.19, .06, 0]], .014); p = a.spot("hand_r") + [.02, .02, 0]; c.poly([p + [x, y, 0] for x, y in ((-.04, 0), (.05, .06), (.20, .05), (.24, -.02), (.1, -.05))]); x = h[0] + .26; c.poly([[x - .02, .86, 0], [x + .02, 1.66, 0], [x + .34, 1.74, 0], [x + .30, .80, 0]]); c.line([[x + .10, 1.76, 0], [x - .10, 0, 0]], .03); c.line([[x + .10, 1.76, 0], [x + .42, 0, 0]], .03); c.line([[x - .06, .84, 0], [x + .16, .84, 0]], .04)
def phoning(c):            # calling everybody
    c.near(1.40, .46); a = one(c, "my", 1.80, SLIM, hair="short", turn=12, lean=(-3, 6), head=(2, 0, 14), arm_l=(.85, -.62, .25), fore_l=(-.62, 1, .10), hand_l=(-.5, .9, 0), arm_r=(-.55, -.85, .15), fore_r=(-.55, .75, .55), hand_r=(-.5, .5, .4)); c.line([a.onhead((.105, -.10, .03)), a.onhead((.125, .10, .0))], .045); c.curve([a.onhead((.105, -.10, .03)), a.onhead((.20, -.40, .03)), a.onhead((.34, -.30, .03)), a.onhead((.44, -.62, .03)), a.onhead((.62, -.95, 0))], .014)
def cello(c):              # low notes come through the wall
    c.near(1.28, .06, -.12); a = sat(c, "fy", 1.68, .50, hair="long", turn=68, lean=(6, 0), head=(12, 0, 0), arm_l=(.2, .05, 1), fore_l=(-.1, .85, .45), arm_r=(-.2, -.45, .9), fore_r=(.1, -.30, 1)); seat(c, a.spot("pelvis")[0], .44, .46, 0); n = a.spot("neck_01"); x, y = n[0] + .47, .16; [c.ball([x + d * .0, q, 0], r, s) for d, q, r, s in ((0, .36, .22, .20), (0, .72, .175, .17))]; c.hull([[x - .15, .36, 0], [x + .15, .36, 0], [x + .11, .72, 0], [x - .11, .72, 0]]); c.line([[x, .8, 0], [x - .06, 1.46, 0]], .045); c.ball([x - .07, 1.50, 0], .038); c.line([[x, .2, 0], [x + .02, 0, 0]], .02); h = a.spot("middle_01_r"); c.line([h + [-.10, -.03, 0], [x + .42, h[1] + .10, 0]], .016)
def tree(c):               # one foot, both hands, one breath
    c.near(1.10, .05); one(c, "fy", 1.66, SLIM, hair="bun", turn=6, still=False, arm_l=(.30, 1, .02), fore_l=(-.42, 1, .02), hand_l=(-.2, 1, 0), arm_r=(-.30, 1, .02), fore_r=(.42, 1, .02), hand_r=(.2, 1, 0), thigh_l=(.02, -1, 0), calf_l=(0, -1, 0), thigh_r=(-.92, -.38, .25), calf_r=(.96, -.22, -.05), foot_r=(.4, -.8, .2))
def knitting(c):           # it has been the same scarf since autumn
    c.near(1.38, .02); a = sat(c, "fo", 1.56, .48, SOFT, hair="bun", skirt=1, turn=64, lean=(4, 0), head=(20, 0, 0), arm_l=(.18, -.8, .45), fore_l=(-.1, .22, 1), arm_r=(-.18, -.8, .45), fore_r=(.1, .20, 1)); p = a.spot("pelvis"); h = a.spot("middle_01_l"); c.line([h + [-.10, .10, 0], h + [.10, -.04, 0]], .013); c.line([h + [.10, .11, 0], h + [-.06, -.05, 0]], .013); c.curve([h + [0, 0, 0], h + [.05, -.18, 0], h + [.02, -.40, 0], h + [.10, -.58, 0]], .09, .10); c.line([[p[0] - .26, .42, 0], [p[0] - .36, 1.14, 0]], .05); c.line([[p[0] - .28, .42, 0], [p[0] + .22, .42, 0]], .05); c.curve([[p[0] - .50, .10, 0], [p[0] - .1, .02, 0], [p[0] + .42, .12, 0]], .035); [c.line([[p[0] + s, .42, 0], [p[0] + s * 1.2, .06, 0]], .03) for s in (-.24, .2)]
def stars(c):              # looking for the first star of the evening
    c.near(1.22, .22, .04); a = one(c, "mc", 1.30, hair="crop", at=(-.30, 0), turn=74, lean=(10, 0), head=(-10, 0, 0), arm_l=(.2, -.35, .8), fore_l=(-.1, .75, .6), arm_r=(-.2, -.5, .6), fore_r=(.1, .7, .7)); e = a.onhead((0, .0, .13)); d = np.array([.80, .60, 0]); c.line([e + d * .02, e + d * .22], .05); c.line([e + d * .20, e + d * .72], .085); m = e + d * .34; [c.line([m, [m[0] + s, .0, 0]], .026) for s in (-.17, .03, .24)]
def toes(c):               # a small dancer, very serious
    c.near(1.45, .0, .0); a = one(c, "fc", 1.20, hair="bun", turn=30, still=False, head=(-6, 10, 0), arm_l=(.5, .95, .25), fore_l=(-.45, .95, .1), hand_l=(-.6, .6, 0), arm_r=(-.95, -.05, .35), fore_r=(-.8, .10, .5), thigh_l=(.02, -1, .02), calf_l=(0, -1, 0), foot_l=(0, -1, .25), thigh_r=(-.45, -.75, -.55), calf_r=(-.30, -.75, -.60), foot_r=(-.2, -.8, -.6)); p = a.spot("pelvis"); c.poly([p + [np.cos(t) * .30, np.sin(t) * .065 + .02 * np.cos(t * 9), 0] for t in np.linspace(0, 6.283, 60)])
def tea(c):                # the first warm cup
    c.near(1.55, .58, -.04); a = one(c, "mo", 1.72, SLIM, hair="bald", turn=66, lean=(4, 0), head=(6, 0, 0), arm_l=(.14, -.78, .50), fore_l=(-.10, .55, .80), arm_r=(-.14, -.80, .48), fore_r=(.12, .50, .82)); beard(a, c, .14); h = a.spot("middle_01_l"); c.poly([h + [x, y, 0] for x, y in ((-.02, .09), (.10, .09), (.09, -.03), (-.01, -.03))]); steam(c, h[0] + .05, h[1] + .13)
def laundry(c):            # sheets again, and a wind to dry them
    c.near(1.15, .22); a = one(c, "fy", 1.66, hair="short", skirt=1, at=(-.42, 0), turn=40, lean=(-4, -4), head=(-18, 0, 0), arm_l=(.55, .85, .35), fore_l=(.55, .80, .20), arm_r=(-.15, .95, .5), fore_r=(.45, .85, .35)); veil(a, c); c.curve([[-1.25, 1.98, 0], [0, 1.90, 0], [1.25, 1.98, 0]], .012); [c.poly([[x, 1.91, 0], [x + w, 1.91, 0], *[[x + w - q * w + .02 * np.sin(q * 9 + x), y + .03 * np.sin(q * 12), 0] for q in np.linspace(0, 1, 14)]]) for x, w, y in ((.10, .46, 1.02), (.64, .34, 1.28))]
def cards(c):              # two old friends and an unfinished game
    c.near(1.22, .0); a = sat(c, "mo", 1.66, .48, SOFT, hair="cap", at=(-.55, 0), turn=78, lean=(12, 0), head=(10, 0, 0), arm_l=(.1, -.55, .8), fore_l=(-.05, .35, 1), arm_r=(-.1, -.6, .8), fore_r=(.1, 0, 1)); seat(c, a.spot("pelvis")[0], .40, .43, 1); b = sat(c, "mo", 1.70, .48, SLIM, hair="bald", at=(.58, 0), turn=-78, lean=(4, 0), head=(4, 0, 0), arm_l=(.1, -.7, .6), fore_l=(-.05, .5, 1), arm_r=(-.1, -.6, .8), fore_r=(.1, .05, 1)); beard(b, c, .08); seat(c, b.spot("pelvis")[0], .40, .43, -1); c.line([[-.30, .72, 0], [.32, .72, 0]], .045); c.line([[.01, .72, 0], [.01, .04, 0]], .05); c.line([[-.14, .02, 0], [.16, .02, 0]], .04); [c.poly([h + [s * .0, .02, 0], h + [s * .03, .14, 0], h + [s * .10, .12, 0], h + [s * .06, .0, 0]]) for h, s in ((a.spot("middle_01_l"), 1), (b.spot("middle_01_l"), -1))]
def dog(c):                # he waited by the door
    c.near(1.45, .0, .05); a = one(c, "fy", 1.68, hair="long", at=(-.32, 0), turn=74, still=False, lean=(20, 0), head=(14, 0, 0), arm_l=(.1, -.25, 1), fore_l=(0, .0, 1), arm_r=(-.1, -.55, .8), fore_r=(.05, -.2, 1), thigh_l=(.1, -.10, 1), calf_l=(0, -1, -.1), thigh_r=(-.1, -1, .05), calf_r=(0, -.12, -1)); d = lambda x, y: np.array([.46 + x, y, 0]); c.curve([d(-.02, .52), d(.12, .38), d(.26, .14)], .20, .22); c.curve([d(-.02, .50), d(-.03, .28), d(-.02, .03)], .11, .06); c.curve([d(.27, .16), d(.16, .05), d(.06, .035)], .13, .07); c.ball(d(-.07, .66), .10, .09); c.curve([d(-.08, .65), d(-.20, .63)], .10, .055); c.curve([d(-.01, .72), d(.05, .62), d(.03, .54)], .07, .05); c.curve([d(.32, .08), d(.46, .10), d(.52, .24)], .05, .025)
def teddy(c):              # up past bedtime, and allowed
    c.near(1.75, .12); a = one(c, "fc", 1.02, hair="curls", turn=24, head=(-14, -10, 6), arm_l=(.55, .55, .5), fore_l=(.05, 1, .2), arm_r=(-.45, -.95, .05), fore_r=(-.15, -1, .1)); h = a.spot("middle_01_r") + [-.02, -.10, 0]; c.ball(h, .055); c.ball(h + [0, -.12, 0], .078, .085); [c.ball(h + [x, y, 0], r) for x, y, r in ((-.045, .05, .024), (.045, .05, .024), (-.085, -.09, .032), (.085, -.09, .032), (-.05, -.21, .036), (.05, -.21, .036))]
def alone(c):              # headphones, eyes shut, nobody watching
    c.near(1.18, .06); a = one(c, "my", 1.74, SLIM, turn=26, still=False, lean=(-6, 10), head=(-6, 0, 16), arm_l=(.95, .25, .25), fore_l=(.15, 1, .2), arm_r=(-.95, -.25, .2), fore_r=(-.55, -.75, .5), thigh_l=(.42, -.85, .45), calf_l=(-.05, -1, -.35), thigh_r=(-.35, -1, .0), calf_r=(-.1, -1, -.25)); afro(a, c); [c.ball(a.onhead((s * .088, -.01, 0)), .044, .055) for s in (-1, 1)]
def wheels(c):             # her chair, her plant, her window
    c.near(1.32, .0); a = sat(c, "fy", 1.66, .52, hair="bob", turn=66, lean=(4, 0), head=(4, 0, 0), arm_l=(.15, -.7, .6), fore_l=(-.05, .25, 1), arm_r=(-.15, -.7, .6), fore_r=(.1, .25, 1)); p = a.spot("pelvis"); x = p[0] - .02
    for t in np.linspace(0, 6.283, 90): c.ball([x + np.cos(t) * .30, .31 + np.sin(t) * .30, 0], .017)
    [c.line([[x, .31, 0], [x + np.cos(t) * .3, .31 + np.sin(t) * .3, 0]], .008) for t in np.arange(.2, 6.2, .52)]; c.ball([x + .52, .08, 0], .08); c.line([[x - .24, .50, 0], [x + .32, .50, 0]], .05); c.line([[x - .24, .50, 0], [x - .30, 1.06, 0]], .045); c.line([[x - .30, 1.06, 0], [x - .42, 1.08, 0]], .035); c.line([[x + .32, .5, 0], [x + .52, .08, 0]], .03); h = a.spot("middle_01_l") + [.04, .03, 0]; c.poly([h + [-.07, .07, 0], h + [.07, .07, 0], h + [.05, -.06, 0], h + [-.05, -.06, 0]]); [c.curve([h + [0, .06, 0], h + [np.sin(t) * l * .5, .07 + l * .7, 0], h + [np.sin(t) * l, .08 + np.cos(t) * l, 0]], .02, .055, 14) for t, l in ((-.7, .22), (-.1, .30), (.55, .25), (1.1, .18))]
def jumping(c):            # the bed is a boat, or a cloud
    c.near(1.02, .0); one(c, "mc", 1.12, hair="crop", turn=20, base=-.66, still=False, head=(-8, 0, 6), arm_l=(.85, .70, .1), fore_l=(.55, .9, .1), arm_r=(-.9, .45, .1), fore_r=(-.75, .75, .1), thigh_l=(.45, -.45, .75), calf_l=(.1, -.9, -.6), thigh_r=(-.5, -.55, .55), calf_r=(-.1, -.7, -.8)); c.curve([[-.72, .40, 0], [0, .33, 0], [.72, .40, 0]], .16); c.line([[-.78, 0, 0], [-.78, .74, 0]], .05); c.line([[.78, 0, 0], [.78, .60, 0]], .05); c.line([[-.78, .24, 0], [.78, .24, 0]], .10); c.poly([[.36, .86, 0], [.64, .98, 0], [.70, .80, 0], [.44, .68, 0]])
def trumpet(c):            # everybody in the building knows him now
    c.near(1.36, .46, -.02); a = one(c, "mo", 1.70, WIDE, hair="cap", turn=66, lean=(-8, 0), head=(-14, 0, 0), arm_l=(.25, -.25, .9), fore_l=(-.25, .60, .75), arm_r=(-.45, -.15, .8), fore_r=(.3, .55, .8)); m = a.onhead((0, -.055, .125)); d = np.array([.95, .30, 0]); n = np.array([-.30, .95, 0]); c.line([m, m + d * .46], .024); c.line([m + d * .10 - n * .05, m + d * .34 - n * .05], .022); c.ball(m + d * .10 - n * .025, .034); c.ball(m + d * .34 - n * .025, .034); c.poly([m + d * .42 + n * .012, m + d * .52 + n * .035, m + d * .60 + n * .105, m + d * .60 - n * .105, m + d * .52 - n * .035, m + d * .42 - n * .012])
def piggy(c):              # home on somebody's back
    c.near(1.22, .22); a = one(c, "my", 1.80, hair="short", turn=76, lean=(18, 0), head=(-14, 0, 0), arm_l=(.2, -.9, -.1), fore_l=(-.1, -.1, -.6), arm_r=(-.2, -.9, -.1), fore_r=(.1, -.1, -.6), thigh_l=(.05, -1, .22), calf_l=(0, -1, -.2), thigh_r=(-.05, -1, -.12), calf_r=(0, -1, -.3), still=False); hold = Page(); b = Person("female", "child", tall=1.02, coat=.013, legs=.013, hair="short", turn=76, base=0, lean=(22, 0), head=(-10, 0, 0), arm_l=(.2, .1, 1), fore_l=(-.1, -.5, .8), arm_r=(-.2, .1, 1), fore_r=(.1, -.5, .8), thigh_l=(.3, -.35, .9), calf_l=(0, -.9, .3), thigh_r=(-.3, -.35, .9), calf_r=(0, -.9, .3)); d = a.spot("spine_02", (0, .02, -.24)) - b.spot("spine_01"); b.out += d; b.off = b.off + d; b.draw(c); tail(b, c, .26)

def cage(c):               # an empty room: the bird stayed
    c.near(1.35, .0); x = .0; c.line([[x, 0, 0], [x, .85, 0]], .035); c.line([[x - .18, .02, 0], [x + .18, .02, 0]], .045); c.line([[x - .22, .88, 0], [x + .22, .88, 0]], .05); [c.curve([[x + s * .21, .88, 0], [x + s * .23, 1.20, 0], [x + s * .16, 1.42, 0], [x, 1.52, 0]], .012) for s in (-1, -.6, -.2, .2, .6, 1)]; c.ball([x, 1.56, 0], .03); c.line([[x - .16, 1.10, 0], [x + .16, 1.10, 0]], .014); c.curve([[x - .10, 1.05, 0], [x + .0, 1.18, 0], [x + .06, 1.24, 0]], .05, .085); c.ball([x + .07, 1.27, 0], .042); c.poly([[x + .10, 1.29, 0], [x + .15, 1.26, 0], [x + .10, 1.25, 0]])
def chair(c):              # an empty room: somebody's chair, and the lamp beside it
    c.near(1.25, .0); c.hull([[-.52, .20, 0], [.18, .20, 0], [.18, .50, 0], [-.52, .50, 0]]); c.curve([[-.46, .45, 0], [-.52, .80, 0], [-.50, 1.05, 0]], .20, .24); c.curve([[-.28, .62, 0], [.12, .62, 0]], .13, .15); [c.line([[x, .2, 0], [x, .02, 0]], .045) for x in (-.46, .12)]; c.line([[.58, 0, 0], [.58, 1.55, 0]], .028); c.line([[.42, .02, 0], [.74, .02, 0]], .04); c.poly([[.44, 1.46, 0], [.72, 1.46, 0], [.66, 1.74, 0], [.50, 1.74, 0]]); c.poly([[-.20, .70, 0], [-.02, .76, 0], [.10, .70, 0], [.10, .72, 0], [-.02, .79, 0], [-.20, .73, 0]])
def vase(c):               # an empty room: flowers nobody threw away
    c.near(1.26, .0); c.line([[-.34, .62, 0], [.34, .62, 0]], .045); [c.line([[s * .28, .62, 0], [s * .32, 0, 0]], .03) for s in (-1, 1)]; c.curve([[0, .73, 0], [0, .82, 0], [0, .92, 0]], .19, .08); c.line([[-.06, .95, 0], [.06, .95, 0]], .03)
    for t, l, r in ((-.75, .46, .085), (-.35, .62, .075), (.05, .70, .10), (.42, .56, .08), (.85, .42, .07)):
        e = [np.sin(t) * l, .94 + np.cos(t) * l, 0]; c.curve([[0, .94, 0], [np.sin(t) * l * .35, .94 + l * .62, 0], e], .014); pic_(c, e[0], e[1], r, 7, .62); c.ball(e, r * .55); q = np.array([np.sin(t) * l * .42, .94 + l * .50, 0]); c.poly([q, q + [.09, .05, 0], q + [.15, .02, 0], q + [.07, -.02, 0]])

def fist(c):               # YES
    c.near(1.14, .36); a = one(c, "my", 1.78, WIDE, hair="crop", turn=-16, lean=(-6, -6), head=(-16, 0, 8), arm_r=(-.35, 1, .1), fore_r=(-.05, 1, .05), arm_l=(.60, -.75, .3), fore_l=(-.1, .35, .9)); beard(a, c, .06); c.ball(a.spot("middle_01_r"), .062)
def clapping(c):           # hands over her head
    c.near(1.16, .36); a = one(c, "fo", 1.58, SOFT, hair="bun", skirt=1, turn=10, lean=(-6, 0), head=(-14, 0, 0), arm_l=(.62, .85, .25), fore_l=(-.48, 1, .1), hand_l=(-.3, 1, 0), arm_r=(-.62, .85, .25), fore_r=(.48, 1, .1), hand_r=(.3, 1, 0))
def friends(c):            # arms round each other
    c.near(1.18, .36); a = one(c, "fy", 1.70, SLIM, at=(-.22, 0), turn=8, lean=(-2, 5), head=(-10, 0, 8), arm_r=(-.60, .90, .1), fore_r=(-.35, 1, .1), arm_l=(.95, .02, -.1), fore_l=(.9, -.05, .1)); afro(a, c, .14); b = one(c, "my", 1.76, SOFT, hair="cap", at=(.24, 0), turn=-6, lean=(-2, -5), head=(-10, 0, -6), arm_l=(.70, .75, .1), fore_l=(.40, 1, .1), arm_r=(-.9, .0, -.1), fore_r=(-.9, -.1, .1))
def onachair(c):           # so that he can see her too
    c.near(1.10, .0); a = one(c, "fc", 1.16, hair="short", turn=-14, base=-.46, lean=(-6, 0), head=(-14, 0, 0), arm_l=(.75, .85, .1), fore_l=(.45, 1, .1), arm_r=(-.80, .75, .1), fore_r=(-.55, .95, .1), thigh_l=(.16, -1, 0), calf_l=(.02, -1, 0), thigh_r=(-.16, -1, 0), calf_r=(-.02, -1, 0), still=False); tail(a, c, .22, .07); seat(c, 0, .44, .43, 1, .98)
def pots(c):               # the loudest thing in the kitchen
    c.near(1.24, .42); a = one(c, "fy", 1.62, SOFT, hair="curls", turn=30, lean=(-4, 0), head=(-10, 0, 0), arm_l=(.55, .25, .75), fore_l=(-.05, .85, .55), arm_r=(-.70, .55, .4), fore_r=(.05, 1, .3)); h = a.spot("middle_01_l"); c.line([h, h + [.13, .06, 0]], .03); c.hull([h + [x, y, 0] for x, y in ((.12, .18), (.36, .10), (.33, -.05), (.12, -.01))]); k = a.spot("middle_01_r"); c.line([k + [-.02, -.05, 0], k + [.12, .24, 0]], .02); c.ball(k + [.13, .27, 0], .035, .05)
def scarf(c):              # the brightest thing she owns
    c.near(1.10, .32, -.34); a = one(c, "fy", 1.68, hair="long", skirt=1, turn=-12, lean=(-5, -4), head=(-12, 0, 0), arm_l=(.65, .80, .1), fore_l=(.50, .95, .1), arm_r=(-.45, -.85, .2), fore_r=(-.2, -.9, .4)); h = a.spot("middle_01_l"); T = np.linspace(0, 1, 26); up = [h + [t * .86, .06 + .11 * np.sin(t * 7.5) + t * .05, 0] for t in T]; lo = [h + [t * .80 + .02, -.04 - t * .20 + .10 * np.sin(t * 7.5 + .7), 0] for t in T]; c.poly(up + lo[::-1])
def whistle(c):            # two fingers, very loud
    c.near(1.42, .52); a = one(c, "my", 1.72, hair="curls", turn=30, lean=(-5, 0), head=(-10, 0, 0), arm_l=(.75, -.35, .55), fore_l=(-.62, .72, .45), hand_l=(-.8, .3, .1), arm_r=(-.60, .90, .1), fore_r=(-.30, 1, .1))
def stick(c):              # she did not need it after all
    c.near(1.16, .32); a = one(c, "fo", 1.52, SLIM, skirt=1, turn=-22, lean=(4, 0), head=(-14, 0, 0), arm_r=(-.65, .80, .2), fore_r=(-.25, 1, .1), arm_l=(.55, .55, .5), fore_l=(.25, 1, .2)); veil(a, c); h = a.spot("middle_01_r"); c.line([h + [-.42, -.10, 0], h + [.34, .14, 0]], .024); c.curve([h + [.34, .14, 0], h + [.43, .15, 0], h + [.44, .06, 0]], .024)
def ride(c):               # both hands off the wheels
    c.near(1.22, .0); a = sat(c, "my", 1.76, .52, WIDE, hair="short", turn=32, lean=(-6, 0), head=(-14, 0, 0), arm_l=(.70, .85, .1), fore_l=(.35, 1, .1), arm_r=(-.75, .75, .1), fore_r=(-.45, .95, .1)); x = a.spot("pelvis")[0] - .02
    for t in np.linspace(0, 6.283, 90): c.ball([x + np.cos(t) * .27, .31 + np.sin(t) * .30, 0], .018)
    c.ball([x + .42, .08, 0], .075); c.line([[x - .24, .50, 0], [x + .30, .50, 0]], .05); c.line([[x - .24, .50, 0], [x - .28, 1.02, 0]], .045)
def petals(c):             # throwing what was left of the flowers
    c.near(1.16, .34); a = one(c, "fc", 1.28, hair="bob", skirt=1, turn=18, lean=(-8, 0), head=(-18, 0, 0), arm_l=(.60, .85, .3), fore_l=(.50, .90, .2), arm_r=(-.70, .75, .2), fore_r=(-.60, .80, .2)); r = np.random.default_rng(4)
    for k in range(26): t = r.uniform(-1.25, 1.25); l = r.uniform(.72, 1.22); p = np.array([np.sin(t) * l, .95 + np.cos(t) * l, 0]); q = r.uniform(0, 6.28); u = np.array([np.cos(q), np.sin(q), 0]); v = np.array([-u[1], u[0], 0]); c.poly([p - u * .035, p + v * .016, p + u * .035, p - v * .016])
# 0 to 29 live here, 30 to 33 are rooms with nobody in them just now, 34 to 47 come to the window for him
WHO = [shoulders, cane, embrace, violin, sill, baby, glass, combing, dance, watering, reading, cooking, guitar, easel, phoning, cello, tree, knitting, stars, toes, tea, laundry, cards, dog, teddy, alone, wheels, jumping, trumpet, piggy, cat, cage, chair, vase, both, wave, lifted, hat, fist, clapping, friends, onachair, pots, scarf, whistle, stick, ride, petals]
