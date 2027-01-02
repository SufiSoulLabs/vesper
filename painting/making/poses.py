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
    "leap": dict(hip=(0, 0, .04), lean=10, curl=-20, hips=(-6, -20), chest=(6, 30), head=(-26, -8, 0), foot_r=F(.13, -.045, .33, -40), foot_l=F(-.26, .035, .00, -80), hand_r=(-.115, -.095, -.090), hand_l=(.075, .030, .172), elbows=.3, grip_l=.35, grip_r=1, roll_l=20, roll_r=40),
    # at the top, and coming down slowly: one leg long, one folded behind it, the arms finding their balance low
    "drift": dict(hip=(0, 0, .03), lean=26, curl=4, hips=(-4, 14), chest=(6, -22), head=(-30, 10, 0), foot_r=F(-.13, -.085, .24, -58), foot_l=F(.10, .085, .27, -40), hand_r=(.070, -.150, -.035), hand_l=(-.070, .155, .085), elbows=.45, knees=.35, grip_l=.25, grip_r=.25, roll_l=20, roll_r=20),
    # fast: head first, arms swept back
    "fall": dict(hip=(0, 0, .03), lean=38, curl=-10, hips=(0, 5), chest=(0, 8), head=(-34, 0, 0), foot_r=F(-.18, -.03, .10, -60), foot_l=F(-.27, .035, .23, -68), hand_r=(-.130, -.085, -.060), hand_l=(-.105, .110, -.050), elbows=.25, grip_l=1, grip_r=1, roll_l=20, roll_r=20),
    # coming down for it: chest open, one knee up, one arm high behind him and one low before him
    "drop": dict(hip=(0, 0, .03), lean=16, curl=-14, hips=(-4, -12), chest=(5, 22), head=(-10, -8, 0), foot_r=F(.07, -.04, .22, -50), foot_l=F(-.20, .035, .11, -70), hand_r=(.075, -.060, -.125), hand_l=(-.100, .090, .075), elbows=.6, grip_l=1, grip_r=.5, roll_l=0, roll_r=30),
    # standing: weight on one leg, hips one way and shoulders the other. One arm just hangs, the other hand is by his belt
    "rest": dict(hip=(-.004, -.026, -.004), lean=-3, curl=-7, hips=(-8, -14), chest=(6, 10), head=(-2, 12, -4), foot_r=F(-.02, -.034, .06, 0), foot_l=F(.075, .052, .06, 0), hand_r=(-.004, -.030, -.172), hand_l=(.030, .052, -.152), elbows=.45, grip_r=.31, grip_l=.28, roll_l=66, roll_r=62),
    # Umbra owns the place he stands in: both hands behind his back, and all the time in the world
    "loom": dict(hang=0, hip=(-.004, .020, -.004), lean=-4, curl=-8, hips=(6, 9), chest=(-4, -9), head=(8, -8, 2), foot_l=F(-.02, .036, .06, 0), foot_r=F(.055, -.062, .06, 0), hand_r=(-.072, .046, -.132), hand_l=(-.066, -.030, -.138), elbows=1, grip_l=.9, grip_r=.5, roll_l=-70, roll_r=-70),
    "crouch": dict(hang=0, hip=(-.02, 0, -.185), lean=32, curl=12, hips=(-3, 6), chest=(4, 14), head=(-24, -4, 0), foot_r=F(.10, -.070, .06, 0), foot_l=F(-.12, .065, .08, -28), hand_r=(.095, -.075, -.095), hand_l=(-.120, .085, -.070), elbows=0.35, grip_l=1, grip_r=1, roll_l=10, roll_r=10),
    # on a wall, like somebody who climbs: long arm, high knee
    "cling": dict(hip=(-.045, 0, -.01), lean=8, curl=10, hips=(4, 14), chest=(-6, 24), head=(-12, -52, 0), foot_r=F(.115, -.120, .16, 62), foot_l=F(.135, .115, .31, 66), hand_l=(.125, .055, .115), hand_r=(-.080, -.120, -.075), elbows=.5, knees=.7, grip_l=.15, grip_r=.8, roll_l=0, roll_r=20),
    "fly": dict(hip=(0, 0, .04), lean=76, curl=-14, hips=(0, 0), chest=(0, 14), head=(-52, -6, 0), foot_r=F(-.52, -.025, .50, -80), foot_l=F(-.42, .035, .36, -74), hand_r=(.205, .02, .045), hand_l=(-.165, .030, -.045), elbows=.3, grip_l=.9, grip_r=1, roll_l=10, roll_r=10),
    "glide": dict(hip=(0, 0, .04), lean=60, curl=-12, hips=(0, 4), chest=(0, 0), head=(-46, 0, 0), foot_r=F(-.45, -.025, .33, -70), foot_l=F(-.39, .035, .42, -64), hand_r=(-.065, -.155, .010), hand_l=(-.055, .160, .025), elbows=.3, grip_l=.25, grip_r=.25, roll_l=0, roll_r=0),
    # coming down on what he carries: upright, one leg behind the other, palms a little open
    "float": dict(hip=(0, 0, .04), lean=-10, curl=-20, hips=(-6, 10), chest=(6, -8), head=(-12, -6, 4), foot_r=F(.09, -.020, .20, -62), foot_l=F(-.07, .022, .01, -78), hand_r=(.060, -.125, -.075), hand_l=(-.020, .135, -.085), elbows=.35, grip_l=.2, grip_r=.16, roll_l=95, roll_r=105),
    # it goes out of him: chest up, palms up, one hand higher than the other. Not a scarecrow: the arms are low and give way at the elbow
    "open": dict(hip=(-.004, -.016, -.002), lean=-8, curl=-15, hips=(-6, 6), chest=(4, -4), head=(-26, 6, 3), foot_r=F(-.05, -.022, .02, -72), foot_l=F(.015, .026, .17, -60), hand_r=(.050, -.120, -.095), hand_l=(.035, .135, -.045), elbows=.35, grip_l=.2, grip_r=.2, roll_l=125, roll_r=125),
    # at rest in the air, when it is all over. He hangs from his chest, not from his feet: one leg long, the other knee a little up. The legs of somebody standing look nailed to a floor that is not there
    "hover": dict(hip=(0, 0, .04), lean=2, curl=-14, hips=(-5, -10), chest=(5, 14), head=(4, 8, 0), foot_r=F(-.06, -.022, .02, -74), foot_l=F(.030, .028, .19, -58), hand_r=(-.030, -.085, -.140), hand_l=(.020, .090, -.135), elbows=.55, grip_l=.5, grip_r=.6, roll_l=55, roll_r=55),
    # the cleansing: all of it held between two hands, and then let out of them
    "gather": dict(hip=(0, -.012, -.012), lean=2, curl=14, hips=(-5, -8), chest=(3, 6), head=(26, 4, 0), foot_r=F(-.03, -.045, .06, 0), foot_l=F(.065, .055, .06, 0), hand_r=(.105, .045, -.085), hand_l=(.115, -.035, -.055), elbows=.75, grip_l=.45, grip_r=.45, roll_l=0, roll_r=130),
    "give": dict(hip=(.012, -.018, 0), lean=-7, curl=-16, hips=(-7, 10), chest=(8, -14), head=(-28, -8, 0), foot_r=F(.045, -.040, .06, 0), foot_l=F(-.075, .040, .08, -24), hand_l=(-.045, .060, -.150), hand_r=(.085, -.025, .152), elbows=.35, grip_l=.4, grip_r=.12, roll_l=50, roll_r=60),
}
P.update({
    # he closes round it, it takes him, he fights it. Each outline is the opposite of the one before it. "surge" is the power that is his: only where he wins the cape
    "coil": dict(hip=(-.035, 0, -.115), lean=30, curl=36, hips=(-2, -8), chest=(2, 10), head=(20, 0, 0), foot_r=F(-.08, -.09, .06, 0), foot_l=F(.10, .085, .06, 0), hand_r=(.105, .070, -.035), hand_l=(.120, -.055, -.080), elbows=.7, **FIST),
    "surge": dict(hip=(-.02, 0, -.075), lean=8, curl=-10, hips=(-4, -14), chest=(4, 16), head=(-20, 4, 0), foot_r=F(-.10, -.115, .06, 0), foot_l=F(.09, .105, .06, 0), hand_r=(.020, -.090, -.140), hand_l=(.085, .070, -.085), elbows=.9, shoulder_l=(-4, 8), shoulder_r=(-8, 6), roll_l=10, roll_r=10, **FIST),
    # strung up by the wrists, from outside: one arm high, one wide, the chest pulled open, the feet hanging. Nothing he does himself
    "taken": dict(hip=(.020, 0, .02), lean=-6, curl=-30, hips=(-3, -8), chest=(8, 8), head=(20, 8, 8), foot_r=F(-.02, -.022, .03, -66), foot_l=F(-.10, .024, .10, -74), hand_r=(-.045, -.158, .010), hand_l=(-.020, .105, .128), elbows=.5, shoulder_l=(-10, 4), shoulder_r=(-4, 4), grip_l=.55, grip_r=.7, roll_l=20, roll_r=20),
    # back on his own feet, hauling it in: one fist at his chest, the other arm still dragged out behind him. Never his hands on his head: that is a headache, not a fight
    "torn": dict(hip=(.030, 0, -.110), lean=30, curl=4, hips=(0, -16), chest=(4, 34), head=(-12, -16, 0), foot_r=F(-.17, -.100, .08, -28), foot_l=F(.125, .100, .06, 0), hand_r=(.112, .055, -.035), hand_l=(-.085, .138, .045), elbows=.8, shoulder_l=(-6, -6), shoulder_r=(-2, 4), roll_l=10, roll_r=0, **FIST),
})
P.update({
    # Umbra comes. Nothing falls: upright, chin down, looking at him all the way
    "descend": dict(hip=(0, 0, .04), lean=-5, curl=-10, hips=(-3, 8), chest=(3, -10), head=(16, 4, 0), foot_r=F(.02, -.022, .02, -64), foot_l=F(-.06, .024, .09, -70), hand_r=(-.030, -.060, -.158), hand_l=(-.060, .070, -.145), elbows=.5, grip_l=.3, grip_r=.3, roll_l=80, roll_r=80),
    # an open hand held out, and then closed and drawn in. The other arm does nothing at all
    "claim": dict(hip=(.008, .020, -.006), lean=0, curl=-7, hips=(6, 12), chest=(-4, 16), head=(10, -10, 2), foot_l=F(-.03, .040, .06, 0), foot_r=F(.075, -.056, .06, 0), hand_r=(.165, -.040, -.005), hand_l=(-.020, .036, -.168), elbows=.4, grip_r=.12, grip_l=.5, roll_r=120, roll_l=60),
    "seize": dict(hip=(-.006, .022, -.008), lean=-6, curl=-12, hips=(6, 6), chest=(-4, -8), head=(4, 0, 3), foot_l=F(-.03, .040, .06, 0), foot_r=F(.075, -.056, .06, 0), hand_r=(.105, -.015, -.040), hand_l=(-.045, .060, -.150), elbows=.45, grip_r=1, grip_l=1, roll_r=110, roll_l=50),
    # his leap ends in a stamp: all of his weight on one bent leg, arms thrown back by it. On his feet, never on a hand
    "stamp": dict(hip=(.03, 0, -.170), lean=34, curl=14, hips=(-4, -10), chest=(6, 18), head=(-18, -4, 0), foot_r=F(.17, -.060, .06, 0), foot_l=F(-.20, .070, .09, -36), hand_r=(.090, -.070, -.128), hand_l=(-.125, .105, .050), elbows=0.3, roll_l=10, roll_r=10, **FIST),
    # on one knee, a forearm lying on the other
    "vow": dict(hang=0, hip=(-.03, 0, -.235), lean=10, curl=14, hips=(0, 4), chest=(0, 10), head=(28, 0, 0), foot_l=F(.15, .060, .06, 0), foot_r=F(-.27, -.05, .07, -62), hand_l=(.160, .010, -.105), hand_r=(.012, -.034, -.225), elbows=.4, knees=.6, knee_r=-.5, grip_l=.5, grip_r=.8, roll_l=20, roll_r=50),
    # the flip, and not a frog: knees to the chest, arms round the shins, one a little lower
    "air": dict(hip=(0, 0, .05), lean=34, curl=48, hips=(0, 6), chest=(0, -6), head=(26, 0, 0), foot_r=F(.02, -.035, .37, -40), foot_l=F(-.03, .035, .33, -46), hand_r=(.085, -.050, -.135), hand_l=(.078, .050, -.142), elbows=1, knees=.45, grip_l=.85, grip_r=.85, roll_l=30, roll_r=30),
    # riding a cable: low, side on, one arm out before him and one trailing high
    "grind": dict(hip=(-.02, 0, -.12), lean=12, curl=10, hips=(0, -34), chest=(3, -44), head=(-6, 34, 0), foot_r=F(-.13, -.02, .06, 0), foot_l=F(.13, .02, .06, 0), hand_l=(.120, .060, -.055), hand_r=(-.140, -.070, -.060), elbows=.5, grip_l=.3, grip_r=.9, roll_l=10, roll_r=0),
    # drawing it out of a wall: one hand on it, the whole body leaning away from what comes
    "drain": dict(hip=(-.045, 0, -.045), lean=6, curl=-10, hips=(-6, 12), chest=(4, 30), head=(6, -26, 0), foot_r=F(.085, -.050, .06, 0), foot_l=F(-.135, .060, .06, 0), hand_r=(.160, .010, .045), hand_l=(-.070, .060, -.135), elbows=.35, grip_l=1, grip_r=.12, roll_l=30, roll_r=10),
    # spent: it hangs him from the shoulders, and one arm holds the other
    "slump": dict(hip=(-.012, -.018, -.028), lean=8, curl=26, hips=(-7, -6), chest=(-4, 6), head=(34, 8, 5), foot_r=F(-.07, -.024, .03, -74), foot_l=F(-.01, .028, .11, -66), hand_r=(.030, -.012, -.170), hand_l=(.085, -.050, -.100), elbows=.4, grip_l=.55, grip_r=.3, roll_l=30, roll_r=55),
})
# it is over, and he stands there: feet wide, chest open, fists low and away from him, looking up over his shoulder at what he has just won back
P["won"] = dict(hip=(-.008, -.010, -.022), lean=-5, curl=-14, hips=(-3, -16), chest=(4, 22), head=(-10, -26, 0), foot_r=F(-.075, -.110, .06, 0), foot_l=F(.080, .100, .06, 0), hand_r=(-.030, -.085, -.145), hand_l=(.020, .092, -.140), elbows=.8, shoulder_l=(-3, 6), shoulder_r=(-5, 6), roll_l=25, roll_r=25, **FIST)
# ALONE. He lit the lamps of this city, and his hands still know it. Shown only when nothing is asked of him.
P.update({
    # a light in his golden hand, and he looks at it
    "lamp": dict(hip=(-.004, -.014, -.004), lean=1, curl=2, hips=(-6, -10), chest=(4, 4), head=(24, 20, -4), foot_r=F(-.03, -.040, .06, 0), foot_l=F(.070, .055, .06, 0), hand_l=(.108, -.040, -.062), hand_r=(-.010, -.030, -.170), elbows=.35, grip_l=.22, grip_r=.5, palm_l=(-.25, 0, 1), aim_l=(.75, -.62, .10), fold_l=(-.1, 0, .05, .10, .16)),
    # the same light, and the other hand keeps the wind off it
    "shield": dict(hip=(-.010, 0, -.012), lean=5, curl=12, hips=(-3, -6), chest=(2, 2), head=(26, 4, 2), foot_r=F(-.045, -.045, .06, 0), foot_l=F(.060, .055, .06, 0), hand_l=(.108, -.052, -.072), hand_r=(.120, .052, -.038), elbows=.45, grip_l=.24, grip_r=.24, palm_l=(-.2, 0, 1), aim_l=(.60, -.80, .05), palm_r=(-.45, .85, -.15), aim_r=(.45, .35, .82), fold_l=(-.1, 0, .05, .1, .15), fold_r=(0, 0, .04, .08, .12)),
    # his other hand goes along the gold in his arm, where he was mended
    "seam": dict(hip=(-.006, .012, -.006), lean=0, curl=6, hips=(5, 8), chest=(-3, -6), head=(24, 24, 3), foot_l=F(-.03, .042, .06, 0), foot_r=F(.070, -.058, .06, 0), hand_l=(.112, -.026, -.086), hand_r=(.120, .070, -.082), elbows=.56, grip_l=.45, grip_r=.2, palm_l=(-.8, -.2, .5), aim_l=(.7, -.7, 0), palm_r=(-.3, .2, -1), aim_r=(.45, .9, .05), fold_r=(0, 0, .03, .08, .14)),
})
# THE DASH, three ways. In the air: arms in and spinning like a drill, then thrown open, which is also what stops a body that spins. From the ground: as low as a long step goes. At somebody: the fist is already back
P["lance"] = dict(hip=(0, 0, .04), lean=78, curl=-6, hips=(0, 0), chest=(0, 0), head=(-40, 0, 0), foot_r=F(-.54, -.020, .40, -84), foot_l=F(-.52, .024, .42, -84), hand_r=(.072, .070, -.030), hand_l=(.082, -.066, -.052), elbows=.7, roll_l=20, roll_r=20, **FIST)
P["blade"] = dict(hang=0, hip=(.030, 0, -.170), lean=50, curl=10, hips=(0, 10), chest=(0, 12), head=(-42, -8, 0), foot_r=F(-.36, -.055, .11, -52), foot_l=F(.200, .060, .06, 0), hand_r=(-.170, -.105, .030), hand_l=(-.150, .130, .060), elbows=.3, roll_l=0, roll_r=0, **FIST)
P["charge"] = dict(hip=(0, 0, .02), lean=34, curl=4, hips=(0, -22), chest=(0, -40), head=(-26, 34, 0), foot_r=F(-.36, -.045, .24, -70), foot_l=F(.06, .055, .25, -48), hand_r=(-.105, -.075, -.010), hand_l=(.175, .030, .000), elbows=.7, roll_l=0, roll_r=0, grip_l=.55, grip_r=1)
P["ascend"] = dict(hip=(0, 0, .04), lean=-7, curl=-20, hips=(-6, -14), chest=(7, 20), head=(6, -10, 0), foot_r=F(.10, -.024, .21, -64), foot_l=F(-.06, .022, .01, -78), hand_r=(-.050, -.095, -.135), hand_l=(-.030, .100, -.130), elbows=.7, shoulder_l=(-4, 6), shoulder_r=(-4, 6), roll_l=20, roll_r=20, **FIST)   # he stands on nothing: one knee up, chest out, fists low and away from him
GONE = ("land", "touch", "run", "jump", "slide")                                                  # not wanted here, so not carried in hero.js
FLUNG = {**P["surge"], "hip": (-.02, 0, -.040), "lean": -10, "curl": -20, "chest": (3, 14), "head": (-30, 0, 4), "hand_r": (-.050, -.165, -.050), "hand_l": (-.015, .170, -.020), "elbows": .8}

