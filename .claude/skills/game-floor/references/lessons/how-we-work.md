# How we work

## Go back to the shelf
The handbook had been read for the first Vesper and hardly since, and the game had become something else. Going through it again with the new game in mind was quick. What it gave, December 2026:

| From | It says | Became |
|---|---|---|
| `library/game-audio/` | "Silence is a sound"; silence or a sparse bed when a boss is shown | The music stops while Umbra lifts his head, and before the city answers |
| `library/highest-bar/enemies/` | No character is a black silhouette; a boss is alive on every screen | His face, the light in its cracks, his own idle |
| `library/highest-bar/game-feel/` | Effects near the lens are capped; the big moment is rare | Lanterns shrink near the camera; only the ending gets everything |
| `library/highest-bar/quality-bar/` | When polishing stalls, change the method | A new gesture for the cleansing, not a better fall |
| `library/motion/` | Recorded moves we had never opened | The kneel, his walk, his stagger |
| `library/aesthetic/` | One subject; near, middle and far | The view from behind him over the city |

Looked at and left alone: hit markers, killcams, wave controllers, heads-up displays, auto exposure, light pools. They are for shooters or for realistic light, and this is a painting.
Still open from the same reading: nobody has listened to the sound on real speakers.
- Ask of each shelf: does this serve the feeling the game has *now*? Take three things, not thirty.

## Keep every finished version apart
While trying ideas, the original game's own folder was changed, fifteen files of it. A plain merge would have replaced the owner's original without a word. A new version goes in its own folder from the first line. Before any merge, compare the folders that were meant to stay the same.

## "I don't want to figure out the things we have already figured out"

Said on 25 December 2026, about this handbook, for at least the fifth time.

- **We had written down what we found and what went wrong, but not the way.** Every repository was in here, and still a newcomer had no order to follow, no script for an empty machine, and numbers from the older game. Now: `from-zero.md`, `library/setup.sh`, and *The numbers of the painting*.
- **Several tools were not saved at all.** The ones that measured lag and stutter, played on a phone and looked through recordings lived on a machine that gets wiped. A tool used twice goes into the repository the same day.
- **The way of working is part of the result.** The clothes and faces of other people were saved, and how we made them was not: fetch, build, photograph beside the hero, look, change again was eight loose scripts on a machine that gets wiped. Now it is one command, `hero/person.sh`. The proof was somebody who did not exist yet, made from a fresh copy. It found a wrong path at once, and then a grandmother came out right at the first try. After every new kind of thing: make one more of it, from a fresh copy (27 December 2026).
- **File by subject, not by date.** Asked to tidy up, we found the two longest pages in the order things had happened. The same warning stood in three places and a pack had been called "kept for later" after it was in use. Put each new note beside its neighbours, and take out the one it replaces.
- **Old attempts live in `earlier/`,** so the first page of the repository shows only what matters now.
- **Test a handbook like a game: from a clean copy, with nothing else.** Take a fresh copy, follow only what is written, and compare the result. It takes minutes. Reading it over again proves nothing, because the reader already knows the answers.

## Not solved yet

- The new contact in fights, the new run, the straight jumps and the way through the water, 26 and 27 December 2026: measured and seen in still pictures. Nobody has yet said how they feel in the hand.
- The painting, 25 December 2026: the owner has played it on a phone and found the stutter, the small buttons and the sudden loss of sharpness, which no test had. Not yet confirmed on that phone: the last cure for the sharpness, and whether the takeover scene is too heavy for it. Its sounds have not been judged by ear.

