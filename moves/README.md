# Moves

The goal: every punch and kick in the free recordings, cut out, cleaned, named and ready for any game maker's own character.

**Just begun. No move is ready for a game yet.**

- `fetch.py` gets the 60 fight recordings (Carnegie Mellon University, mocap.cs.cmu.edu, funded by NSF EIA-0196217; free in products, the raw recordings may not be resold).
- `find.py` finds, measures and names the blows. First try: 294 blows in 40 recordings. Of ten blows cut by hand for Vesper it found seven, and some names are wrong: a roundhouse is called a front kick, and most punches come out as "straight".
- `drawn.py` gets throws, locks and chokes between two people that were drawn by hand after teachers (GrappleMap, public domain) and joins the pieces. `bvh.py` reads a BVH file into points (used for the karate of G1 Moves, CC BY 4.0).
- `two.py` gets real fights between two people: wrestling, swords, MMA, karate (Harmony4D, by Khirodkar, Song, Cao, Luo and Kitani, MIT). It takes only the movement, a few MB, and leaves 350 GB of photos behind. 17 points per body, no hands or feet, so these need more work than the others. This is where throws and holds will come from.

Next: better names, cleaning, then 20 finished moves to judge before the rest.