# ---- STRIKES. Each is a wind-up, the hit, and the way through it: the first two are 2 frames apart, because a blow is quick and only its ends are seen.
# The line of a blow runs from the back foot through the hips and the chest to the fist: hips and chest turn into it, and the other hand comes back to guard. Contact is the pose at STRIKE_AT.
# All but the hammer are real people: athletes recorded at Carnegie Mellon, cut by library/motion/recordings.py. rise: how much of their jump is kept, because in the game he is already in the air.
RECORDED = {n: dict(grip=1, rise=.4) for n in ("cross", "hook", "upper", "kick", "heel", "scythe")}
RECORDED["cross"].update(lean=24, legs=("kick", 0, 1, 1))              # fists come from boxers, who stand. Their legs come from a jump, and the whole of him is tipped into it
RECORDED["hook"].update(lean=16, legs=("kick", 0, 1, 0))
RECORDED["heel"].update(arms=22)                                          # he is broader than the one who was recorded: elbows a little out, or they go through him
RECORDED["upper"].update(lean=-10, legs=("kick", 1, 0, 0))
RECORDED["round"] = dict(grip=1, rise=.3, legs=("kick", 0, 1, 0), which="L", arms=8)
RECORDED["side"] = dict(grip=1, rise=.3, legs=("kick", 0, 1, 0), which="L")
RECORDED["block"] = dict(grip=1, rise=.3, lean=8, arms=14, legs=("kick", 0, 1, 0))      # he turns the blow away, and what follows is his
RECORDED["guard"] = dict(grip=1, rise=1, stand=1, bend=20, apart=6)                         # how he stands when somebody may come for him
RECORDED["getup"] = dict(grip=.6, rise=1)
# the same blows with his feet on the floor, for a fight where both of them stand: name + "G", the move it comes from
RECORDED["crossG"] = dict(of="straight", grip=1, rise=1, stand=1, bend=6, apart=3, lean=8, arms=-20)       # a man who stands deep, one foot well behind him
RECORDED["bodyG"] = dict(of="body", grip=1, rise=1, stand=1, apart=3, lean=6, arms=-20)
RECORDED["sweepG"] = dict(of="sweep", grip=1, rise=1, stand=1)
RECORDED["whirl"] = dict(grip=1, rise=.3)
RECORDED["felled"] = dict(grip=.3, rise=1)
RECORDED["hookG"] = dict(of="hook", grip=1, rise=1, stand=1, bend=14, apart=5, lean=5)
RECORDED["upperG"] = dict(of="upper", grip=1, rise=1, stand=1, bend=10, apart=5)
RECORDED["roundG"] = dict(of="round", grip=1, rise=1, stand=1, arms=8)
RECORDED["sideG"] = dict(of="side", grip=1, rise=1, stand=1)
RECORDED["bootG"] = dict(of="boot", grip=1, rise=1, stand=1)                                 # these four: one trained fighter, Ohio State
RECORDED["axeG"] = dict(of="axe", grip=1, rise=1, stand=1)
RECORDED["backG"] = dict(of="spun", grip=1, rise=1, stand=1)
RECORDED["wheelG"] = dict(of="wheel", grip=.6, rise=1, stand=1)
for n_ in ("arc", "low", "high", "crescent"):
    RECORDED[n_ + "G"] = dict(of=n_, grip=1, rise=1, stand=1)
