# The graveyard

Everything that was built, or nearly built, and then buried. Read it before proposing an idea: it may already lie here. A dead idea is not a bad one. Most died because they were in the wrong game, so each line says when it could live again.

To look at buried code: `git show COMMIT:PATH`. To see that whole version: `git worktree add ../old COMMIT`.

## Whole games and worlds

| Buried | Why it died | What it left behind | Where it lies |
|---|---|---|---|
| *The valley before morning*, the first game: choices that show somebody's strengths | Quiet and written, when the owner wanted awe. "It's not good enough. The aesthetics specifically" | Learning about a person through play, without telling them | `earlier/valley/` |
| *The lakeside*, the same valley in 3D | Borrowed small figures; "the character is just shapes" | Shaping a scene in Blender from Python | `cc08242:earlier/lakeside/` |
| The wanderer, the hero before Vesper | Ordinary next to what the owner loves | The first use of real body data | `cc08242:earlier/wanderer/` |
| Vesper in 2D | Pretty and flat. Polishing did not help; a third dimension did | The 2D parts still work | `earlier/city/` |
| The first 3D street, from a free model kit | Did not match the hero. "Some things like the car aren't rendering well" | One hand must draw everything | `95364cc:skyline/props.py` |

## Looks

| Buried | Why it died | It could live again if |
|---|---|---|
| Every light draws: each home redraws the city in its own drawing style | "Messy", "unclear". Bold on paper, noise in a picture | Only one style is ever on screen at a time. `63dd0cc:skyline/hands.js` |
| A brush filter to make the city soft | "You've just made it vague" | Never. Paint the picture; do not blur it |
| Eyes in two colours, a low brow, a smirk | The hero looked like a villain | It is the villain |
| The gentle round face | "Too cute" | The hero is a child |
| The suit with a guard, pouches, straps and laces | Busy. The owner asked for "more classy" | Never for this hero |
| Umbra as an outline with glowing eyes, then as an ink shape with a painted face | Nobody to remember; then "looks weird" | Many nameless enemies, never the main one |

## Moves and moments

