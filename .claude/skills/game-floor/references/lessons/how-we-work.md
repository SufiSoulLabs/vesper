# How we work

## Go back to the shelf
The handbook was read for the first Vesper and hardly since, and the game had become something else. When the work has changed shape, go through [the shelf](../shelf.md) again and ask of each thing: does it serve the feeling the game has *now*? Take three ideas, not thirty. That is how the silence before Umbra and the lanterns that shrink near the camera came in.

## Keep every finished version apart
While trying ideas, the original game's own folder was changed, fifteen files of it. A plain merge would have replaced the owner's original without a word. A new version goes in its own folder from the first line. Before any merge, compare the folders that were meant to stay the same.

## "I don't want to figure out the things we have already figured out"

Said on 25 December 2026, about this handbook, for at least the fifth time.

- **We had written down what we found and what went wrong, but not the way.** Every repository was in here, and still a newcomer had no order to follow, no script for an empty machine, and numbers from the older game. Now: `from-zero.md`, `library/setup.sh`, and *The numbers of the painting*.
- **Several tools were not saved at all.** The ones that measured lag and stutter, played on a phone and looked through recordings lived on a machine that gets wiped. A tool used twice goes into the repository the same day.
- **The way of working is part of the result.** The clothes and faces of other people were saved, and how we made them was not: fetch, build, photograph beside the hero, look, change again was eight loose scripts on a machine that gets wiped. Now it is one command, `hero/person.sh`. The proof was somebody who did not exist yet, made from a fresh copy. It found a wrong path at once, and then a grandmother came out right at the first try. After every new kind of thing: make one more of it, from a fresh copy (27 December 2026).
- **File by subject, not by date.** Asked to tidy up, we found the two longest pages in the order things had happened. The same warning stood in three places and a pack had been called "kept for later" after it was in use. Put each new note beside its neighbours, and take out the one it replaces.
- **Test a handbook like a game: from a clean copy, with nothing else.** Take a fresh copy, follow only what is written, and compare the result. It takes minutes. Reading it over again proves nothing, because the reader already knows the answers.

## Not solved yet

- The new contact in fights, the new run, the straight jumps and the way through the water, 26 and 27 December 2026: measured and seen in still pictures. Nobody has yet said how they feel in the hand.
- The painting, 25 December 2026: the owner has played it on a phone and found the stutter, the small buttons and the sudden loss of sharpness, which no test had. Not yet confirmed on that phone: the last cure for the sharpness, and whether the takeover scene is too heavy for it. Its sounds have not been judged by ear.

- By Heart, 28 December 2026: the calm fight, the halved drawing and the new Noor are measured and seen in pictures. The owner has not yet played this version.
- Difficulty is tuned with simulated hands only. No person has been timed yet.
- Never measured on a real graphics card, and never heard by the one who wrote the music.
- **Is Vesper one of the best? Not yet (26 December 2026), by the five things in `SKILL.md`.** Look and character: strong. **The weak place is the street** (looked at beside *Messenger*, a browser game the press praised, on the same machine): its ordinary corner has a boat, stairs, a man at work, signs and boxes, and ours is often a bare grey-violet wall filling the screen. The owner heard this on 27 December and decided: no more things in the street, *"It'll stray from aesthetics"*. So the calm walls of Vesper stay, and he gets better through light, colour and timing. Our best screens hid that, because we always photographed them. So judge a game by a picture every six seconds of a walk through it, never by chosen scenes. Finding the first building was slow too, and is solved: *Let the city guide the player* in `world.md`. Movement and fights: good in pictures and tests, feel unknown. Sound: unknown, never judged on real speakers. Reasons to come back: there is one since 26 December, a new evening and one lantern each day after the story, and a second star after the seventh that opens the next one (`painting/home.js`). Not known: whether seven real days is too long to wait for it. Nobody has come back yet to prove it, and the player is still alone, while four of the five best contest games are shared. Proof: missing, as far as we know only the owner has played it. Smaller things seen on 24 December and not looked at since: large plain roofs right under the camera, and distance markers over the score labels.
- **Acrobatics are in Vesper** (asked for on 28 December 2026, built on 2 January 2027): round a post, up onto one hand, over a high edge. What it taught is in `movement.md`, *Round a post, and onto one hand*. The owner's rule for more of them: *"what looks good and aesthetic is a priority"*. A move goes in only if a still picture of it is beautiful. The owner saw the pictures and put them on the main branch and the website the same day. The swing round a post looked weird to the owner in play, so it was made new that day: two hands and three beats.
- **He grows, and his golden arm never changes colour** (asked for and built on 2 January 2027): `bodies.md`, *A body that grows with the story*. Measured and seen in pictures; nobody has played all nine lotuses by hand and said whether the growing is felt.
- Proposed the same day, not answered yet, do not build without asking. Vesper: a walk with presence, a low landing held for a breath, and emptying a building as one long breath, floor by floor. By Heart: a good landing on a downhill slope rings a note, and a good run plays the grandmother's melody.
- Next ideas: a tuning panel so the owner can shape the feel, things the player can build or change in a district, music for each kind of district, addresses that friends can share.

## Keeping this handbook useful