RECORDED["lashG"] = dict(of="lash", grip=1, rise=1, stand=1, bend=8, apart=6)
RECORDED["riseG"] = dict(of="rise", grip=1, rise=1, stand=1, bend=6, apart=6)
RECORDED["duckG"] = dict(of="duck", grip=1, rise=1, stand=1, bend=10, apart=7)            # the other answer to a blow: it goes over him
RECORDED["blockG"] = dict(of="block", grip=1, rise=1, stand=1, bend=12, apart=5, arms=14)
for n_, w_ in dict(knee={}, elbow=dict(bend=8, apart=6), crash=dict(lean=5), spear={}, gate={}, swirl={}, rib={}, left=dict(bend=10, apart=7, lean=6), swat=dict(bend=6, apart=5, lean=4), dig=dict(bend=12, apart=7, lean=5), flick=dict(bend=8, apart=7), chin=dict(bend=10, apart=6)).items():
    RECORDED[n_ + "G"] = dict(of=n_, grip=1, rise=1, stand=1, **w_)
# and in the air: the legs of the fists come from a jump
RECORDED["knee"] = dict(grip=1, rise=.3, lean=6, legs=("kick", 0, 1, 0), which="L")
for n_ in ("spear", "gate", "swirl"):
    RECORDED[n_] = dict(grip=1, rise=.3, legs=("kick", 0, 1, n_ == "swirl"), which="R" if n_ == "swirl" else "L")