| Buried | Why it died | What replaced it |
|---|---|---|
| Thrown into the sky after each building | "Looks beautiful but doesn't match the theme", and it spent the ending nine times | He rises once, at the end |
| Falling back and sinking into the water | "Isn't visually delightful". It looked like defeat | Kneeling |
| Kneeling, a palm on the water, gold cracks running out (`crack()` is still in `painting/look.js`) | Better, but it could "still be bettered" | The surge, and light that leaves as birds |
| The superhero landing: first one fist and one knee from the side, then low and wide from the front | "Looks weird", twice. It was somebody else's famous pose, and it was about the ground, not about what he carries. Measured later with `painting/check/touch.py`: his shin went 78 mm through his chest. That is what the eye kept calling weird | Vesper: the surge (`painting/surge.js`). Umbra: he comes down slowly, in silence, and closes his hand (`COME` in `shades.js`). His leap ends in a stamp |
| A violet flame round him | A new effect for a word that meant one we had | The comic world spreading from him. The flame: `0fb5705:painting/chaos.js`. It lived again in gold as the surge, until that went too: next line |
| The surge: a burst of golden flame, hair standing up, chest out (`52e759e:painting/surge.js`) | "It's technically the opposite right. He's being taken over by dark energy". It was a picture of somebody gaining power, at the moment when something takes him | The takeover: `painting/surge.js`, poses `taken` and `torn` |
| Fighting the dark with his head in his hands, cords wound round his body (`394d60d`, `painting/making/poses.py`) | "Holding his head like a headache". The pose said pain, and the cords looked like tangled wire | Cords from the hand of ink to his wrists |
| The takeover on a red haze, sparks as big as his head, him hauling the cords in (`3efa851:painting/surge.js`) | "It can be more visually delightful": black on muddy red, gold on orange | A red sun behind him, and whips that swallow him (`painting/surge.js`) |
| Racing through the city as lightning, with dash kept pressed (`5f780b3:painting/lightning.js`, `races` in `game.js` there): nine metres every tenth of a second, drawn bolts, a camera that flies on evenly | "Dash is so close to it". Both only go fast. Good for a game in which lightning is the hero's one power | Falling through the water into the city it remembers: `painting/deep.js` |
| Two leaps with the legs thrown to the side (`tuck`, still in his recordings) | "His legs still flip left and right unnecessarily" | He jumps straight |
| Sixteen whips tying the lotus shut (`130c7fa:painting/surge.js`) | "The tendrils are not needed" | The shut flower alone |
| The giant hand of ink standing up behind him, with cords to his wrists (`ec35fd1:painting/surge.js`) | "The very beginning could be better" | The black lotus |
| The gold sun with flat rings and big flames, or with straight even rays (never saved) | A child's sticker, and a war flag | The same painted sun at dawn, with a thin uneven crown of flames |
| The cape taken halfway through | It spent the best moment early | It comes straight after the last fight, and he keeps it to the end |
| The cape given only after he has let everything go | The owner: it should come "immediately after the fight and not later". That is when he becomes a superhero, and the reward had come two scenes late | Umbra falls, the cape, and the player flies with it before the story goes on |
| The cape as a flat sheet torn into two tails | Pink, stiff, a board on his back. The owner: "His cape can be better" | One pleated piece in crimson satin with a gold hem |
| A gold lining for the cape | Fine in the street, mud brown in front of the moon | Deep red inside as well, gold only at the edge |
| The cape fastened in front, at the collarbones | It cut through his chest like a splinter | Its edge ends on top of the shoulders |
| The power-up as a thick arch of fire in ink | A campfire he stood under. The owner: it "can look more aesthetic" | Three thin veils of light, clear in the middle |
| His old coat coming back when he lets go | The biggest moment ended in the clothes he started with | The gold leaves the universe behind it, and his boots stay gold |
| A way up through lanterns hung at random | They went through him and through the camera: "a bit glitchy" | Two threads of lanterns wound round his path, and the shader pushes every one aside as he passes (`uPart` in `lanterns.js`) |
| An opening flight for the painting | A misunderstanding: the owner meant the title page | The loud title page and a short film |

### What it costs when the darkness takes over

All built and buried on 26 and 27 December 2026.

| Buried | Why it died | What replaced it |
|---|---|---|
| The darkness as a temptation: "offers him double strength", "You always say yes to me", "He said no", "So why does he feel worse?" (`24c71b0:painting/shades.js`, `will.js`) | "The game is not about him choosing good or evil" | It wants control, he knows the price. The same rules, other words (`lessons/story.md`, last part) |
| Music bent out of tune, more each time | "Isn't aesthetic" | His reflection becomes Umbra, once |
| The comic world widening round him each time, then a small patch on his belly | "It impacts the game"; then it did not follow his shape | A thin line of fire round his whole body |
| His body blacker for every home left dark | "Black already stands for something else" | Red cloth, for an hour (`aa6d3b0:painting/look.js`): it cut through the black above his gold boots. See the next line |
| The red line round him growing thicker with what he owes | "The red doesn't look good as the silhouette as well. Just the amount we already use" | The thin line stays thin. Dark windows and a dead painting already say what he owes |
| Gold climbing over his whole body with every win | The owner loves gold boots with black above; by the eighth building the trousers were gold | Gold stops at the boots, and the seams burn brighter |
| Three looks into the water | "Once is enough", and not the first time | One look, after the darkness has won again and again, where he changes all the way |
| People who blame him, a darkness that takes him without asking, an ending where he is lost for good | "The story is becoming way too dark" | The people light their windows and call him home |
| Creases in his coat and trousers wherever a joint bends (27 December 2026) | Owner: "No don't make the coat crease. It's not aesthetic or needed." Correct cloth, but it broke the clean shapes | Smooth cloth in broad planes of light. Movement shows in the coat tails and the cape |
| Umbra all black, without a face | The owner wanted to see him: own face, red eyes, red clothes, black boots | `uUmbra` in `painting/look.js` |
| The painting drying up although the player fought it | "That shouldn't happen" | One press saves it |

