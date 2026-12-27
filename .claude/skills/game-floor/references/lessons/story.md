# Story and staging

## Ask what a scene is for before building it
"The first start playing scene should be like the main version" was read as the opening flight, and a whole flight was written. The owner meant the title screen. When a request can mean two scenes, show one picture of each first.

## The first page sells the game, so it is as loud as the game's best moment
The owner on the quiet title of the painting: "so boring. I want how it was in the original game". It had taken the calm look because the world is calm. The comic at full strength, the big printed name and the hard button came back, and the comic drains into the painting when play begins. Put the new first page beside the old one before calling it done. The last page may be quiet; the first may not.

## A story moment is directed, not just shown
The owner's words about the first cape scene: "needs to be more legendary and well made". It had been two figures where the fight happened to end, one camera, five seconds. What fixed it (`painting/cape-scene.js`):
- Choose the place. Search the map for open ground with the light behind and clear sky on every side, cut there under a short veil.
- One idea per shot, six shots, each with its own lens. Wide for who, close for the face, low for the power.
- Hold back, then let go: music out, wind only, no smile, until the one instant it lands. Then sound, comic colour and a frozen frame together.
- The object is an actor. The cape flies its own path, changes colour as it crosses the sun, and is bigger than real for its one shot.
- End inside play: the last shot is him leaving the ground, and the player already has the new power in the air.

## The moment he becomes a superhero

The owner: the cape "immediately after the fight and not later", "a more legendary scene with the appropriate music". And: "the villain also uses the super hero landing. Fix from there as well".

- **Measure a pose before you argue about it.** `python3 painting/check/touch.py painting/hero.js`. The landing had been judged by eye three times; one measurement said the shin was inside the chest.
- **When a move is wrong for one character, look for everybody who uses it.** It was fixed on the hero and left on the villain, twice (his entrance and his attack).
- **A villain arrives in the opposite way from the hero.** Vesper bursts open. Umbra does almost nothing: upright, slow, no sound, one hand that closes. The less he does, the more the world breaks when he does it.
- **Give the reward at once, and then let the player use it.** The scene ends in the air, with the music still going and the controls back in the player's hands. A film that ends in a power you can use is worth twice the film.
- **Write the music to the film.** Pick a tempo where a bar is a round number of seconds (96 beats: 2.5 s), put the cuts on bars, and put the landing on the first beat of the loudest bar. Same tune as the whole game: alone and minor before, in major after. It is as quiet as possible until then; that is what makes it loud.
- **Put the light behind him.** One huge moon exactly behind his head, a low camera that backs away as he rises. One picture carries the scene.
- **Nothing may cross the hero or the lens in the great shot.** Give the crowd of things a shape with room inside it, and let them move out of his way.
- `classList.toggle(name, undefined)` flips the class every time. Always give it a real true or false (`!!`). It hid a whole scene behind the curtain, and the scene itself was fine.

## Step back for the big moment
A close camera made the most important act look like a blank wall. Seen from far down the water, level, with the waterline in the frame, the same act became the best picture in the piece.

## A scene needs a near and a far
In the cleansing the building was beautiful and he was a dot. Now the camera is close while it goes into him and while he falls, and steps back only when the lights return. Near for the person, far for what he did.

## A beautiful thing nobody sees is not in the game
The owner wants a game that is also an aesthetic, poetic micro experience. The first murals were perfect in posed pictures and invisible in play: he was thrown clear and the next fight came. Look at pictures from a real run, not staged ones. Then give beauty its own few still seconds, with no hints, no icons, and a key to skip.

## A pretty picture can still be the wrong gesture
Falling backwards into still water looked fine in a photograph. In play, the ninth time, it was a man being beaten. The owner: "isn't visually delightful". The gesture must say what he is doing, and he is mending. So he knelt, laid a palm on the water, and gold cracks ran out from it. (Later replaced by the landing and the birds; the rule stayed.) The hand causes it, the eye follows it outward, and the lights answer.
- For any move that repeats, ask: what does it say, where does the eye go, and is the last time as good as the first?
- Something should grow each time. Here the chaos coming off him does.

## The loud style has to leave when the feeling changes
A red comic stain stayed around him in the calmest shot of the game, because it faded at its normal rate. When a scene turns quiet, end the effect; do not wait for it.

## Words belong off the picture when nobody is playing
Captions over lit windows were hard to read. In every moment the player only watches, they sit in the dark bar below the picture. Anything that is always on the screen ("Sound on") goes away while playing.