for n_, l_ in dict(elbow=(0, 1, 1), crash=(0, 1, 1), left=(0, 1, 0), swat=(0, 1, 1)).items():
    RECORDED[n_] = dict(grip=1, rise=.3, lean=14, legs=("kick", *l_))
RECORDED["swing"] = dict(grip=1, rise=1, stand=1, bend=6, apart=9)                          # two real people: one has the other by the wrist and swings him round
RECORDED["swung"] = dict(grip=.4, rise=1)
# over things and through the air. The game carries him, so nothing here rises. A hand that meets an edge is open
for n_, g_ in dict(kong=.12, over=.12, hand=.12, legs=.12, front=.7, turn=.6, back=.6, moon=.6, wing=.6, off=.55, dash=.12, cart=.12, **{"pass": .12}, bound=.7, boundR=.7, tuck=.7, tuckR=.7, reach=.7).items():
    RECORDED[n_] = dict(grip=g_, rise=0)
RECORDED["pole"] = RECORDED["poleR"] = dict(grip=.95, rise=0)            # a fist round the post. The game no longer plays these two: leave them out the next time he is packed
RECORDED["stand"] = dict(grip=.06, rise=0)                                # the flat of his hand on the top of it
RECORDED["edge"] = dict(grip=.5, rise=0)
RECORDED["dive"] = dict(grip=.2, rise=1, sink=1)
for n_ in ("skid", "skidR"):
    RECORDED[n_] = dict(grip=.35, rise=1, stand=1, apart=3)
