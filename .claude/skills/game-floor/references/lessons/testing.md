# Judging and testing

## About judging

- **The first photo tour found three faults in ten minutes that every test had passed:** street posts in front of the hero, shadow edges like stairs, and cars that all looked purple. See `critic.md`.
- **Things between the camera and the hero step aside.** `aside()` in `look.js` leaves out the part of a post or a bus that would cover him.
- **A shadow edge needs blurring and then cutting.** Average nine samples into a curve, then make it hard again. Sharpening four samples keeps the stairs.
- **Do not paint moving things in the colours of the background.** Violet and indigo cars were picked fairly and still vanished into a purple city.

- **Take the colour away.** `scripts/value.py` puts each picture beside a grey copy and a tiny one. Nine pictures of Vesper, 24 December 2026: whenever he flies, dashes or rolls with buildings behind him, he sinks into their lit windows in grey and is gone at thumbnail size. Against a plain roof he reads well, against a dark wall only while his coat is light (later cured for fights, see *Black needs a light wall* in `fights.md`). The windows are the brightest and busiest thing in the frame. Hue alone was holding him up. Fixed the same day: `quiet` in `look.js` drops the detail out of the walls right behind him, the way a comic drops a background out behind a figure. The first patch was too wide and put the whole skyline out. Keep it just wider than he is.
- **Look at what the markers cover.** In the same pictures the target marker sits on his back, one marker lies over the cage counter, and the message box covers his feet. Fixed: `clear` in `job.js` lifts a marker over his head and off the words, and the message box sits in a corner, where comic captions go. A marker that has just appeared must start in the right place, not glide there.

## About testing with human hands

- **A bot that never errs says nothing about difficulty.** Give it late eyes, crooked aim and wrong choices, and leave out the drawing, so a mission takes seconds (`skyline/fair.mjs`).
- **Check the test before believing it.** Its first results were nonsense: only the test's clock ran, not the game. If an expert hand does badly, suspect the hand first.
- **Then look at where the shots go, not only at the result.** Faster shots changed nothing: they missed by 10 metres, because speed is the shield of a fast hero. Danger must fit how the hero moves.
- **An enemy must not take away the only way to reach it.** And whenever two things feed on the same thing, decide what happens when it runs out: one player in six stood for 15 minutes with a frozen charge, and nothing told him why.
- **The last step of a won fight must be easy.**
- **Measure sounds inside the game's mix.** `skyline/soundlevels.mjs` found the warning before a shot at -50 while the music sits near -28: practically silent. Blows were nearly as quiet, and landing and explosions vanished on a phone.
- **Measure what the player hears, not the raw file.** The music for keeping the light is 5 dB quieter as a file, but the game already turned it up. Only about 1 dB is left. That warning was wrong.
- **Try a suspected fault before fixing it.** The picture did come back after a phone took the graphics away. What was missing was the pause and the shadows.