## Light a still picture in layers
Judged by the owner as beautiful: *One window* (`art/one-window/`). Render the same view once for each light, save them apart, and add them in the page. Lamps can then flicker, dim and go out live, at the quality of a slow render, on any phone. Blender runs from Python with no window and no graphics card.

## Release needs a build, a held breath and a view
Letting go was a bar filling up while people cheered. What made it a release, in order:
1. **Build.** Voices, one at a time, each more personal. The last one is for him: "Now put it down. We've got you." His body opens with them: bent, floating, arms wide.
2. **A held breath.** Just over a second with no music and nothing moving but him.
3. **Then everything at once,** and the view turns round: we see from behind him what he did.
4. **One quiet line after.** "There you are."
- Promise it early. A few lanterns go up with every home, so hundreds at the end are an answer, not a surprise from nowhere.
- Things that fly past must shrink near the camera. The first lantern filled the whole screen at the best moment.
- Look at the big moment on a phone too. The buttons lay across it, and he stood half outside the picture. Now only one is left, and it says "Let go".
- Something has to be behind the person. Our spot favoured the wall with the painting, which had no windows, so nobody was there.
- **How he deals with it needs cause and effect.** Taken in, carried, struck into the ground, gathered, let go, and the lamps light where it arrives. Each step causes the next, so nobody has to explain it.
- **A big landing needs its own low camera.** From above it was a dot.

## The last act turns the first one round
If the whole game is taking, the end is letting go, with the same key. The meaning is in what the hand does, so it needs few words.

## An opening that shows everything

`skyline/flight.js`. He is flying on the first frame, the player steers, and the loss of the power *is* the story: the street goes dark, and so does he. What it took:

- Free flight would let a stranger crash or miss the view. A drawn path with room to steer around it feels free and always arrives.
- A camera straight behind a climbing hero shows two boot soles and empty sky. Sit a little above, and lean towards the landmark.
- Lights going out cannot be seen from overhead, because roofs have no windows. Look from about 35 degrees, and start only when the player is already looking.
- Check the whole path against every building by calculation before looking at pictures.
- The first lesson after the loss is how to get the power back, not the fifth.
- Panels not drawn yet are pencil frames. An empty page looks broken.

## Every line, from the first to the last

The owner asked four times, each time for the same thing: the words should "make sense, and [be] attractive to people who play the game. And not seem like abstract words"; "rework the text also because you wrote it initially"; "see they are up-to-date with the game"; "I want every line to be perfect from beginning to the end".

**How to do it** (about 170 lines). Do it whenever the story, a picture or a power changes, and once before anything goes public.

1. `node painting/check/words.cjs list` prints every line, file by file. Read them in the order of the game, in one go. In the game, one by one, the drift hides.
2. Write in one sentence what the story is about. Hold every line against it.
3. Look for lines that fight each other, not only for bad ones. Each was fine where it stood; in a row, the opening put the darkness into him, and after the first building it was news again.
4. Check each line against the code or a picture, never against memory. Six of 171 were wrong once, and all read well: "Your hits do more damage now" (no number ever did that), people "in the street" that is under water, bats that were "smarter" but only quicker. For a power, find the number. For something seen, take a picture at that moment.
5. Read what stands outside the game as well: the description for search engines, the first page, `painting/README.md`, the numbers in `craft.md`. They age first.
6. Show the owner before and after, side by side. Then `words.cjs PORT` for the fit on every screen.

**What a good line is**

- **One name for one thing.** The enemy is "the darkness", never "it" in the first line about it. It once had three names. The hero has a name: use it.
- **"He" is for the story, "you" is for the hands of the player.** "He saved nine buildings", but "Hold E to keep control".
- **No line judges him.** *The struggle is not a test of character*, in `idea.md`.
- **A power is a name and a key:** "New power: hold Space in the air to glide." A warning says what happens and what to press, in that order.
- **Feeling comes from a fact somebody could film** ("Somebody waved at him", "His own hands don't always listen to him now"), not from a saying ("The water knows him now").
- **The strongest line is short and says what he does:** "He goes anyway."
- **The first page says in one sentence what you do and what stands against you.** The count of nine tells how far it has come, and the last line answers the first.
- **Say why he can do it, before he does it.** One cause, two sentences: he lit the city's lamps until the light stayed in his hands; the light holds the darkness, and the darkness makes him strong. It has to match what is on the screen (his golden hand).
- **Leave alone what is already right.** The neighbours' small sentences are the warmest in the game, and none was touched.
- One longer sentence once pushed the Start button off small windows. Measure.