RECORDED["reel"] = dict(grip=.8, rise=1, stand=1, apart=4)
RECORDED["spill"] = dict(grip=.15, rise=1)
RECORDED["burst"] = dict(grip=.8, rise=1, stand=1, apart=3)
STRIKE_AT = 3
STRIKES = {
    # from above, and at the end of a fight: both fists over his head, and down
    "hammer": (dict(hip=(0, 0, .05), lean=-14, curl=-28, hips=(0, -4), chest=(0, 6), head=(-6, 0, 0), hand_r=(-.030, .030, .168), hand_l=(-.030, -.022, .170), elbows=1, foot_r=F(-.16, -.040, .16, -66), foot_l=F(-.22, .040, .24, -70)),
               dict(hip=(.02, 0, .04), lean=40, curl=30, hips=(0, 4), chest=(0, -4), head=(-20, 0, 0), hand_r=(.150, .045, -.060), hand_l=(.150, -.035, -.050), elbows=.5, foot_r=F(.02, -.050, .19, -50), foot_l=F(-.12, .050, .24, -62)),
               dict(hip=(.02, 0, .02), lean=52, curl=42, hips=(0, 6), chest=(0, -6), head=(-14, 0, 0), hand_r=(.075, .045, -.150), hand_l=(.075, -.030, -.146), elbows=.5, foot_r=F(.00, -.050, .16, -50), foot_l=F(-.16, .050, .22, -66))),
}
# The end of a takedown: the other one lies on his back, and he drops into it with his whole weight, one knee down, the fist going through the floor. On both his feet and never on his hand
STRIKES["pound"] = (
    dict(hip=(-.02, 0, .03), lean=-10, curl=-22, hips=(-4, -20), chest=(4, -34), head=(14, 24, 0), hand_r=(-.090, -.060, .130), hand_l=(.130, .040, -.030), elbows=.6, foot_r=F(-.13, -.075, .10, -40), foot_l=F(.13, .070, .16, -10)),
    dict(hip=(.03, 0, -.205), lean=44, curl=10, hips=(0, 14), chest=(-4, 30), head=(-20, -20, 0), hand_r=(.085, .020, -.150), hand_l=(-.110, .120, -.010), elbows=.4, knees=.3, foot_r=F(-.20, -.080, .08, -46), foot_l=F(.19, .095, .06, 0)),
    dict(hip=(.03, 0, -.212), lean=46, curl=12, hips=(0, 14), chest=(-4, 34), head=(-24, -22, 0), hand_r=(.080, .025, -.155), hand_l=(-.120, .125, .000), elbows=.4, knees=.3, foot_r=F(-.20, -.080, .08, -46), foot_l=F(.19, .095, .06, 0)))
# what a blow does: the middle goes back first, and arms, legs and head are left behind it, like a bracket. Then he is thrown open
HIT = (dict(hip=(-.05, 0, .02), lean=20, curl=44, hips=(-6, -10), chest=(8, -22), head=(-4, 14, 8), hand_r=(.130, -.040, -.060), hand_l=(.115, .060, -.030), elbows=.6, foot_r=F(.12, -.040, .12, -10), foot_l=F(.05, .055, .10, -20), grip_l=.15, grip_r=.15, roll_l=0, roll_r=0),
       dict(hip=(-.02, 0, .03), lean=-22, curl=-10, hips=(8, 10), chest=(-10, 22), head=(-20, -14, -8), hand_r=(.060, -.120, .020), hand_l=(-.020, .130, -.050), elbows=.6, foot_r=F(.16, -.045, .15, -20), foot_l=F(-.02, .060, .06, -50), grip_l=.2, grip_r=.2, roll_l=0, roll_r=0))
