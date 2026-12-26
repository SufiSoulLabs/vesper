# The idea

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

## About the idea in the middle (24 December 2026)

The owner asked whether the game stood out, and wanted it brutal. The answer was: the look, yes; the game, no. Then the middle was rebuilt.

- **Ask it early, not after months: what does the player do here that they do nowhere else?** If the hero could be swapped for any other hero, the idea is not in the game yet, only in the story.
- **Look for the rule that lies.** The story said he takes light from people. The rules said the windows come back by themselves. Fixing that one lie did more for the game than ten new features.
- **Give the good choice the same thrill as the bad one.** Paying a light back throws him just as high as taking one. A kind act that feels like a chore will be skipped.
- **One rule, said everywhere.** The same debt is in the windows (candles), the counter, the neighbours' words, the comic page, the paper and the map. No second system was added.
- **Consequence without scolding.** The first version said "dark because of you" and "owed". The owner's own work is about gentleness, so now the water at the door keeps each home's light safe until he brings one back. Same rule, kinder words, no fine from the next district. A pool with the windows still lit says it better than any counter.
- **Say who, at the moment of choosing.** "Dinner is on the stove in there" appears while the button is held and he can still let go.
- **A getter does not survive `Object.assign`.** It is read once and frozen. The counter stayed at zero until a picture showed it.

## About a look nobody has (24 December 2026)

- **The owner turned this look down, and it was taken out.** "Every light draws" gave each home its own drawing style. On paper it was the boldest idea of all. In pictures it was "messy" and "unclear". It must read at a glance first, and be new second. The code is in the history at `63dd0cc`.
- **A new look comes from the game's own rule, not from a list of styles.** About 500 projects were opened, two links out from the design ones. None held the answer. "Light is what he takes" did: so light became the thing that draws, and dark became paper.
- **Make it visible the same hour, on a copy.** One picture settled what a page of argument could not.
- **Do it once, over the finished picture.** `hands.js` (in the history) read depth, finds the spot in the world, asks which home is nearest, and redraws. Patterns are tied to walls and streets, and change size in steps with distance, so they neither swim nor flicker.
- **The hero keeps his ink lines in every hand.** In pure stitches or blueprint he vanished.
- **Say what was checked.** No game with this was found in the searches made. That is not proof that none exists.

## About keeping to the look that was chosen

- The owner chose the comic look by reacting to real pictures. A written guide to someone's taste never outranks that. Before trying another look, say plainly that it is a departure and why.
- "Too flat" is a note about light and depth. It is not a reason to drop the comic look: light the scene properly first, then print the comic look over that light.
- Offer a new look as the same moment two ways, with a switch, so it can be judged by eye.
- Print dots belong on open sky and water. On walls and people they read as messy.

## The best idea must be in the hands (26 December 2026)