- Difficulty is tuned with simulated hands only. No person has been timed yet.
- Never measured on a real graphics card, and never heard by the one who wrote the music.
- **Is Vesper one of the best? Not yet (26 December 2026), by the five things in `SKILL.md`.** Look and character: strong. **The weak place is the street** (looked at beside *Messenger*, a browser game the press praised, on the same machine): its ordinary corner has a boat, stairs, a man at work, signs and boxes, and ours is often a bare grey-violet wall filling the screen. The owner heard this on 27 December and decided: no more things in the street, *"It'll stray from aesthetics"*. So the calm walls of Vesper stay, and he gets better through light, colour and timing. Our best screens hid that, because we always photographed them. So judge a game by a picture every six seconds of a walk through it, never by chosen scenes. Finding the first building was slow too, and is solved: *Let the city guide the player* in `world.md`. Movement and fights: good in pictures and tests, feel unknown. Sound: unknown, never judged on real speakers. Reasons to come back: there is one since 26 December, a new evening and one lantern each day after the story, and a second star after the seventh that opens the next one (`painting/home.js`). Not known: whether seven real days is too long to wait for it. Nobody has come back yet to prove it, and the player is still alone, while four of the five best contest games are shared. Proof: missing, as far as we know only the owner has played it. Smaller things seen on 24 December and not looked at since: large plain roofs right under the camera, and distance markers over the score labels.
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

- **Reading how is not the same as being able to take it.** The way he takes a blow, the view in a fight and the spacing were well described and still locked inside Vesper's code. Made into a part and tried a hundred times on strange bodies, the view at once showed a fault Vesper's tests had not: on an upright phone beside a wall it lost the hero. Taking a thing out is also the best test of it.
- **Written down is not the same as ready to use.** The owner asked for a floor and got a list of files to borrow from. Trying to start a different game from it showed that the controls, camera and sound could not be lifted without Vesper, and that nothing said where the anatomy came from. Test a handbook by starting something else with it.
- **Label what you store.** After a lot of collecting, nobody could say which guides had helped. Each one now says proven, read or barely used, with the reason.
- **Never describe a project from its listing.** A search result was written down as a swinging game with its own skill. Opened, it was a quiet walking game with no skill at all.
- **What nobody opens goes out.** The owner asked for the lowest-value things to be removed (26 December 2026). The labels made it quick: whatever had proved nothing in Vesper left, with one line saying how to fetch it back. A record of a search is worth keeping only as far as it saves the next one: what was good, and what is closed to us.
- **When the meaning changes, the handbook changes too, not only the game.** The lines had been rewritten, and seven pages here still taught "saying yes to the darkness". After such a change, search every page for the old words.
- **A solved thing is finished when it works somewhere else.** Weight, contact and footwork became real parts only once a dummy with other bone names could use them.
- **A handbook must travel.** It was only useful inside its own repository until it was packed as a plugin. Pack it from the same files, with no second copy to keep in step, and test it from a folder that knows nothing.

- **A record of the search is not the result of it.** The list of tools had grown to 5,300 words, most about where things came from. What helps the next game is what to take, and when; the rest is in the history (27 December 2026).
- **Clear out by proof, not by taste.** On 27 December 2026 the owner asked for the least useful things to go. First we listed what nothing mentions and what the music tool really loads, then deleted, then rendered every tune again: byte for byte the same. What stays in the history needs its commit written in the graveyard, and its lesson moved to a page before it goes.
- **Make the thing smaller to find.** On 26 December 2026 the owner asked to consolidate the repository. Forty test and workshop files lay among the game's own; they are now in `painting/check/` and `painting/making/`, and the root holds only the game. Move with a script that rewrites every mention, then run `scripts/handbook.py`, which looks for names that lead nowhere.
- **A search diary is not a reference.** Eight searches for movement had been added one under the other. They said that one set was used, not used and not reachable, all on the same page. Now one table says what is used, what is good and still waiting, and what is closed to us, and the next search changes that table (27 December 2026).
- **The instructions are part of the part.** The cape was lifted out and its own first lines said "facing" where the code wanted "behind him". On a stranger's body it came round to the front in 21 of 100 pictures. The author never sees such a mistake, because he knows what he meant. Follow your own instructions on a body that is not yours, with a test that counts.
- **Copying over something that has grown its own lines loses them.** The game's page was copied onto the website by hand, and its description and share picture were gone for some minutes. The rule against it stood in this handbook. What has been done by hand twice, and has a trap in it, becomes a script: `painting/to-site.sh`.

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