# The one who is hit tells you what hit him. A straight fist or a foot folds him (HIT). From the side, his head goes first and drags the shoulders round after it. From below, he is stretched off his feet
WHIP = (dict(hip=(-.01, .02, .01), lean=6, curl=4, hips=(6, -30), chest=(-16, -64), head=(-6, -58, -22), hand_r=(-.060, -.120, -.060), hand_l=(.110, .030, -.050), elbows=.6, foot_r=F(-.10, -.050, .08, -30), foot_l=F(.09, .060, .09, -10), grip_l=.3, grip_r=.2, roll_l=0, roll_r=0),
        dict(hip=(-.02, .03, .01), lean=22, curl=18, hips=(8, -44), chest=(-12, -86), head=(12, -40, -26), hand_r=(-.110, -.090, -.030), hand_l=(.070, -.020, -.130), elbows=.6, foot_r=F(-.15, -.040, .10, -40), foot_l=F(.10, .050, .12, -20), grip_l=.4, grip_r=.3, roll_l=0, roll_r=0))
LIFTED = (dict(hip=(-.01, 0, .06), lean=-10, curl=-26, hips=(4, 8), chest=(-6, -14), head=(-46, 8, 6), hand_r=(.010, -.110, -.125), hand_l=(.030, .095, -.135), elbows=.4, foot_r=F(-.03, -.035, .04, -72), foot_l=F(-.10, .040, .08, -70), grip_l=.2, grip_r=.2, roll_l=30, roll_r=30),
          dict(hip=(-.03, 0, .06), lean=-30, curl=-22, hips=(6, 12), chest=(-8, -18), head=(-40, 10, 8), hand_r=(.060, -.120, .040), hand_l=(.040, .130, .010), elbows=.4, foot_r=F(.12, -.040, .14, -40), foot_l=F(.02, .050, .06, -62), grip_l=.2, grip_r=.2, roll_l=0, roll_r=0))
# His back meets a wall: everything goes flat against it, the head last. Then his knees go, and he slides down it until he sits
SLAM = (dict(hip=(-.030, 0, -.030), lean=-4, curl=-14, hips=(0, 4), chest=(-6, 6), head=(-34, 10, 6), hand_r=(-.045, -.190, .010), hand_l=(-.045, .185, -.055), elbows=.3, foot_r=F(.10, -.075, .07, -20), foot_l=F(.03, .080, .06, -8), grip_l=.1, grip_r=.1, roll_l=0, roll_r=0),
        dict(hip=(-.020, 0, -.070), lean=8, curl=22, hips=(0, -4), chest=(4, -10), head=(30, -12, -8), hand_r=(-.030, -.120, -.120), hand_l=(-.020, .125, -.130), elbows=.4, foot_r=F(.13, -.075, .06, 0), foot_l=F(.08, .085, .06, 0), grip_l=.2, grip_r=.2, roll_l=0, roll_r=0))
SLID = (dict(hip=(-.030, 0, -.090), lean=0, curl=30, hips=(0, 6), chest=(-4, 14), head=(-20, 20, 8), hand_r=(.050, -.120, -.070), hand_l=(.040, .130, -.080), elbows=.4, foot_r=F(.16, -.070, .06, 0), foot_l=F(.11, .080, .06, 0), grip_l=.2, grip_r=.2, roll_l=0, roll_r=0),
        dict(hip=(-.030, 0, -.405), lean=-6, curl=26, hips=(0, 4), chest=(0, 8), head=(38, 16, 8), hand_r=(.030, -.120, -.150), hand_l=(.040, .125, -.145), elbows=.4, foot_r=F(.40, -.090, .06, 0), foot_l=F(.27, .100, .06, 0), grip_l=.3, grip_r=.3, roll_l=0, roll_r=0))
# The same on the ground. Those above hang in the air, toes down, and somebody standing looked like a dancer in them. Here his feet stay where they are, his knees give, and one foot steps back to catch him
FIRM = dict(elbows=.6, grip_l=.3, grip_r=.3, roll_l=0, roll_r=0)
HIT_G = (dict(FIRM, hip=(-.035, 0, -.035), lean=4, curl=30, hips=(-4, -8), chest=(6, -20), head=(18, 10, 4), hand_r=(.120, -.050, -.070), hand_l=(.110, .060, -.050), foot_r=F(.07, -.078, .06, 0), foot_l=F(-.07, .080, .06, -6)),
         dict(FIRM, hip=(-.055, 0, -.030), lean=-16, curl=-12, hips=(6, 8), chest=(-8, 20), head=(-14, -10, -6), hand_r=(.040, -.140, -.010), hand_l=(-.030, .140, -.060), foot_r=F(.05, -.080, .06, 0), foot_l=F(-.20, .085, .08, -22)))
GUT_G = (dict(FIRM, hip=(-.075, 0, -.050), lean=40, curl=44, hips=(0, -6), chest=(4, -10), head=(-6, 8, 4), hand_r=(.105, -.030, -.100), hand_l=(.100, .040, -.090), foot_r=F(.06, -.080, .06, 0), foot_l=F(-.08, .085, .07, -10)),
         dict(FIRM, hip=(-.070, 0, -.080), lean=34, curl=40, hips=(0, -4), chest=(4, -8), head=(16, 8, 4), hand_r=(.060, .035, -.130), hand_l=(.060, -.010, -.135), foot_r=F(.04, -.082, .06, 0), foot_l=F(-.19, .085, .08, -20)))
WHIP_G = (dict(FIRM, hip=(-.010, .015, -.030), lean=4, curl=4, hips=(4, -22), chest=(-10, -52), head=(-6, -56, -20), hand_r=(-.050, -.115, -.070), hand_l=(.110, .030, -.060), foot_r=F(.05, -.080, .06, 0), foot_l=F(-.05, .080, .06, 0)),
          dict(FIRM, hip=(-.020, -.015, -.065), lean=22, curl=20, hips=(6, -34), chest=(-8, -72), head=(14, -38, -22), hand_r=(-.095, -.100, -.050), hand_l=(.075, -.010, -.130), foot_r=F(-.10, -.105, .06, 0), foot_l=F(.02, .070, .07, -16)))