## Signs, words and extras

| Buried | Why it died | What replaced it |
|---|---|---|
| Nine small pictures of the buildings on the screen | "Erratic and random" | Nine stars |
| Nine stars in an arch with a gap | "Doesn't seem relevant": they counted, and meant nothing | The lit windows, and the night moving on. `0fb5705:painting/stars.js` |
| A poem about the hero, painted on nine walls | The owner wanted walls that are only beautiful | Graffiti about nothing in the game. `78bfc47:painting/murals_nine.py` |
| "Take", for what he does | The wrong verb for a man who heals | "Cleanse" |
| The dark energy in every hut, 234 buildings | It meant nothing, being everywhere | 55 towers, a few in view |
| Goodness without a price | The kind run was the fastest, so there was no choice | Both ways cost something |

## Turned down before being built

- **A city shared by many players.** The owner said no: "A new way of doing something" was the wish.
- **Nothing happens if the player does nothing** when the darkness reaches for him. The owner: "The power should have a side effect", and being taken over is fun in a fight.
- **Filling the streets** with stairs, boats and signs, because another game has them. The owner: "Nah. It'll stray from aesthetics." What got a yes for instead: the sky, the water and the last blow answering him.
- **A sequel, a reskin or a starter game.** The floor is knowledge, not a template.
- **Paid makers of models, music and voices.** Free only, unless the owner agrees. The list is in `toolbox.md`.

## Not dead, waiting

Good ideas the owner has put off ("We'll think of other ideas later"). Do not build one without asking. Do not think them up again either.

- ***The Morning Star*, a sequel with Umbra.** Proposed on 26 December 2026; the owner has only asked for the bridge to it, the second star (`painting/home.js`), and has not chosen this story. A game of its own, in cold blue that warms to gold. He walks home, without cape or powers, to the city he failed, where people shut their windows. He cannot take the darkness in, because that broke him: he carries a small light from one person to the next, and each has to trust him first. The darkness offers him his old strength back. Vesper's story runs from sunset to the hour before dawn; in this one the sun comes up at last. The evening star and the morning star are one star. Still open: who is behind the first closed window, and what did he once do to them?
- **His reflections rise out of the water.** The answer to "what power would be the most attractive" if the game became famous; the owner said *"This could come later."* Surrounded, he strikes the water, and every man he has been rises from his own reflection: one for each home he saved, each takes one enemy, and they fall back like rain. Earned by landing blows, two seconds long, simple figures for a phone. Before Umbra he strikes the water and nobody rises.
- ***One window* and *What the water kept*** (`art/`). Two quiet pictures the owner found beautiful: *"I will get back to it. We will."*
- **Letting go early as the main rule of the game.** Stop before all the lights are back and he stays more himself, but the top floors stay dark. Put off with "We'll think of other ideas later". A part of it came later: in buildings 7 to 9 he must let go in time (`painting/will.js`).
- **Fighting with more of the place:** railings, windows, a parked car. Walls are done (`lessons/fights.md`).
- **Moves written as a sentence,** with [Kimodo](https://huggingface.co/spaces/hugging-apps/kimodo-motion). It needs a switch in the owner's Hugging Face settings.
- **Five strangers, watched in silence.** Offered several times, not done. It would settle more than any search.

## What the graves have in common

1. **Most were beautiful and meant the wrong thing.** Ask what a gesture says before polishing it.
2. **The replacement was often already in the game.** Look there before inventing.
3. **Nearly every one was visible in the first picture.** Show one early.
4. **A dead idea may only have been in the wrong place.** The flame was wrong as something he always wears and right as one second of power. Look here for parts.
5. **An idea may need to die twice.** Icons became stars, and stars became windows. Each time it moved further into the world and off the screen.