- **A test player cannot vouch for a person.** In a [record of thirteen AI-made games](https://github.com/wharton-generative-ai-labs/gamedev-skillset/blob/main/docs/GAME-LESSONS.md), one passed every check and its owner still called it "very very broken". The mouse had never been captured, and no bot noticed, because bots set the aim directly. Ours does that too. So aiming, touch, menus and understanding stay "not checked" until someone plays.
- **Ask what a warning looks like to a stranger.** In that record a deadly thing was taken for a reward while every test passed.
- **Check where things are, not what the variables say,** above all after a restart.
- **About 100 games for a direction, 200 for a verdict.** Six or twelve show only large faults. Near the middle, 100 games are still about 10 points out either way.
- **"Too hard here" means measure everything again.** One shared number moves every stage.
- **Do not blame the test player too fast.** What looks like a clumsy bot is often the game. The quick proof, when it stops somewhere: run the last version beside it, and print every four seconds where the player is, what he holds and what the page tells him. Ours stood at the eighth building holding a key for six minutes; the old version did the same, so it was the player and not the change.
- **The same luck does not give the same game.** One stuck game finished when it was replayed. Record the path of every game that gets stuck while it happens.
- **A pretend player must not know more than a person.** Ours dodged attacks from behind that nobody could have seen, so the numbers said all was well. It now answers only what is on the screen, or what the game tells it.
- **Ask whether it could be seen in time, not whether it was seen.** Every shot is on the screen in its last instant. By that measure no hit came from behind. Counting only what was in sight for a third of a second, more than half did.
- **First find out how much luck there is in the measurement.** The same game, measured twice with six beginners, gave 44 hits and then 32. Any change would have looked like a success. Use about twenty games on each side, and count hits per minute in short games.

## Test the picture the player gets, at the speed they get it
A jump in time during a test showed nine empty walls: the paint needs its five seconds. Check what a test skips before believing it.

## A test that skips ahead must arrive in the same state
The first photographs of the ending had no stars, because the shortcut to the end jumped over the moments that light them. Set what a player would have by then, or make the ending set it itself.

## Test an ending from its own beginning
A pretend player that must play everything first never reaches the end in a short run. Give it a way to start there, and one run for each ending, the bad one too.

## A picture cannot show that something hangs
Every still picture of the enemies looked right, and they had been hanging for days. Follow the thing through many pictures in a row and count the ones where it should have moved and did not (`painting/check/shades-check.cjs`).

- **Measure the whole body.** The first count watched one wrist, which rests in many good poses, and still said 24% after the repair. Hands, feet and head together said 0 to 1%.
- **Run the same count on the old version.** Only 48% before and 1% after shows that the repair did something.
- **Before a change goes out:** `bash painting/check.sh OUT` runs the whole set in one go, 26 checks in about six minutes.

## Bugs worth remembering

- **State that outlives a restart.** The light-off effect put the windows out again after they had been given back. Clear effects on restart, and test finishing, replaying and finishing again.
- **Frame-based timing.** The fight music never started on slow machines, because its meter moved per frame. Use elapsed time everywhere: `1 - Math.exp(-rate * dt)`.
- **Invisible things.** The gold sparks you were meant to aim at had never been drawn. If players need to see it, photograph it.
- **A sound in every state.** Measure what leaves the speakers. The code can say "playing" while nothing plays.
- **Effects near the camera.** Lightning, crowds and drones filled the screen up close. Scale or hide anything within about 3 m.
- **`//` inside a long one-line function** comments out the rest of it. Use `/* */`.
- **Mouse capture** makes the browser report one false jump, so ignore the first 200 ms. It also makes a headless browser crawl, so stub it in tests.
- **Waiting for seconds in tests** fails on slow machines. Wait for a state.

## Close it and come back

The owner asked for it after the game was finished: "make the game continuable if I close it". Plan it from the first day in anything longer than ten minutes. `painting/keep.js` is the small part to copy; `pack` and `unpack` in `painting/shades.js` show what goes in.

- Keep facts, not the running game: which buildings, how many fights, how far the story is, where he last stood on the ground. Work the rest (powers, gold, hour, music) out from those.
- A fight or a film that was cut off starts again. Never wake the player in the middle of a blow or in the air.
- Save by itself, every two seconds and on `pagehide` and when the page is hidden. Phones often close a page without telling it.
- The first page says where he was in one plain line, and offers "Start from the beginning". The old evening is only replaced when the new one has something worth keeping.
- Name things by where they stand, not by their number in a list, and give the record a version. If it does not fit any more, start from the beginning without an error.
- Test by really closing the page, in every stage of the story, and once with storage blocked and once with a broken record.
- It lives in one browser on one device.

## A test player has to learn every new rule
A new rule that waits for the player stops a test that does not know it, and "not finished" then looks like a slow machine. Teach `play.cjs` the rule the same day, with both answers (`HOLD=1` holds the darkness back, without it he lets it out).

## A lost number gives no error (26 December 2026)
"After I cleanse the building, all buildings become dark." With the tendrils one value was deleted from `takeover()` that three other places still used. Half of nothing is NaN, NaN stays for good in anything that eases towards a goal, and in a shader it is black. The page reported no error, all seven checks passed, and it went to the website.

- **When something is taken out, search for everything that read from it** before the build, not only for its name.
- **Test the thing the player does, all the way through, and look at the ordinary world afterwards.** The tests had photographed the takeover itself and the fights, and jumped over the street that came after.
- `painting/check/cleanse.cjs` does one real cleanse, watches every shared number for NaN and compares the same wall before and after. It is in `check.sh`.

## When a green check is wrong

- **A check answers only the question it was asked.** "Can both be seen?" was green while the view leapt twenty times a fight. For everything that moves ask a second one: is it calm? Then break the part on purpose: a check that stays green is worth nothing (28 December 2026). The braid passed four questions on sixty bodies and still lay round her head like the brim of a hat after a dash. A fault seen in a picture becomes the next question of the check, before it is mended.
- **A player's second report beats a theory about the first.** Missing graffiti had been explained by a picture that failed to load. "After I cleanse" found the cause of the darkness in one run. Ask what they did just before.
- **Measure every line on an upright phone too** (390x780, 360x640, 320x568), in the films as well as in play. The opening ran off both sides of an upright phone while the check, which only knew sideways phones, said "all fit".
- **A line that belongs to a moment is counted in game time, never with a timer of the browser.** On a slow phone or in a paused game the words came before what they were about. The test found it because it runs faster than the clock.
- **"No errors" can mean it never started.** The page said COULD NOT START, the test reported 0 errors, because the start catches its own. Look for those words in the test, and look at the first picture. The same test pressed a key by a name the game does not use, so check that the pilot moves before blaming the game.
- **Suspect the test player as much as the game, and suspect equal numbers.** Eight of nine missed the lamp because the player forgot a building the moment it left the screen; people do not. Then nine of nine took exactly 26 seconds: all had walked one path. Give a pretend player what a person has (memory of what was seen, going round what is in the way), start it from different places, and follow one failure second by second before changing the game. And let it know only what can be seen: it followed lights by their numbers and did well while no picture showed any.
- **Green checks answer only what they were asked.** All 18 were green when the owner saw that the lamp stayed where it was first lit instead of going to the nearest building. No check had been told the lamp should be near him. For every new thing write one sentence, "it should always ...", and check that sentence, not only that the player gets through. When the owner sees something the checks did not, the missing sentence becomes a check the same day, and it must fail on the old version first. It happened again with the same lamps: every pretend player found every building, and none could say that some stood on the edge of the city and led him out. **They measure whether he arrives. Ask as well whether it is a place he should be sent to**, and stand a player at the ends of everything: the rim, the highest roof, the first second, the last.
- **Single checks do not replace one whole game.** A new move that catches the player by itself (a post that is grabbed) can get in the way of a fight or a goal that no check visits. Before it goes live, let `play.cjs` go through the story, in parts side by side. Start it at 0, 7, 8 and 9. Started at 4 it gets lost after one fight, in every version: run the published game beside it before blaming the new work.
- **A check must say how much it measured, and fail when that is nothing.** `straight.cjs` said OK with "-Infinity cm": a wrong sign had thrown every picture away. Run every new check on the old, broken version too. If that passes, the check is broken.
- **Never set the limit at what you have.** The lightning lost him from the picture in 8 of 145, so I wrote "fewer than 15" and had a green check with a fault in it. Write down what is right, usually none, and let it be red until it is true.
- **Send several strangers through the whole game, not one through the beginning.** The first building worked for everybody. The tower that could not be won showed only at the fifth, for one in many. Eight strangers with different luck, start to end, print what happened to each.

## A test that need not wait for the clock (27 December 2026)

Playing in real time without a graphics card, one place of a five-minute game did not fit in 85 seconds. `loop.turn(1 / 30)` in `library/parts/loop.js` moves the game on by hand and draws only when a picture is wanted: the whole game in about a minute, in three parts side by side (`by-heart/check/whole.cjs`). It also gives true lengths. That is how we saw a last enemy fall in 3.6 seconds, which no picture had shown. Print how long every part takes, for a good and for a clumsy player.