LIFT_G = (dict(FIRM, hip=(-.010, 0, .020), lean=-12, curl=-24, hips=(4, 6), chest=(-6, -12), head=(-46, 8, 6), hand_r=(.010, -.115, -.120), hand_l=(.030, .100, -.130), foot_r=F(.03, -.074, .095, -36), foot_l=F(-.06, .076, .100, -40)),
          dict(FIRM, hip=(-.060, 0, -.035), lean=-24, curl=-14, hips=(4, 8), chest=(-6, -14), head=(-30, 10, 6), hand_r=(.060, -.130, .010), hand_l=(.030, .140, -.010), foot_r=F(.04, -.080, .06, 0), foot_l=F(-.22, .085, .09, -26)))


def mirrored(k):                                                        # a blow from the other side
    o = {n.replace("_r", "_#").replace("_l", "_r").replace("_#", "_l"): v for n, v in k.items()}
    for n in ("hand_r", "hand_l", "foot_r", "foot_l", "hip", "palm_r", "palm_l", "aim_r", "aim_l"):
        if n in o: o[n] = (o[n][0], -o[n][1], *o[n][2:])
    o["hips"], o["chest"], o["head"] = (o["hips"][0], -o["hips"][1]), (o["chest"][0], -o["chest"][1]), (o["head"][0], -o["head"][1], -o["head"][2])
    return o


P["rest"].update(hand_r=(.030, -.088, -.146), elbows=.7, grip_r=.16, palm_r=(.1, .2, -1), aim_r=(.62, -.62, -.30), fold_r=(-.1, -.05, .02, .06, .12), head=(10, -26, -8), lean=0, curl=-2, hand_l=(-.030, .034, -.160))   # the owner's choice of three, by their shadows: the golden hand open and low, as if it feels the wind
P["rest"].pop("roll_r", None)
for n_ in ("lamp", "shield", "seam"):                                 # written for the other hand: the golden arm is his right one
    P[n_] = mirrored(P[n_])
SHIELD = P.pop("shield")                                                 # a moment inside "lamp", not a move of its own
TAKEN = {"hitG": HIT_G, "gutG": GUT_G, "whipG": WHIP_G, "whopG": tuple(mirrored(k) for k in WHIP_G), "liftG": LIFT_G, "hit": HIT, "whip": WHIP, "lifted": LIFTED, "slam": SLAM, "slid": SLID}
for n_, w_ in STRIKES.items():
    P[n_] = w_[1]
for n_, w_ in TAKEN.items():
    P[n_] = w_[1]
AIR = ("open", "hover", "ascend", "leap", "drift", "drop", "fall", "fly", "glide", "float")               # these never hold still


def carried(n, k):
    """How he carries himself, in every pose: hips level and under him, feet as wide as his shoulders, back straight, hands half closed.
    The poses came from fashion figures (hip out, feet on one line, arched back, pointed toes, soft fingers), and he read as feminine."""
    up, k = n in AIR or n == "slump", dict(k)
    wide, toe = (.052, -48) if up else (.022, -90) if n == "taken" else (.078, -90)   # hanging, his legs fall together
    if n in ("open", "hover", "slump"): wide, toe = .030, -66                    # seen from close by and from below
    k["hip"] = (k["hip"][0], k["hip"][1] * .3, k["hip"][2])
    k["hips"], k["chest"] = (k["hips"][0] * .25, k["hips"][1] * .7), (k["chest"][0] * .3, k["chest"][1] * .8)
    k["head"] = (*k["head"][:2], k["head"][2] * .3)
    if k["curl"] < 0: k["curl"] *= .45
    for f, o in (("foot_r", -1), ("foot_l", 1)):
        x, y, z, turn = k[f]
        k[f] = (x, o * max(abs(y), wide), z, max(turn, toe) if up else turn)
    for h in ("grip_l", "grip_r"):
        if h in k and n not in OPEN: k[h] = max(k[h], .55)
    return k


APART = {"walk": 5, "jog": 3.5, "sprint": 2.5}                         # recorded walks fall on one line, like a catwalk
OPEN = ("rest", "open", "give", "claim", "drain", "glide", "gather", "lamp", "shield", "seam")           # here an open hand is the meaning
for n_ in set(P) - set(STRIKES) - set(TAKEN) - {"grind", "vow", "cling"}:
    P[n_] = carried(n_, P[n_])


