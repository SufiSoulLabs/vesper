"""Is the new game ready to show? Every standard needs something to look at, not a promise.
  python3 .claude/skills/game-floor/scripts/ready.py GAME --new     writes GAME/ready.json, empty. Do this on the first day and fill it in as you go
  python3 .claude/skills/game-floor/scripts/ready.py GAME           says what is missing. Ends with: ready to show, or: not ready
Each line has "proof" (files, relative to GAME) and "worst" (the worst thing a stranger would say about it, in plain words: a line without a fault is a line nobody looked at).
It checks that the proof is there, that pictures are pictures, that trial.json says ok and was made with the game as it is now. It cannot see whether the picture is good: open every one before you write its line.
"ready to show" is not "good". Three things only a person can answer; they stay open until somebody has."""
import hashlib, json, os, sys

SHOW = {   # what: (kind of proof, how many at least, what it must show)
    "idea": ("words", 0, "one sentence: the verb and what it means. Could any other hero stand in it?"),
    "look": ("picture", 2, "two or three looks side by side from the first hour, and the one chosen"),
    "face": ("picture", 1, "the hero's face in plain light: library/parts/check/face.cjs"),
    "poses": ("picture", 1, "every pose on one sheet, from four angles"),
    "walking": ("picture", 1, "setting off, turning, stopping, on the real ground: a strip of stills, feet in view"),
    "deed": ("trial", 1, "what the hands do. Blind hands must fail: library/parts/trial.cjs"),
    "phone": ("picture", 2, "upright and sideways, from the trial"),
    "way": ("words", 0, "how a stranger finds the next thing without an arrow, and the number that says so"),
    "world": ("picture", 3, "three places from a real run: near, middle and far in each"),
    "grey": ("picture", 1, "the same without colour, small: scripts/value.py. Is the hero still found at once?"),
    "sound": ("words", 0, "a sound for every action, and music that repeats without a stumble: check/loop.py"),
    "speed": ("words", 0, "scripts/cost.cjs on the heaviest view: the number, and the machine"),
    "story": ("words", 0, "every line read in one go against the one sentence: what was cut?"),
    "new": ("words", 0, "what is in this game that was in none before it")}
PERSON = {"fun": "somebody who did not make it played it to the end. What did they say?", "ears": "somebody listened, on real speakers", "hand": "somebody played it on a real phone"}

def picture(f):
    b = open(f, "rb").read(16)
    return os.path.getsize(f) > 8000 and (b[:4] == b"\x89PNG" or b[:3] == b"\xff\xd8\xff" or b[8:12] == b"WEBP")

def trial(f, game):
    t = json.load(open(f))
    if not t.get("ok"): return "the trial says NOT OK: " + "; ".join(t.get("bad", []))[:300]
    here = {}
    for d, kids, names in os.walk(game):
        kids[:] = [k for k in kids if k not in ("node_modules", ".git")]
        for n in names:
            if n.endswith((".js", ".mjs", ".html", ".css")): here.setdefault(n, set()).add(hashlib.sha1(open(os.path.join(d, n), "rb").read()).hexdigest()[:12])
    same = [n for n in t.get("files", {}) if n in here]; old = [n for n in same if t["files"][n] not in here[n]]
    if not same: return "the trial was made with another game"
    return f"the game changed after the trial ({', '.join(old[:4])}): run it again" if old else None

def main(game, new):
    book = os.path.join(game, "ready.json")
    if new:
        if os.path.exists(book): sys.exit(f"{book} is there already")
        json.dump({k: {"must show": v[2], "proof": [], "worst": ""} for k, v in SHOW.items()} | {k: {"ask": v, "answer": ""} for k, v in PERSON.items()}, open(book, "w"), indent=1, ensure_ascii=False); print("wrote", book); return 0
    if not os.path.exists(book): print(f"not ready: no {book}. Begin with --new"); return 1
    said, bad, seen = json.load(open(book)), [], {}
    for k, (kind, least, what) in SHOW.items():
        e = said.get(k) or {}; proof = e.get("proof") or []; proof = [proof] if isinstance(proof, str) else proof; no = lambda why: bad.append(f"{k}: {why}")
        if len(str(e.get("worst", "")).split()) < 4: no("what is the worst thing about it? (a few words)")
        if kind == "words":
            if len(" ".join(map(str, proof)).split()) < 5: no(f"nothing said about: {what}")
            continue
        if len(proof) < least: no(f"{len(proof)} of {least} {'pictures' if kind == 'picture' else 'trial.json'}: {what}")
        for p in proof:
            f = os.path.join(game, p)
            if not os.path.isfile(f): no(f"{p} is not there"); continue
            if kind == "picture":
                if not picture(f): no(f"{p} is not a picture, or an empty one"); continue
                h = hashlib.sha1(open(f, "rb").read()).hexdigest()
                if h in seen: no(f"{p} is the same picture as in {seen[h]}")
                seen[h] = k
            elif why := trial(f, game): no(why)
    for b in bad: print("MISSING", b)
    for k, what in PERSON.items():
        a = str((said.get(k) or {}).get("answer", "")).strip(); print(f"{k}: {a}" if a else f"UNKNOWN {k}: {what}")
    print(f"not ready ({len(bad)})" if bad else "ready to show"); return 1 if bad else 0

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--new"]
    if len(a) != 1 or not os.path.isdir(a[0]): sys.exit(__doc__)
    sys.exit(main(a[0], "--new" in sys.argv))
