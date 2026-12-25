"""Vesper's own poses for the painting: they replace the ones in hero/export3d.py (POSES_FILE points here).
x forward, y to his left, z up. Hands are measured from the shoulder, feet from the ground under him. An arm is .178 long and hangs at z -.17.
Rules: one long line through the body, no two limbs doing the same, chest open, chin level. Never flat on the ground, never a frog in the air.
Standing: weight on one leg, that hip up and that shoulder down. Arms hang; held away from the body they carry two buckets.
Hands: thumbs forward when they hang (roll 60), a fist when he means it (grip 1), open only when he gives or falls. Never a spread hand at rest.
Striking: see STRIKES below."""
F = lambda x, y, z, r=0: (x, y, z, r)  # noqa: E731
FIST = dict(grip_l=1, grip_r=1)
P = {
    # up: one knee, one fist, the rest of him a long line behind
    "leap": dict(hip=(0, 0, .03), lean=4, curl=-14, hips=(-5, -14), chest=(4, 20), head=(-18, -6, 0), foot_r=F(.11, -.04, .26, -46), foot_l=F(-.17, .03, .03, -70), hand_r=(-.070, -.050, -.140), hand_l=(.060, .015, .160), elbows=.3, grip_l=1, grip_r=.8, roll_l=20, roll_r=40),
    # at the top, and coming down slowly: one leg long, one folded behind it, the arms finding their balance low
    "drift": dict(hip=(0, 0, .03), lean=8, curl=-9, hips=(-3, -8), chest=(3, 14), head=(-8, -6, 0), foot_r=F(.07, -.035, .13, -48), foot_l=F(-.20, .030, .13, -66), hand_r=(-.055, -.085, -.130), hand_l=(.075, .070, -.110), elbows=.5, grip_l=.35, grip_r=.45, roll_l=30, roll_r=30),
    # fast: head first, arms swept back
    "fall": dict(hip=(0, 0, .03), lean=38, curl=-10, hips=(0, 5), chest=(0, 8), head=(-34, 0, 0), foot_r=F(-.18, -.03, .10, -60), foot_l=F(-.27, .035, .23, -68), hand_r=(-.140, -.055, -.055), hand_l=(-.125, .075, -.030), elbows=.25, grip_l=.9, grip_r=.9, roll_l=20, roll_r=20),
    # coming down for it: chest open, one knee up, one arm high behind him and one low before him
    "drop": dict(hip=(0, 0, .03), lean=16, curl=-14, hips=(-4, -12), chest=(5, 22), head=(-10, -8, 0), foot_r=F(.07, -.04, .22, -50), foot_l=F(-.20, .035, .11, -70), hand_r=(.075, -.060, -.125), hand_l=(-.100, .090, .075), elbows=.6, grip_l=1, grip_r=.5, roll_l=0, roll_r=30),
    # standing: weight on one leg, hips one way and shoulders the other. One arm just hangs, the other hand is by his belt
    "rest": dict(hip=(-.004, -.026, -.004), lean=-3, curl=-7, hips=(-8, -14), chest=(6, 10), head=(-2, 12, -4), foot_r=F(-.02, -.034, .06, 0), foot_l=F(.075, .052, .06, 0), hand_r=(-.004, -.030, -.172), hand_l=(.030, .052, -.152), elbows=.45, grip_r=.31, grip_l=.28, roll_l=66, roll_r=62),
    # Umbra owns the place he stands in: both hands behind his back, and all the time in the world
    "loom": dict(hang=0, hip=(-.004, .020, -.004), lean=-4, curl=-8, hips=(6, 9), chest=(-4, -9), head=(8, -8, 2), foot_l=F(-.02, .036, .06, 0), foot_r=F(.055, -.062, .06, 0), hand_r=(-.072, .046, -.132), hand_l=(-.066, -.030, -.138), elbows=1, grip_l=.9, grip_r=.5, roll_l=-70, roll_r=-70),
    "crouch": dict(hang=0, hip=(-.03, 0, -.17), lean=26, curl=12, hips=(-3, 6), chest=(4, 14), head=(-24, -4, 0), foot_r=F(.10, -.070, .06, 0), foot_l=F(-.12, .065, .08, -28), hand_r=(.090, -.062, -.115), hand_l=(-.085, .060, -.115), elbows=.6, grip_l=.9, grip_r=.5, roll_l=30, roll_r=40),
    # on a wall, like somebody who climbs: long arm, high knee
    "cling": dict(hip=(-.02, 0, .0), lean=2, curl=2, hips=(4, -4), chest=(-6, -8), head=(-16, 10, 0), foot_r=F(.13, -.08, .26, -58), foot_l=F(.09, .05, .04, -66), hand_l=(.115, .025, .130), hand_r=(.135, -.055, -.010), elbows=.5, grip_l=.55, grip_r=.55, roll_l=0, roll_r=0),
    "fly": dict(hip=(0, 0, .04), lean=76, curl=-14, hips=(0, 0), chest=(0, 14), head=(-52, -6, 0), foot_r=F(-.52, -.025, .50, -80), foot_l=F(-.42, .035, .36, -74), hand_r=(.205, .02, .045), hand_l=(-.165, .030, -.045), elbows=.3, grip_l=.9, grip_r=1, roll_l=10, roll_r=10),
    "glide": dict(hip=(0, 0, .04), lean=60, curl=-12, hips=(0, 4), chest=(0, 0), head=(-46, 0, 0), foot_r=F(-.45, -.025, .33, -70), foot_l=F(-.39, .035, .42, -64), hand_r=(-.065, -.155, .010), hand_l=(-.055, .160, .025), elbows=.3, grip_l=.25, grip_r=.25, roll_l=0, roll_r=0),
    # coming down on what he carries: upright, one leg behind the other, palms a little open
    "float": dict(hip=(0, 0, .04), lean=-3, curl=-9, hips=(-4, 6), chest=(3, 2), head=(8, -4, 2), foot_r=F(.03, -.022, .02, -66), foot_l=F(-.08, .020, .11, -70), hand_r=(.030, -.060, -.155), hand_l=(-.010, .080, -.145), elbows=.45, grip_l=.3, grip_r=.24, roll_l=80, roll_r=95),
    # it goes out of him: chest up, palms up, one hand higher than the other. Not a scarecrow: the arms are low and give way at the elbow
    "open": dict(hip=(-.004, -.016, -.002), lean=-8, curl=-15, hips=(-6, 6), chest=(4, -4), head=(-26, 6, 3), foot_r=F(-.02, -.034, .06, 0), foot_l=F(.055, .046, .06, 0), hand_r=(.050, -.120, -.095), hand_l=(.035, .135, -.045), elbows=.35, grip_l=.2, grip_r=.2, roll_l=125, roll_r=125),
    # the cleansing: all of it held between two hands, and then let out of them
    "gather": dict(hip=(0, -.012, -.012), lean=2, curl=14, hips=(-5, -8), chest=(3, 6), head=(26, 4, 0), foot_r=F(-.03, -.045, .06, 0), foot_l=F(.065, .055, .06, 0), hand_r=(.105, .045, -.085), hand_l=(.115, -.035, -.055), elbows=.75, grip_l=.45, grip_r=.45, roll_l=0, roll_r=130),
    "give": dict(hip=(.012, -.018, 0), lean=-7, curl=-16, hips=(-7, 10), chest=(8, -14), head=(-28, -8, 0), foot_r=F(.045, -.040, .06, 0), foot_l=F(-.075, .040, .08, -24), hand_l=(-.045, .060, -.150), hand_r=(.085, -.025, .152), elbows=.35, grip_l=.4, grip_r=.12, roll_l=50, roll_r=60),
}
P.update({
    # the surge: everything drawn in tight, then flung open, then held. Each outline is the opposite of the one before it
    "coil": dict(hip=(-.035, 0, -.115), lean=30, curl=36, hips=(-2, -8), chest=(2, 10), head=(20, 0, 0), foot_r=F(-.08, -.09, .06, 0), foot_l=F(.10, .085, .06, 0), hand_r=(.105, .070, -.035), hand_l=(.120, -.055, -.080), elbows=.7, **FIST),
    "surge": dict(hip=(-.02, 0, -.075), lean=8, curl=-10, hips=(-4, -14), chest=(4, 16), head=(-20, 4, 0), foot_r=F(-.10, -.115, .06, 0), foot_l=F(.09, .105, .06, 0), hand_r=(.020, -.090, -.140), hand_l=(.085, .070, -.085), elbows=.9, shoulder_l=(-4, 8), shoulder_r=(-8, 6), roll_l=10, roll_r=10, **FIST),
})
P.update({
    # Umbra comes. Nothing falls: upright, chin down, looking at him all the way
    "descend": dict(hip=(0, 0, .04), lean=-5, curl=-10, hips=(-3, 8), chest=(3, -10), head=(16, 4, 0), foot_r=F(.02, -.022, .02, -64), foot_l=F(-.06, .024, .09, -70), hand_r=(-.030, -.060, -.158), hand_l=(-.060, .070, -.145), elbows=.5, grip_l=.3, grip_r=.3, roll_l=80, roll_r=80),
    # an open hand held out, and then closed and drawn in. The other arm does nothing at all
    "claim": dict(hip=(.008, .020, -.006), lean=0, curl=-7, hips=(6, 12), chest=(-4, 16), head=(10, -10, 2), foot_l=F(-.03, .040, .06, 0), foot_r=F(.075, -.056, .06, 0), hand_r=(.165, -.040, -.005), hand_l=(-.020, .036, -.168), elbows=.4, grip_r=.12, grip_l=.5, roll_r=120, roll_l=60),
    "seize": dict(hip=(-.006, .022, -.008), lean=-6, curl=-12, hips=(6, 6), chest=(-4, -8), head=(4, 0, 3), foot_l=F(-.03, .040, .06, 0), foot_r=F(.075, -.056, .06, 0), hand_r=(.105, -.015, -.040), hand_l=(-.045, .060, -.150), elbows=.45, grip_r=1, grip_l=1, roll_r=110, roll_l=50),
    # his leap ends in a stamp: all of his weight on one bent leg, arms thrown back by it. On his feet, never on a hand
    "stamp": dict(hip=(.03, 0, -.135), lean=24, curl=14, hips=(-4, -10), chest=(6, 18), head=(-18, -4, 0), foot_r=F(.17, -.060, .06, 0), foot_l=F(-.20, .070, .09, -36), hand_r=(-.105, -.090, -.080), hand_l=(-.075, .115, .020), elbows=.6, roll_l=10, roll_r=10, **FIST),
    # on one knee, a forearm lying on the other
    "vow": dict(hang=0, hip=(-.03, 0, -.235), lean=10, curl=14, hips=(0, 4), chest=(0, 10), head=(28, 0, 0), foot_l=F(.15, .060, .06, 0), foot_r=F(-.27, -.05, .07, -62), hand_l=(.160, .010, -.105), hand_r=(.012, -.034, -.225), elbows=.4, knees=.6, knee_r=-.5, grip_l=.5, grip_r=.8, roll_l=20, roll_r=50),
    # the flip, and not a frog: knees to the chest, arms round the shins, one a little lower
    "air": dict(hip=(0, 0, .05), lean=34, curl=48, hips=(0, 6), chest=(0, -6), head=(26, 0, 0), foot_r=F(.02, -.035, .37, -40), foot_l=F(-.03, .035, .33, -46), hand_r=(.100, .000, -.125), hand_l=(.088, .000, -.135), elbows=.8, knees=.3, grip_l=.6, grip_r=.6, roll_l=30, roll_r=30),
    # riding a cable: low, side on, one arm out before him and one trailing high
    "grind": dict(hip=(-.02, 0, -.12), lean=12, curl=10, hips=(0, -34), chest=(3, -44), head=(-6, 34, 0), foot_r=F(-.13, -.02, .06, 0), foot_l=F(.13, .02, .06, 0), hand_l=(.120, .060, -.055), hand_r=(-.125, -.060, .035), elbows=.5, grip_l=.3, grip_r=.45, roll_l=10, roll_r=0),
    # drawing it out of a wall: one hand on it, the whole body leaning away from what comes
    "drain": dict(hip=(-.045, 0, -.045), lean=6, curl=-10, hips=(-6, 12), chest=(4, 30), head=(6, -26, 0), foot_r=F(.085, -.050, .06, 0), foot_l=F(-.135, .060, .06, 0), hand_r=(.160, .010, .045), hand_l=(-.070, .060, -.135), elbows=.35, grip_l=1, grip_r=.12, roll_l=30, roll_r=10),
    # spent: it hangs him from the shoulders, and one arm holds the other
    "slump": dict(hip=(-.012, -.018, -.028), lean=8, curl=26, hips=(-7, -6), chest=(-4, 6), head=(34, 8, 5), foot_r=F(-.03, -.040, .06, 0), foot_l=F(.050, .055, .06, 0), hand_r=(.030, -.012, -.170), hand_l=(.085, -.050, -.100), elbows=.4, grip_l=.55, grip_r=.3, roll_l=30, roll_r=55),
})
P["ascend"] = dict(hip=(0, 0, .04), lean=-4, curl=-15, hips=(-3, -6), chest=(3, 10), head=(4, -4, 0), foot_r=F(.03, -.020, .03, -66), foot_l=F(-.06, .022, .11, -72), hand_r=(-.028, -.052, -.162), hand_l=(-.046, .050, -.160), elbows=.4, roll_l=40, roll_r=40, **FIST)   # he stands on nothing. Chest out, fists low
GONE = ("land", "touch", "run", "jump", "slide")                                                  # not wanted here, so not carried in hero.js
FLUNG = {**P["surge"], "hip": (-.02, 0, -.040), "lean": -10, "curl": -20, "chest": (3, 14), "head": (-30, 0, 4), "hand_r": (-.050, -.165, -.050), "hand_l": (-.015, .170, -.020), "elbows": .8}