def keys(name):
    k = P[name]
    if name in STRIKES:                                                 # wound up at 0, on it at 3, held for 2, through it at 10, and the fists back before him at 18
        a, b, c = ({**FIST, "roll_l": 0, "roll_r": 0, **x} for x in STRIKES[name])
        return {0: a, STRIKE_AT: b, STRIKE_AT + 2: {**b, "lean": b["lean"] + 2}, 10: c, 20: {**c, "lean": c["lean"] * .5, "curl": 0, "hand_r": (.040, -.050, -.110), "hand_l": (.080, .040, -.080)}}, 20
    if name in TAKEN:
        a, b = TAKEN[name]
        if name == "slid":                                              # held up for a moment, then all the way down, and the head falls last
            return {0: a, 4: a, 9: {**a, "hip": (-.030, 0, -.20), "foot_r": F(.24, -.075, .06, 0), "foot_l": F(.17, .085, .06, 0)}, 15: {**b, "head": (-6, 18, 4)}, 21: b, 30: b}, 30
        if name.endswith("G"):                                          # he stays bent and finds his feet, he does not straighten up at once
            return {0: a, 3: a, 10: b, 24: {**b, "lean": b["lean"] * .7, "curl": b["curl"] * .7, "head": (b["head"][0] * .5, b["head"][1] * .4, 0)}}, 24
        return {0: a, 3: a, 9: b, 20: {**b, "lean": b["lean"] * .5, "curl": 8, "head": (6, b["head"][1] * .4, 0)}}, 20
    if name == "coil":                                                  # he goes on sinking into it: a hold that is alive
        return {0: k, 24: {**k, "hip": (-.045, 0, -.135), "curl": 40}, 48: {**k, "hip": (-.045, 0, -.135), "curl": 40}}, 48
    if name == "surge":                                                 # flung open, then planted, and shaking with it
        t = {**k, "hip": (-.02, 0, -.079), "chest": (4, 14), "hand_r": (.004, -.112, -.128), "hand_l": (.079, .092, -.053)}
        return {0: FLUNG, 5: FLUNG, 12: k, **{f: (t if i % 2 == 0 else k) for i, f in enumerate(range(15, 72, 3))}, 72: k}, 72
    if name == "taken":                                                 # jerked up by it, then hanging, and pulled at: never at rest
        a = {**k, "lean": 6, "curl": 8, "head": (6, 0, 0)}; p = {**k, "curl": -44, "chest": (10, 14), "head": (-40, -8, -6)}; s = {**k, "chest": (4, -2), "head": (24, -10, -10), "hand_r": (-.040, -.150, .045)}
        return {0: a, 5: p, 13: k, 21: s, 26: p, 34: k, 42: s, 48: k}, 48
    if name == "torn":                                                  # his feet find the ground, it drags him back once, and then he goes through it
        b = {**k, "hip": (.005, 0, -.070), "lean": 14, "chest": (4, 0), "head": (24, 4, 0), "hand_r": (-.080, -.135, .040)}; e = {**k, "hip": (.020, 0, -.165), "lean": 36, "curl": 20, "chest": (2, 0), "head": (-26, 0, 0), "hand_r": (.120, .075, -.030), "hand_l": (.128, -.070, -.055)}
        return {0: b, 7: k, 11: {**k, "chest": (4, 24), "hand_r": (.095, .015, -.030)}, 18: e, 21: {**e, "hip": (.020, 0, -.172)}, 24: e, 27: {**e, "hip": (.020, 0, -.174)}, 30: e}, 30
    if name == "lance":                                                 # gathered, shut, and thrown open
        g = {**k, "lean": 52, "curl": 18, "hand_r": (.105, .062, -.040), "hand_l": (.112, -.060, -.062), "foot_r": F(-.12, -.050, .30, -60), "foot_l": F(-.22, .050, .26, -66), "head": (-20, 0, 0)}
        o = {**k, "lean": 26, "curl": -22, "hips": (0, -10), "chest": (0, 12), "head": (-24, 0, 0), "foot_r": F(-.34, -.070, .26, -74), "foot_l": F(.05, .075, .27, -54), "hand_r": (-.085, -.170, .040), "hand_l": (-.060, .175, .055), "elbows": .6}
        return {0: g, 2: k, 7: k, 10: o, 13: {**o, "lean": 22, "curl": -16}, 18: {**o, "lean": 16, "curl": -8, "hand_r": (-.040, -.150, -.040), "hand_l": (-.030, .155, -.030)}}, 18
    if name == "blade":
        return {0: {**k, "hip": (-.01, 0, -.190), "lean": 40, "curl": 20}, 2: k, 9: {**k, "hip": (.034, 0, -.176)}, 14: {**k, "hip": (.02, 0, -.06), "lean": 30, "foot_l": F(.05, .055, .10, -30), "hand_r": (.040, -.085, -.080)}}, 14
    if name in ("lamp", "seam"):                                        # alone: out of the way he stands, and back into it, so nobody sees where it begins
        r = P["rest"]; low = {**k, "hand_r": (.080, -.030, -.128), "head": (12, -8, 2), "lean": 0, "curl": 0}
        if name == "lamp":                                              # a fist comes up, opens, and there it is. Then the wind, and the other hand. Then it goes back in
            shut = {**k, "grip_r": .95, "fold_r": (0,) * 5}; near = {**k, "head": (27, -17, 3), "curl": 5}
            return {0: r, 13: {**low, "grip_r": .95, "fold_r": (0,) * 5}, 26: shut, 32: {**shut, "head": (22, -18, 4)}, 42: k, 66: near, 92: k, 106: SHIELD, 130: {**SHIELD, "curl": 14, "head": (29, -4, -2)}, 158: SHIELD,
                    176: {**k, "head": (20, -14, 3)}, 188: {**shut, "head": (22, -16, 3)}, 200: {**shut, "hand_r": (.088, .020, -.100), "head": (16, -10, 2)}, 222: r}, 222
        up = {**k, "hand_l": (.060, -.062, -.052), "aim_l": (.10, -.98, .20), "palm_l": (.1, -.35, -1), "head": (18, -28, -3)}   # from the inside of his elbow down to the wrist
        return {0: r, 16: low, 30: up, 38: up, 74: k, 92: {**k, "grip_l": .45, "head": (27, -20, -3)}, 108: {**k, "grip_r": .95, "grip_l": .45, "head": (22, -16, -2)}, 134: r}, 134
    if name in ("rest", "loom", "won"):                                      # breathing
        return {0: k, 30: {**k, "curl": k["curl"] - 3, "shoulder_l": (0, 3), "shoulder_r": (0, 3), "head": (k["head"][0] + 2, *k["head"][1:])}, 72: k}, 72
    if name not in AIR:
        return {0: k, 24: {**k, "curl": k.get("curl", 0) + 2}, 48: k}, 48
    move = lambda v, *d: tuple(a + b for a, b in zip(v, d))  # noqa: E731
    return {0: k, 12: {**k, "curl": k["curl"] + 3, "hand_r": move(k["hand_r"], .008, -.004, .016), "hand_l": move(k["hand_l"], -.006, .004, -.012), "foot_l": move(k["foot_l"], -.01, 0, .020, -4), "foot_r": move(k["foot_r"], .006, 0, -.014, 3)}, 24: k}, 24
