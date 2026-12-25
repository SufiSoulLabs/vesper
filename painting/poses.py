"""Vesper's own poses for the painting: they replace the ones in hero/export3d.py (POSES_FILE points here).
x forward, y to his left, z up. Hands are measured from the shoulder, feet from the ground under him.
Rules: one long line through the body, no two limbs doing the same, chest open, chin level. Never flat on the ground, never a frog in the air."""
F = lambda x, y, z, r=0: (x, y, z, r)  # noqa: E731
P = {
    # up: one knee, one arm, the rest of him a long line behind
    "leap": dict(hip=(0, 0, .03), lean=6, curl=-9, hips=(0, -8), chest=(0, -16), head=(-14, 6, 0), foot_r=F(.11, -.05, .25, -28), foot_l=F(-.15, .04, .02, -64), hand_l=(.075, .035, .150), hand_r=(-.085, -.075, -.120), elbows=.35),
    # at the top, and coming down slowly
    "drift": dict(hip=(0, 0, .03), lean=8, curl=-5, hips=(0, -6), chest=(0, 10), head=(-6, -4, 0), foot_r=F(.09, -.05, .19, -36), foot_l=F(-.17, .05, .08, -62), hand_r=(-.050, -.135, -.065), hand_l=(.070, .115, -.035), elbows=.5),
    # fast: head first, arms swept back
    "fall": dict(hip=(0, 0, .03), lean=34, curl=-8, hips=(0, 4), chest=(0, 6), head=(-30, 0, 0), foot_r=F(-.16, -.05, .10, -58), foot_l=F(-.26, .05, .24, -66), hand_r=(-.125, -.095, -.010), hand_l=(-.115, .110, .015), elbows=.3),
    # one fist, one knee, eyes up
    "land": dict(hip=(-.05, 0, -.265), lean=34, curl=12, hips=(0, 6), chest=(0, 16), head=(-32, -8, 0), foot_l=F(.13, .10, .06, 0), foot_r=F(-.20, -.08, .08, -52), hand_r=(.050, -.020, -.200), hand_l=(-.130, .105, .010), elbows=.25),
    "crouch": dict(hip=(-.03, 0, -.17), lean=22, curl=10, hips=(0, 4), chest=(0, 8), head=(-18, 0, 0), foot_r=F(.09, -.08, .06, 0), foot_l=F(-.12, .08, .08, -26), hand_r=(.040, -.085, -.130), hand_l=(-.090, .090, -.090), elbows=.55),
    # on a wall, like somebody who climbs: long arm, high knee
    "cling": dict(hip=(-.02, 0, .0), lean=2, curl=2, hips=(0, -4), chest=(0, -8), head=(-16, 10, 0), foot_r=F(.13, -.09, .27, -58), foot_l=F(.09, .06, .05, -66), hand_l=(.120, .035, .125), hand_r=(.135, -.075, -.010), elbows=.6),
    "fly": dict(hip=(0, 0, .04), lean=74, curl=-8, hips=(0, 0), chest=(0, 6), head=(-54, 0, 0), foot_r=F(-.50, -.035, .52, -74), foot_l=F(-.42, .045, .42, -66), hand_r=(.200, .025, .035), hand_l=(-.165, .055, -.030), elbows=.2),
    "glide": dict(hip=(0, 0, .04), lean=60, curl=-10, hips=(0, 0), chest=(0, 0), head=(-44, 0, 0), foot_r=F(-.44, -.035, .33, -68), foot_l=F(-.40, .045, .41, -62), hand_r=(-.055, -.165, .035), hand_l=(-.055, .165, .035), elbows=.35),
    # coming down on what he carries: upright, palms open
    "float": dict(hip=(0, 0, .04), lean=-3, curl=-7, hips=(0, 5), chest=(0, 4), head=(8, 0, 0), foot_r=F(.04, -.040, .04, -58), foot_l=F(-.07, .045, .13, -64), hand_r=(.045, -.095, -.130), hand_l=(.030, .105, -.125), elbows=.45),
    "open": dict(hip=(0, 0, .0), lean=-7, curl=-12, hips=(0, 4), chest=(0, 0), head=(-24, 0, 0), foot_r=F(.05, -.060, .06, 0), foot_l=F(-.06, .060, .06, 0), hand_r=(.025, -.155, .040), hand_l=(.025, .155, .040), elbows=.5),
    # the cleansing: all of it held between two hands, and then let out of them
    "gather": dict(hip=(0, 0, -.01), lean=3, curl=8, hips=(0, 4), chest=(0, 0), head=(22, 0, 0), foot_r=F(.05, -.055, .06, 0), foot_l=F(-.06, .060, .06, 0), hand_r=(.120, .020, -.085), hand_l=(.120, -.020, -.075), elbows=.6),
    "give": dict(hip=(.01, 0, .0), lean=-5, curl=-10, hips=(0, 4), chest=(0, 0), head=(-22, 0, 0), foot_r=F(.06, -.055, .06, 0), foot_l=F(-.07, .060, .07, -14), hand_r=(.115, -.060, .095), hand_l=(.115, .065, .110), elbows=.45),
}
AIR = ("leap", "drift", "fall", "fly", "glide", "float")               # these never hold still


def keys(name):
    k = P[name]
    if name not in AIR:
        return {0: k, 24: {**k, "curl": k.get("curl", 0) + 2}, 48: k}, 48
    move = lambda v, *d: tuple(a + b for a, b in zip(v, d))  # noqa: E731
    return {0: k, 12: {**k, "curl": k["curl"] + 3, "hand_r": move(k["hand_r"], .008, -.004, .016), "hand_l": move(k["hand_l"], -.006, .004, -.012), "foot_l": move(k["foot_l"], -.01, 0, .020, -4), "foot_r": move(k["foot_r"], .006, 0, -.014, 3)}, 24: k}, 24