# ---- STRIKES. Each is a wind-up, the hit, and the way through it: the first two are 2 frames apart, because a blow is quick and only its ends are seen.
# The line of a blow runs from the back foot through the hips and the chest to the fist: hips and chest turn into it, and the other hand comes back to guard. Contact is the pose at STRIKE_AT.
STRIKE_AT = 3
LEGS = dict(foot_r=F(-.26, -.030, .13, -70), foot_l=F(.08, .045, .20, -40))      # back leg long, front knee up
STRIKES = {
    # right, straight, the golden fist
    "cross": (dict(hip=(0, 0, .03), lean=8, curl=4, hips=(-4, -22), chest=(-6, -46), head=(-8, 24, 0), hand_r=(-.045, -.070, -.020), hand_l=(.120, .010, -.010), elbows=.6, foot_r=F(-.14, -.035, .16, -62), foot_l=F(.10, .045, .22, -36)),
              dict(hip=(.02, 0, .03), lean=26, curl=-6, hips=(4, 24), chest=(6, 48), head=(-22, -30, 0), hand_r=(.174, .012, .012), hand_l=(-.020, .050, -.070), elbows=.5, shoulder_r=(14, 4), **LEGS),
              dict(hip=(.03, 0, .02), lean=34, curl=4, hips=(6, 32), chest=(8, 64), head=(-26, -40, 0), hand_r=(.140, .085, -.050), hand_l=(-.060, .070, -.060), elbows=.6, shoulder_r=(16, 0), foot_r=F(-.30, -.030, .16, -72), foot_l=F(.03, .045, .17, -50))),
    # left, round the side: the elbow is level with the fist and the whole trunk turns
    "hook": (dict(hip=(0, 0, .03), lean=10, curl=6, hips=(4, 24), chest=(6, 44), head=(-8, -26, 0), hand_l=(-.020, .115, -.030), hand_r=(.085, .020, -.010), elbows=1, foot_l=F(-.12, .040, .15, -60), foot_r=F(.09, -.045, .22, -36)),
             dict(hip=(.01, 0, .02), lean=18, curl=2, hips=(-6, -26), chest=(-8, -40), head=(-14, 26, 0), hand_l=(.130, -.030, .010), hand_r=(.020, -.040, -.060), elbows=1, shoulder_l=(16, 6), foot_l=F(-.24, .035, .12, -70), foot_r=F(.05, -.045, .16, -46)),
             dict(hip=(.01, 0, .02), lean=22, curl=6, hips=(-8, -40), chest=(-10, -70), head=(-14, 44, 0), hand_l=(.050, -.120, -.010), hand_r=(-.040, -.080, -.070), elbows=1, shoulder_l=(16, 4), foot_l=F(-.26, .020, .16, -72), foot_r=F(.02, -.045, .13, -52))),
    # a kick from the air: both knees in, then one leg out like a spear and the trunk lying back behind it
    "kick": (dict(hip=(0, 0, .05), lean=4, curl=18, hips=(0, 14), chest=(0, 26), head=(6, -14, 0), hand_r=(-.050, -.080, -.090), hand_l=(.090, .010, -.040), elbows=.6, foot_r=F(.12, -.030, .42, -4), foot_l=F(-.03, .040, .30, -46)),
             dict(hip=(.05, 0, .05), lean=-46, curl=20, hips=(0, 40), chest=(-4, 26), head=(34, -26, 0), hand_r=(-.050, -.090, -.110), hand_l=(.080, .080, -.060), elbows=.5, foot_r=F(.40, -.005, .56, 30), foot_l=F(.02, .045, .36, -56)),
             dict(hip=(.05, 0, .04), lean=-28, curl=10, hips=(0, 52), chest=(-4, 34), head=(28, -30, 0), hand_r=(-.070, -.115, -.090), hand_l=(.040, .110, -.080), elbows=.6, foot_r=F(.38, .050, .42, 14), foot_l=F(-.03, .045, .30, -60))),
    # from below: folded over the fist, then all of him one long line under it
    "upper": (dict(hip=(0, 0, -.02), lean=26, curl=26, hips=(-6, -20), chest=(-14, -34), head=(-18, 20, 0), hand_r=(-.010, -.055, -.130), hand_l=(.100, .010, .000), elbows=.5, foot_r=F(.02, -.050, .16, -40), foot_l=F(-.04, .050, .14, -46)),
              dict(hip=(.02, 0, .05), lean=-4, curl=-14, hips=(8, 16), chest=(16, 34), head=(-24, -16, 0), hand_r=(.075, .020, .155), hand_l=(-.020, .055, -.095), elbows=.4, shoulder_r=(6, 18), foot_r=F(-.14, -.025, .00, -76), foot_l=F(.07, .040, .20, -44)),
              dict(hip=(.02, 0, .06), lean=-12, curl=-24, hips=(8, 24), chest=(16, 50), head=(-32, -24, 0), hand_r=(.010, .045, .168), hand_l=(-.060, .075, -.115), elbows=.4, shoulder_r=(4, 20), foot_r=F(-.18, -.020, .03, -78), foot_l=F(.02, .040, .15, -56))),
    # from above, and at the end of a fight: both fists over his head, and down
    "hammer": (dict(hip=(0, 0, .05), lean=-14, curl=-28, hips=(0, -4), chest=(0, 6), head=(-6, 0, 0), hand_r=(-.030, .030, .168), hand_l=(-.030, -.022, .170), elbows=1, foot_r=F(-.16, -.040, .16, -66), foot_l=F(-.22, .040, .24, -70)),
               dict(hip=(.02, 0, .04), lean=40, curl=30, hips=(0, 4), chest=(0, -4), head=(-20, 0, 0), hand_r=(.150, .045, -.060), hand_l=(.150, -.035, -.050), elbows=.5, foot_r=F(.02, -.050, .19, -50), foot_l=F(-.12, .050, .24, -62)),
               dict(hip=(.02, 0, .02), lean=52, curl=42, hips=(0, 6), chest=(0, -6), head=(-14, 0, 0), hand_r=(.075, .045, -.150), hand_l=(.075, -.030, -.146), elbows=.5, foot_r=F(.00, -.050, .16, -50), foot_l=F(-.16, .050, .22, -66))),
}
# what a blow does: the middle goes back first, and arms, legs and head are left behind it, like a bracket. Then he is thrown open
HIT = (dict(hip=(-.05, 0, .02), lean=20, curl=44, hips=(-6, -10), chest=(8, -22), head=(-4, 14, 8), hand_r=(.130, -.040, -.060), hand_l=(.115, .060, -.030), elbows=.6, foot_r=F(.12, -.040, .12, -10), foot_l=F(.05, .055, .10, -20), grip_l=.15, grip_r=.15, roll_l=0, roll_r=0),
       dict(hip=(-.02, 0, .03), lean=-22, curl=-10, hips=(8, 10), chest=(-10, 22), head=(-20, -14, -8), hand_r=(.060, -.120, .020), hand_l=(-.020, .130, -.050), elbows=.6, foot_r=F(.16, -.045, .15, -20), foot_l=F(-.02, .060, .06, -50), grip_l=.2, grip_r=.2, roll_l=0, roll_r=0))
