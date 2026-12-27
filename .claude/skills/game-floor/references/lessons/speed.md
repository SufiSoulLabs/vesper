# Speed and sharpness

## The rules, in one place

| Rule | How we know | Checked by |
|---|---|---|
| Even comes before fast. If 60 a second cannot be held, show a steady 30 | "It still stutters a little bit" | `painting/check/even.cjs`, `painting/check/smooth.cjs` |
| Nothing heavy happens "every so often". Cut it in pieces, one in each picture | A rhythm of 48 48 48 83 | `painting/check/even.cjs` |
| Quality never changes suddenly. Steps of .08, and never under 1.2 on a phone while 60 can be held | "It didn't stutter but the quality suffers sharply suddenly", then "still diminishes more than I'd want" | `painting/check/sharp-check.mjs` |
| Draw every look once, unseen, on the first page | Umbra's arrival froze the game for 0.9 s | `scripts/cost.cjs` |
| Pixels cost, triangles rarely. The game's own thinking hardly at all | Under a tenth of the time | `scripts/cost.cjs` |
| Nothing new is made in the loops that run most. Under about 60 KB a picture in a fight | The cape alone was half of the waste in a fight | `painting/check/waste.cjs` |
| A big scene may cost more, but know how much | The takeover: 14% over normal play without a graphics card. It was 25 to 40% while the hand was a picture filled by the pixel; petals are shapes | `painting/check/scene-cost.cjs` |

## "The game is lagging. Why?"

Measured part by part before changing anything. Our machine draws without a graphics card, so only the ratios count.

- **The game's own thinking was under a tenth of the time. The rest was painting pixels**: the main picture, then the water's reflection at about half of that again, both multiplied by how sharp the screen is. Look there first, not at the number of triangles.
- **There were two different lags.** Slow all the time (pixels), and sudden freezes (something met for the first time). They need different cures. Umbra's arrival stopped the game for 0.9 s.
- **Loading a look is not enough. Draw it once, unseen, on the first page** (`ready` and `J.warm` in `painting/`). A driver finishes its work only at the first drawing. After that, no freeze was left in any fight we measured.
- **Let the picture adapt from the first page, not from the first step.** Sharpness is now settled about 3 seconds into play instead of 12 or more. A struggling machine also smooths edges more lightly. (It also drew the reflection every second picture. That was a mistake: see *"It's not moving smoothly"*.)
- **Drawing the depth of the city first gave nothing here.** Tried, measured, taken out.
- Compare at a fixed sharpness. The first comparison was wrong because the game had chosen a different sharpness in each run.

## "It's not moving smoothly. And the buttons could be bigger"

Said on 25 December 2026, minutes after the painting went public: the first report from outside our own tests.

- **Buttons for thumbs, sizes from the owner's own phone.** 126 and 108 points were our answer to "bigger", and a day later a little too much: "dash and jump 10 percent smaller and cleanse 20 percent smaller". Now jump 113, dash 97, cleanse 86, on an arc with at least 10 between them (`#pad` in `painting/index.html`). A button's size says how often it is needed. Words at 24 or more, and a stick of 130 to 158. The first ones were 78 to 92 and passed every test, because a pretend finger never misses. Start a new game with these.
- **Never share heavy work out over every second picture.** On phones the reflection was drawn in every other picture to save time. Heavy and light pictures took turns, and that is what stutter is. Draw it small, every time.
- **Even beats fast, and even beats sharp.** Our rule looked at the middle picture, so four late ones in ten counted as fine. Now one late in eight is too many (`library/parts/sharp.js`). If 60 cannot be held, show a steady 30.
- **Start a phone low and climb.** It used to start at one and a half times and work its way down while somebody was forming an opinion. Now it starts at 1.25, just above its floor.
- **If lowering does not help at once, keep going.** The old rule went back up to full sharpness, because a screen can only show whole beats and the first step often changes nothing.
- **Test the rule on pretend phones** (`painting/check/sharp-check.mjs`): fast, slow, hot after three minutes, saving power. It takes a second and showed what no picture could.
- **"It still stutters a little bit", said later that day. An average hides a rhythm.** Every fourth picture took nearly twice as long (48 48 48 83): the shadow map was drawn again in one go every 12 metres. Now it is drawn unseen in nine pieces, one in each picture, and then swapped, and squares of the city the sun's map cannot see are skipped. `painting/check/even.cjs` shows the rhythm. Look for it before looking for anything else.
- **Everything done "every so often" is a hiccup.** The list of buildings was measured, sorted, filled in and sent in one picture in 24. Now each step has its own picture.
- **"It didn't stutter but the quality suffers sharply suddenly", the next answer from a real phone.** We had cured one fault with another: in a heavy moment the picture could lose 40% of its sharpness in one step, and we had even written that softer is forgiven. Soft is, sudden is not. Now: steps of .08, two bad seconds before anything happens, never under a floor while 60 can be held, then a steady 30 before going softer. The first floor, .85, was still too soft for the owner (a phone has about 3 dots to a point, so 1 is already a third of what it can show). Now a phone starts at 1.25 and the floor is 1.2; under that it goes to a steady 30 first, and in steps to 1, .7 and .5 only if even 30 fails. `painting/check/sharp-check.mjs` fails on any drop over .1.
- **A screen changes its own pace.** Many phones show 60 on a quiet page and 120 when touched. We learned the pace once, on the quiet page, so pictures came unevenly in play. `sharp.js` now keeps learning it.
- **Short functions with plain numbers for what runs most.** The cape's three loops stood in one long function, and the browser kept making small boxes for its numbers. Taken out into three small functions they do exactly the same (compared over 9,000 pictures: no difference), and a fight wastes 63 KB a picture where it was 128.
- **Measure waste after a few minutes, not at once.** The first measurement said 166 to 220 KB a picture and we told the owner so. Most of it was the browser warming up; after 4,000 pictures it was 52 to 128.
- **No small arrays in inner loops.** The camera's question "what is in the way?" got three times quicker and the cape a third quicker, with the same answers to the last digit (compare old and new by numbers).