**Why it is updated.** The owner pays for every lesson once, with time and corrections. The handbook is how the next agent, who remembers nothing of today, begins where we stopped and makes a game at least as good. Whatever is not in it will be searched, broken and corrected again. On 27 December 2026 the owner asked for this to be remembered: how, and why.

**How, every time something is finished or corrected:**

1. **Same day, before saying it is done.** Ask: what would have saved me hours this morning?
2. **On the page it belongs to** in `lessons/`. If it corrects an older rule, rewrite that rule; never leave two that disagree.
3. **One or two plain lines:** what to do, and what went wrong without it. Not the story of the day.
4. **Something that works goes in as a thing to use, not a description:** a part in `library/parts/`, a script, a check that fails. The page then only says when to take it.
5. **The owner's choice goes in with the reason,** so nobody undoes it.
6. **Take something out** when it is wrong, repeated or never opened. No bloat.
7. **Run `python3 .claude/skills/game-floor/scripts/handbook.py`** (wrong must be 0), and save it together with the work it describes.

**What we learned keeping it:**

- **Written down is not the same as ready to use.** The owner asked for a floor and got a list of files to borrow from. The view in a fight was well described and still locked inside Vesper's code. Made into a part and tried a hundred times on strange bodies, it at once showed a fault Vesper's tests had not. Taking a thing out is the best test of it.
- **The instructions are part of the part.** The cape's own first lines said "facing" where the code wanted "behind him". Follow your own instructions on a body that is not yours, with a test that counts.
- **One question, one page.** "Where is it?" was answered in three tables of ninety rows, and they drifted apart. Now only `shelf.md` answers it (27 December 2026).
- **A record of the search is not the result of it.** Write what to take, when, and what is closed to us. The diary stays in the history.
- **Label what you store:** proven, or only read. Never describe a project from its listing.
- **Clear out by proof, not by taste.** List what nothing uses, take a copy of what the old version makes, remove, make it again and compare byte for byte. Then write in `toolbox.md` how to fetch it back, and move its lesson to a page before it goes.
- **A borrowed guide leaves when our own page or part does the job better,** and at once when it asks for what the owner refused. One skill told every new session to stop until two paid tools were connected; only its drawing code was ever used, and that now lives in `hero/rig/`.
- **When the meaning changes, search every page for the old words.** The lines had been rewritten, and seven pages here still taught "saying yes to the darkness".
- **A handbook must travel.** Pack it from the same files, with no second copy, and test it from a folder that knows nothing.
- **A standard that nobody asks for is a wish.** Two other AIs read that every pose is seen from four angles and that a stranger must find the way, and walked past both. Now `scripts/ready.py` asks for a picture, a number or a trial for each, and for the worst thing a stranger would say. Give the next rule a place where it is asked.
- **Test the test with a game you broke yourself.** `trial.cjs` was trusted only after a game that wins by itself and hides its picture from the finger had failed it in six places.
- **What has been done by hand twice, and has a trap in it, becomes a script.** The game's page was copied onto the website by hand and lost its description.
- **Before making a copying script, ask whether there has to be a copy.** We did make one, and the website carried a second Vesper for a week. The owner, 2 January 2027: *"when the repo can run the game, we don't need to have twice the code"*. Look first at how the owner's other projects do it: each is served from its own repository, and the website is only links.

## Go back over everything that was asked

- **What was once done can quietly stop being true.** On 27 December 2026 the owner asked whether anything had been missed. Every message was read again, also the ones sent while work was going on (they sit in another part of the record), and each doubtful one was checked in a picture of today's game. The red buildings in the distance, asked for on the 25th and reported as done, could hardly be seen. The code was still there. After a run of big changes, go down the owner's list again, with pictures.

## How an agent gets better

The model does not change between sessions. What changes is what it is given to read, what it can check and who corrects it.

1. **Something outside the agent says pass or fail.** A test, a picture, a bot that finishes the game, a number. Without that an agent goes round in circles, because its own opinion is the only feedback.
2. **Judge separately from making.** Agents praise their own work. Look at the picture first, as a stranger, with the written rules in `library/anti-slop/`. For something important, let a fresh session judge it without the story of how it was made.
3. **Two tries, then change the approach.** If a fix fails twice, the idea behind it is wrong. Say what was assumed, drop it and rebuild the part.
4. **Name the weakest part and rebuild that one.** A little polish everywhere is how average work happens.
5. **Turn every correction into a rule, the same day.** Write what happened, why, and what to do next time, in one or two lines, on its page in `lessons/`. "Villain face" became "big eyes, soft brows, a smile, then check it tiny".
6. **Prune.** Notes that nobody needs hide the ones that matter. Remove what turned out wrong, merge repeats, and move whatever is repeated by hand into a script or a skill.

**For the owner:** a precise correction is worth ten new skills. "Beard, ear rings" changed the face in one go. "Better" sends an agent back to the average. Say what is wrong, or show something that is right.

## Before inventing anything

- **Use the effect the game already has.** "Chaos energy" meant the comic world spreading from him, as in the fights. I had made a new violet flame. Before inventing an effect, ask which existing one the words could mean.