for n_, w_ in STRIKES.items():
    P[n_] = w_[1]
P["hit"] = HIT[1]
AIR = ("ascend", "leap", "drift", "drop", "fall", "fly", "glide", "float")               # these never hold still


def keys(name):
    k = P[name]
    if name in STRIKES:                                                 # wound up at 0, on it at 3, held for 2, through it at 10, and the fists back before him at 18
        a, b, c = ({**FIST, "roll_l": 0, "roll_r": 0, **x} for x in STRIKES[name])
        return {0: a, STRIKE_AT: b, STRIKE_AT + 2: {**b, "lean": b["lean"] + 2}, 10: c, 20: {**c, "lean": c["lean"] * .5, "curl": 0, "hand_r": (.040, -.050, -.110), "hand_l": (.080, .040, -.080)}}, 20
    if name == "hit":
        return {0: HIT[0], 3: HIT[0], 9: HIT[1], 20: {**HIT[1], "lean": -10, "curl": 8, "head": (6, -6, 0)}}, 20
    if name == "coil":                                                  # he goes on sinking into it: a hold that is alive
        return {0: k, 24: {**k, "hip": (-.045, 0, -.135), "curl": 40}, 48: {**k, "hip": (-.045, 0, -.135), "curl": 40}}, 48
    if name == "surge":                                                 # flung open, then planted, and shaking with it
        t = {**k, "hip": (-.02, 0, -.079), "chest": (4, 14), "hand_r": (.004, -.112, -.128), "hand_l": (.079, .092, -.053)}
        return {0: FLUNG, 5: FLUNG, 12: k, **{f: (t if i % 2 == 0 else k) for i, f in enumerate(range(15, 72, 3))}, 72: k}, 72
    if name in ("rest", "loom"):                                        # breathing
        return {0: k, 30: {**k, "curl": k["curl"] - 3, "shoulder_l": (0, 3), "shoulder_r": (0, 3), "head": (k["head"][0] + 2, *k["head"][1:])}, 72: k}, 72
    if name not in AIR:
        return {0: k, 24: {**k, "curl": k.get("curl", 0) + 2}, 48: k}, 48
    move = lambda v, *d: tuple(a + b for a, b in zip(v, d))  # noqa: E731
    return {0: k, 12: {**k, "curl": k["curl"] + 3, "hand_r": move(k["hand_r"], .008, -.004, .016), "hand_l": move(k["hand_l"], -.006, .004, -.012), "foot_l": move(k["foot_l"], -.01, 0, .020, -4), "foot_r": move(k["foot_r"], .006, 0, -.014, 3)}, 24: k}, 24
