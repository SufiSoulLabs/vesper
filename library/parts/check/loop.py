"""Does the music repeat exactly where the tune does? python3 loop.py SECS FILE.mp3 ...   SECS is the secs given to sound.js. Needs ffmpeg and numpy.
It plays no sound: it looks for the place where the opening comes back, and that must be SECS later. A tenth of a second off is heard as a stumble."""
import sys, subprocess, numpy as np
secs, sr, bad = float(sys.argv[1]), 24000, 0
for f in sys.argv[2:]:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4")
    n = int(.4 * sr); first = a[:n]; best = (0, 0)
    for d in range(int((secs - 1) * sr), min(len(a) - n, int((secs + 1) * sr)), 6):
        w = a[d:d + n]; best = max(best, (float(w @ first / (np.linalg.norm(w) * np.linalg.norm(first) + 1e-9)), d / sr))
    ok = abs(best[1] - secs) < .004 and best[0] > .9; bad += not ok
    print(f"{f}: comes back after {best[1]:.3f} s (likeness {best[0]:.2f}), told {secs}: {'ok' if ok else 'WRONG'}")
sys.exit(bad > 0)