The owner agreed with two faults: the game asked for the same thing nine times, and its best idea, a darkness slowly taking the hero, was only watched. What was done (`painting/will.js`, all numbers in `WILL`):
- **Make the theme disobey.** The darkness wakes by itself, offers to fight for him, and afterwards goes for the light of people he saved. The player holds the same key that takes darkness in to hold it back. One key, one meaning.
- **It must never feel like broken controls.** It always calls first (a sound, black arms, one line that names the key), holding on always works, and it never flies him through a wall or cuts into a film.
- **Give both answers a thrill.** Letting go: double blows, nothing hurts him, the fight ends sooner. Holding: a golden pulse knocks everybody off balance. The price comes later, is seen in windows and not in numbers, and can be paid back.
- **When a round repeats, change what the hand does, not only what comes after it.** One to three: hold on. Four to six: it escapes and is chased. Seven to nine: it holds him, and he has to let go in time. Three groups of three can be learned; nine different rules cannot.
- **What runs away must be seen going.** It first flew through the building, so the player looked at a blank wall with a ring on it. It goes round the corners now, the first place is in view, and the camera looks after it. Black birds on black glass were invisible until they burned.
- **A choice the ending does not answer is not a choice.** The owner asked "What happens if we listen to the darkness?", and the honest answer was: hardly anything. Now a player who let it drink over a third of the light (`S.owes`) meets another last act. Before adding a choice, write down what the last scene does with each answer.
- **The price must land at once, on something the player loves.** The owner asked "Is the consequences stark enough?" Before the last scene it was not: a few dark rooms you could walk away from, so listening was simply the smart move. Now the painting he earned there burns to cracked ash beside his hand, and his body stays blacker for every home left dark. List what each choice costs in the fight, right after, for the rest of the game and at the end; an empty row is a hole.
- **Evil is shown by something beautiful, never by something ugly.** The chaos round him widened with every yes: beautiful, but it covered the fight, and the owner had it cut to a thin line of fire round his whole body (a patch in the middle of him was refused: follow the outline). Beauty never gets in the way of the hands. Music bent out of tune was tried the same day and thrown out: "isn't aesthetic". In its place the man in the water changes: first his eyes, then red from the heart outward, until Umbra looks up at him. Turn a thing the world already has instead of adding one, then check that the player's own camera ever sees it: the reflection was always out of the picture, so he now stops and looks down, once. Three times was too many: a strong picture is shown one time. It all starts at the first yes, never before, and goes back when he refuses and mends. Check what else could set it off: holding on too long also drained light, and would have started it with no yes.
- **Do not make a temptation safe.** I offered to let silence mean no; the owner refused: *"The power should have a side effect"*, and giving in is fun in a fight. Saying nothing for two seconds stays a yes.
- **An effort must save something, at once.** The painting used to dry up even when the player stopped the darkness: *"that shouldn't happen"*. Now any press, however short, saves the painting, and only the lights are the price. Power keeps its side effect (the owner wants it, and likes giving in during a fight), but the worst loss is only for doing nothing.
- **The fallen hero keeps his face.** The owner took the all-black figure back: his own face, red eyes, red clothes, black boots, and he turns round to look at you. You must see that it is still him.
- **The player always chooses.** The darkness always asks, with a sign you see and hear and one key that always wins. Taking him without asking was tried and thrown out the same day.
- **Judge by what can be seen and mended.** Only the dark windows count, not how often he said yes. A room lit again is forgiven, so there is always a way back.
- **Turn the player's own lesson against him, once, and fairly.** Buildings 7 to 9 teach "let go in time". At the end the darkness says "Let go of E" when he must hold. The game warns first in its own voice, the lie is red and in quotes, and he has a second and a half to take it back.
- **The fall becomes a rescue.** The owner, after one evening of adding prices: "The story is becoming way too dark and I'm not liking it." Every price was asked for or fair alone; together they made a horror story. Thrown out: an ending where he is lost for good, people who blame him, and a darkness that takes him without asking. Now he still falls, and the people he helped light their windows and call him home. A price may hurt, but the story ends in light. After each new dark thing, read the whole story from the start, not only the new part.
- **Measure a limit with a player before choosing it.** One who took the power nine times but guarded the windows lost about 0.2 of the light; the first limit had been a guess.
- Not proven yet: whether a stranger hesitates. If nobody ever does, bury it.

## Do not call a concept a game
The owner corrected this: the painting is a concept. Judge a concept by whether the idea lands, not by how much there is to do. Leave out everything that is only there because games have it.

## One idea, one colour, everywhere
The story became clear when a single thing (chaos) explained the flood, the empty rooms, the enemies and the hero's power, and had one colour in the walls, the fights and his body. When a story feels thin, look for the one cause behind what is already on the screen before adding anything.

## The verb and the ending must agree with the theme
Two corrections in one message. "Take doesn't make sense for what he does": he cleanses. And being thrown into the sky after each building "looks beautiful but doesn't match the theme". Beautiful is not enough. Now he is heavy with what he took and sinks, nine times, so the one time he rises, at the end, means something. Save the biggest picture for the last minute.

## Not everything has to point at the story
The first wall paintings were a poem about the hero. The owner wanted "just aesthetic graffiti". In a game that already explains itself, some things should only be beautiful.

## Beauty decides what comes in
The owner's rule for anything ported or added: it must make the picture more beautiful, or it stays out. "I don't want people if they're just blocks." Look at the old part up close, in the new world, before offering it. Figures built from balls and tubes do not pass.

## About gifts and marks the player makes

- Making things must be a free present, never the way forward.
- Give the player's marks one style nobody else in the city uses, so they know their own from far away.
- **Let the player make something with the move they already have.** Painting needed no new screen and no brush tool: running paints, jumping changes the colour. Repeating every stroke round the middle makes a careless run look designed.
- **Shapes that cross must merge.** Outlining every stroke gave scribbles. Keep the ink of one colour on a sheet under its paint, and crossing lines become one bold shape with one clean edge.
- **Never wipe the old one until the new one exists.** Starting to repaint and walking off first erased the painting. The old one now stays until the new one has more than thirty steps in it.
