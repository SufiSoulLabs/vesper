"""How Vesper stands, waits and fights. The channels (hip, lean, chest, foot_l ...) are explained in rig/charkit.py."""
WIND = {"ScA1": 38, "ScA2": 26, "ScA3": -14, "ScB1": 50, "ScB2": 14, "ScB3": 16}
CALM = {"ScA1": 4, "ScA2": 6, "ScA3": 4, "ScB1": 8, "ScB2": 2, "ScB3": 8}
FAST = {"ScA1": 66, "ScA2": 16, "ScA3": -18, "ScB1": 78, "ScB2": -14, "ScB3": 22}
POSES = {
    "stand": (dict(hip=(0, .010, -.004), hips=(3, -8), chest=(-2, 8), lean=-2, head=(3, 2, -3), foot_l=(.045, .098, .06, 0), foot_r=(-.025, -.090, .06, 0),
                   hand_l=(.010, .078, -.158), hand_r=(.055, -.092, -.128), elbows=.6), "idle", CALM),
    "blast": (dict(hip=(.020, 0, -.135), lean=12, curl=3, hips=(0, 24), chest=(0, 34), head=(-8, -22, 0), foot_r=(.235, -.050, .06, 0), foot_l=(-.235, .085, .080, -24),
                   hand_r=(.186, .010, .034), hand_l=(-.110, .070, -.080), elbows=.4), "angry", WIND),
    "land": (dict(hip=(-.060, 0, -.345), lean=54, curl=14, hips=(0, -6), chest=(0, -26), head=(-52, 12, 0), foot_r=(.175, -.120, .06, 0), foot_l=(-.300, .085, .100, -60),
                  hand_l=(.030, .020, -.185), hand_r=(-.140, -.060, .110), elbows=.5), "angry", {**FAST, "ScA1": 34, "ScB1": 48}),
    "leap": (dict(hip=(.02, 0, .140), lean=24, curl=2, hips=(0, -10), chest=(0, -30), head=(-20, 14, 0), foot_r=(.170, -.050, .400, 10), foot_l=(-.300, .050, .230, -62),
                  hand_r=(-.135, -.070, .095), hand_l=(.160, .030, .050), elbows=.5), "skeptical", FAST),
}
