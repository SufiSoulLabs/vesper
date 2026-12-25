"""Vesper's own poses for the painting: they replace the ones in hero/export3d.py (POSES_FILE points here).
x forward, y to his left, z up. Hands are measured from the shoulder, feet from the ground under him.
Rules: one long line through the body, no two limbs doing the same, chest open, chin level. Never flat on the ground, never a frog in the air."""
F = lambda x, y, z, r=0: (x, y, z, r)  # noqa: E731
P = {
    # up: one knee, one arm, the rest of him a long line behind
    "leap": dict(hip=(0, 0, .03), lean=2, curl=-14, hips=(-4, -12), chest=(3, 20), head=(-16, -6, 0), foot_r=F(.12, -.05, .29, -40), foot_l=F(-.17, .04, .03, -70), hand_r=(-.10, -.08, -.10), hand_l=(.07, .05, .155), elbows=.4),
    # at the top, and coming down slowly
    "drift": dict(hip=(0, 0, .03), lean=8, curl=-5, hips=(0, -6), chest=(0, 10), head=(-6, -4, 0), foot_r=F(.09, -.05, .19, -36), foot_l=F(-.17, .05, .08, -62), hand_r=(-.050, -.135, -.065), hand_l=(.070, .115, -.035), elbows=.5),
    # fast: head first, arms swept back
    "fall": dict(hip=(0, 0, .03), lean=34, curl=-8, hips=(0, 4), chest=(0, 6), head=(-30, 0, 0), foot_r=F(-.16, -.05, .10, -58), foot_l=F(-.26, .05, .24, -66), hand_r=(-.125, -.095, -.010), hand_l=(-.115, .110, .015), elbows=.3),
    # coming down for it: chest open, one knee up, arms wide and uneven
    "drop": dict(hip=(0, 0, .03), lean=18, curl=-14, hips=(0, -10), chest=(0, 18), head=(-10, -8, 0), foot_r=F(.05, -.05, .20, -52), foot_l=F(-.20, .045, .13, -70), hand_r=(.03, -.135, .06), hand_l=(-.13, .08, .06), elbows=.7),
    # standing: weight on one leg, hips one way and shoulders the other
    "rest": dict(hip=(0, -.020, -.008), lean=-3, curl=-6, hips=(-6, -14), chest=(5, 10), head=(-4, 12, -3), foot_r=F(-.02, -.040, .06, 0), foot_l=F(.08, .080, .06, 0), hand_r=(-.025, -.055, -.160), hand_l=(.035, .060, -.150), elbows=.55),
    # Umbra owns the place he stands in
    "loom": dict(hip=(0, .016, -.012), lean=-4, curl=-7, hips=(5, 10), chest=(-4, -12), head=(6, -8, 2), foot_l=F(-.04, .070, .06, 0), foot_r=F(.09, -.090, .06, 0), hand_r=(.02, -.085, -.140), hand_l=(-.03, .075, -.150), elbows=.75),
    "crouch": dict(hip=(-.03, 0, -.17), lean=22, curl=10, hips=(0, 4), chest=(0, 8), head=(-18, 0, 0), foot_r=F(.09, -.08, .06, 0), foot_l=F(-.12, .08, .08, -26), hand_r=(.040, -.085, -.130), hand_l=(-.090, .090, -.090), elbows=.55),
    # on a wall, like somebody who climbs: long arm, high knee
    "cling": dict(hip=(-.02, 0, .0), lean=2, curl=2, hips=(0, -4), chest=(0, -8), head=(-16, 10, 0), foot_r=F(.13, -.09, .27, -58), foot_l=F(.09, .06, .05, -66), hand_l=(.120, .035, .125), hand_r=(.135, -.075, -.010), elbows=.6),
    "fly": dict(hip=(0, 0, .04), lean=76, curl=-14, hips=(0, 0), chest=(0, 14), head=(-52, -6, 0), foot_r=F(-.52, -.03, .50, -80), foot_l=F(-.40, .045, .38, -74), hand_r=(.205, .03, .045), hand_l=(-.165, .040, -.035), elbows=.4),
    "glide": dict(hip=(0, 0, .04), lean=60, curl=-10, hips=(0, 0), chest=(0, 0), head=(-44, 0, 0), foot_r=F(-.44, -.035, .33, -68), foot_l=F(-.40, .045, .41, -62), hand_r=(-.055, -.165, .035), hand_l=(-.055, .165, .035), elbows=.35),
    # coming down on what he carries: upright, palms open
    "float": dict(hip=(0, 0, .04), lean=-3, curl=-7, hips=(0, 5), chest=(0, 4), head=(8, 0, 0), foot_r=F(.04, -.040, .04, -58), foot_l=F(-.07, .045, .13, -64), hand_r=(.045, -.095, -.130), hand_l=(.030, .105, -.125), elbows=.45),
    "open": dict(hip=(0, 0, .0), lean=-7, curl=-12, hips=(0, 4), chest=(0, 0), head=(-24, 0, 0), foot_r=F(.05, -.060, .06, 0), foot_l=F(-.06, .060, .06, 0), hand_r=(.025, -.155, .040), hand_l=(.025, .155, .040), elbows=.5),
    # the cleansing: all of it held between two hands, and then let out of them
    "gather": dict(hip=(0, 0, -.012), lean=0, curl=12, hips=(-3, -8), chest=(2, 6), head=(24, 0, 0), foot_r=F(-.05, -.065, .06, 0), foot_l=F(.06, .07, .06, 0), hand_r=(.120, .040, -.070), hand_l=(.120, -.035, -.100), elbows=.55),
    "give": dict(hip=(.01, 0, 0), lean=-8, curl=-14, hips=(3, 10), chest=(-3, -12), head=(-26, -8, 0), foot_l=F(-.06, .05, .08, -22), foot_r=F(.07, -.06, .06, 0), hand_l=(-.05, .11, -.10), hand_r=(.10, -.035, .145), elbows=.5),
}
P.update({
    # the surge: everything drawn in tight, then flung open, then held. Each outline is the opposite of the one before it
    "coil": dict(hip=(-.035, 0, -.115), lean=30, curl=34, hips=(-2, -8), chest=(2, 10), head=(20, 0, 0), foot_r=F(-.08, -.13, .06, 0), foot_l=F(.10, .12, .06, 0), hand_r=(.120, .070, -.030), hand_l=(.135, -.060, -.075), elbows=.8),
    "surge": dict(hip=(-.02, 0, -.085), lean=8, curl=-8, hips=(-4, -14), chest=(4, 16), head=(-20, 4, 0), foot_r=F(-.10, -.15, .06, 0), foot_l=F(.09, .14, .06, 0), hand_r=(.010, -.105, -.135), hand_l=(.085, .085, -.060), elbows=1, shoulder_l=(-4, 10), shoulder_r=(-8, 8)),
})
P.update({
    # Umbra comes. Nothing falls: upright, chin down, looking at him all the way
    "descend": dict(hip=(0, 0, .04), lean=-5, curl=-9, hips=(0, 8), chest=(0, -10), head=(16, 4, 0), foot_r=F(.02, -.035, .02, -62), foot_l=F(-.05, .045, .10, -70), hand_r=(-.045, -.100, -.135), hand_l=(-.070, .085, -.140), elbows=.6),
    # an open hand held out, and then closed and drawn in. The other arm does nothing at all
    "claim": dict(hip=(.01, .014, -.014), lean=0, curl=-6, hips=(4, 12), chest=(-3, 16), head=(10, -10, 2), foot_l=F(-.07, .070, .06, 0), foot_r=F(.09, -.075, .06, 0), hand_r=(.175, -.050, .010), hand_l=(-.045, .070, -.150), elbows=.5),
    "seize": dict(hip=(-.01, .016, -.016), lean=-6, curl=-12, hips=(5, 6), chest=(-4, -10), head=(4, 0, 3), foot_l=F(-.07, .070, .06, 0), foot_r=F(.09, -.075, .06, 0), hand_r=(.120, -.020, -.055), hand_l=(-.075, .100, -.130), elbows=.6),
    # his leap ends in a stamp: all of his weight on one bent leg, arms thrown back by it. On his feet, never on a hand
    "stamp": dict(hip=(.03, 0, -.135), lean=20, curl=12, hips=(0, -10), chest=(4, 18), head=(-14, -4, 0), foot_r=F(.17, -.075, .06, 0), foot_l=F(-.20, .10, .09, -34), hand_r=(-.110, -.130, -.030), hand_l=(-.060, .150, .040), elbows=.8),
    # on one knee, a forearm lying on the other
    "vow": dict(hip=(-.03, 0, -.235), lean=10, curl=14, hips=(0, 4), chest=(0, 10), head=(28, 0, 0), foot_l=F(.15, .075, .06, 0), foot_r=F(-.27, -.06, .07, -62), hand_l=(.165, .020, -.105), hand_r=(.03, -.070, -.215), elbows=.5, knees=.6, knee_r=-.5),
})
P["ascend"] = dict(hip=(0, 0, .04), lean=-3, curl=-13, hips=(0, -6), chest=(0, 10), head=(4, -4, 0), foot_r=F(.05, -.030, .10, -58), foot_l=F(-.05, .040, .03, -72), hand_r=(-.010, -.115, -.140), hand_l=(-.045, .105, -.150), elbows=.8)   # he stands on nothing. Chest out, fists low
GONE = ("land", "touch")                                                  # not wanted here, so not carried in hero.js
FLUNG = {**P["surge"], "hip": (-.02, 0, -.040), "lean": -10, "curl": -20, "chest": (3, 14), "head": (-30, 0, 4), "hand_r": (-.050, -.165, -.050), "hand_l": (-.015, .170, -.020), "elbows": .8}
AIR = ("ascend", "leap", "drift", "drop", "fall", "fly", "glide", "float")               # these never hold still


def keys(name):
    k = P[name]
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