## Where the time goes

- **Throw the old place away last.** Every trip to a new district built 21 graphics programs again that the game already had. Keeping the old materials until the new district is ready brought that to none. `node late.mjs` counts it.
- **Only what moves should pay for moving.** The wind first ran on every house and car and cost about 8% of the speed. Given only to washing, plants, parasols and trees, the cost could no longer be measured. Check that the "before" copy is really the old one: ours was once an older game still running on that port.

## About speed

- **Count triangles as well as draw calls.** 65 calls looked healthy while 562,000 triangles went by in every frame, whatever the view. Record each draw's size and sort the list; the waste is in the first five lines.
- The hero was drawn twice in full detail, once for himself and once for his outline. The outline never needed it, and in play neither does he. Keep full detail for close-ups.
- Anything repeated across a city needs a distance limit.

- **Slow is not the same as struggling.** Some phones draw 30 pictures a second on purpose to save power. `game.js` read that as trouble, blurred the picture in three steps within about seven seconds, and never sharpened it again. Found by calculation, not on a phone. Fixed in `sharp.js`, tried on pretend phones only. Lower quality only if it makes pictures come faster, put it back if it does not, and change it rarely. (Later replaced for phones: see *"It's not moving smoothly"*.)

## A mirror costs less than it seems
A still-water mirror looked too expensive to keep, but most of its cost was the detailed hero, small trims and a second sky being drawn into it. Hide small things, use the lighter hero and draw the water first, and the flooded city runs about 5% slower than the dry one. Switch parts off one at a time to find the cost before lowering quality.

## Better looks for no speed

*"Are there ways we can enhance the quality without impacting the performance?"* Yes: a pose, a camera and light cost nothing, more things do. Lay the big moments side by side, and repair only the weakest.

- **Standing legs in the air look nailed to a floor that is not there.** The whole ending had them. In the air he hangs from his chest: one leg long, the other knee a little up, toes down (`hover`, `open`, `slump` in `painting/making/poses.py`).
- **Let the world answer, with what it already draws.** Three things on 27 December 2026, together too cheap to measure. When a home is saved the clouds above it turn to sunset for ten seconds, and the water shows it (`uBless`). After the last blow the picture holds, and the painting flows back from the spot where it landed (`uWash`), where the comic only used to shrink. The rings at his feet take a little more gold with every win (`uCalm`). All in `painting/look.js`.
- **Warm light needs two colours.** One gold over blue clouds came out as mustard. Rose in the shade and peach in the light made it evening.
- **Look when the player can see it.** The sky first warmed after the wide view of the city was over.
- **Sharpen fine things, never the outline.** Where the picture is drawn smaller than the screen, the last step in `painting/look.js` tightens windows, clouds and faces. Done everywhere, it gave his outline stairs. It costs about 2% of a picture without a graphics card.

## A file that does not come
"I'm unable to see the graffiti now." The code was right on all 55 buildings. One picture had failed to load once, was never asked for again, and nobody was told. Now `pic` in `painting/look.js` asks again until it comes, and the moment that needs it waits up to twelve seconds.
- When something is missing for the owner and there for us, block each file once and look (`page.route(..., r => r.abort())`).
- Whoever opens the page while a new version is being laid out can get such a hole. So everything that is loaded needs a second try.
- After laying out a new version, wait until every file on the website is the same as ours, and only then say it is there. A bug the owner meets on the website is fixed there first of all.

## One empty picture (27 December 2026)

A new canvas size wipes the picture. Changing the sharpness *after* drawing therefore shows one empty frame, a flash. Always resize first and draw afterwards. `library/parts/loop.js` had this fault until the second game was photographed at the right moment.
