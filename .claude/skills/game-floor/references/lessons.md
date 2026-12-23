# Lessons already paid for

## About making

| What we did | What it cost | Do this instead |
|---|---|---|
| Built before searching for skills | The first version was thrown away | That search is done: start from `library/`. Search only for a named gap |
| Built a world around an unapproved character | Rebuilt the world | Approve the hero first, small and close up |
| Polished a flat game | Several rounds of "it's not good enough" | Raise the ambition: new dimension, new verb, new motion |
| Drew all the art in code | Shapes that look like shapes | Free models and recorded motion under one style. Code is for the game and the finish |
| Added beauty before knowing it was fun | Nice pictures, nothing to do | Grey boxes, then beauty |
| Made kindness free | No temptation. The run that took no light was the *fastest*, 37 s against 44 to 51 | Time both paths. In Vesper now, a bot that burns light finishes in about 29 s and one that saves it in about 48 s (one run each) |
| Trusted passing tests | Wrong framing, wrong wording, dark windows | Look at every picture |

## About searching

- The first search finds the obvious. Search by the *problem* ("comic shading", "enemy turn taking"), not only "game skill".
- Read the best two or three repos closely. Twelve installed skills helped less than two good ideas understood.
- One tool per weak spot. Name the weakest part of the game, then look for that.
- Say plainly what was used, what was only read and what was refused.

## Bugs worth remembering

- **State that outlives a restart.** The light-off effect put the windows out again after they had been given back. Clear effects on restart, and test finishing, replaying and finishing again.
- **Frame-based timing.** The fight music never started on slow machines, because its meter moved per frame. Use elapsed time everywhere: `1 - Math.exp(-rate * dt)`.
- **Invisible things.** The gold sparks you were meant to aim at had never been drawn. If players need to see it, photograph it.
- **A sound in every state.** Measure what leaves the speakers. The code can say "playing" while nothing plays.
- **Effects near the camera.** Lightning, crowds and drones filled the screen up close. Scale or hide anything within about 3 m.
- **`//` inside a long one-line function** comments out the rest of it. Use `/* */`.
- **Mouse capture** makes the browser report one false jump, so ignore the first 200 ms. It also makes a headless browser crawl, so stub it in tests.
- **Waiting for seconds in tests** fails on slow machines. Wait for a state.
- **Counting things in tests.** A check expected four lit buildings and the street had eight. Read the expected number from the game.
- **Placeholder wording.** "0 burned and 0 fell" reads like a form. Leave out zeros and write for one, none and many.

## Not solved yet

- The bots are hit once at most, so Vesper is probably too easy for a skilled player.
- Not measured on a real phone or graphics card, and never heard by the one who wrote the music.
- Next ideas: a tuning panel so the owner can shape the feel, people in the streets, small optional choices during the mission.
