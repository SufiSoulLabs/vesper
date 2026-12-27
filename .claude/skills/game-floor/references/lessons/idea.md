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

The owner agreed with two faults: the game asked for the same thing nine times, and its best idea, a darkness slowly taking the hero, was only watched. What was done is in `painting/will.js`; what was tried and thrown out is in `graveyard.md`.

**Putting it in the hands**
- **The struggle is not a test of character.** The owner, 27 December 2026: the game "is not about him choosing good or evil". The darkness wants control because that is what it is; he knows the consequences, and the struggle is part of having the power. So no line may judge him, tempt him with a bargain, or let him wonder why it hurts. It wants to take over, he keeps control or loses it for a moment, and he carries on. "Yes" and "no" in the code and in the notes here mean only that.
- **Read all the lines in one go, from the first page to the last.** Each was fine where it stood. In a row they contradicted each other: the opening put the darkness into him, and after the first building it was news again; the last page praised "you" where the story says "he". "He" is for the story, "you" is for the hands of the player. Do this whenever the meaning of the story shifts.
- **Not before he is somebody.** The darkness made its offer in the first fight from the day it was built, and nobody minded until his clothes turned red and it could be seen. The owner: it takes him too early. Now four fights are his own; then one new thing at a time: the fourth building runs, the fifth fight offers, after the sixth it wants windows, the seventh building holds him. Making something visible also shows when it happens: look at the timing again.
- **Make the theme disobey.** The darkness wakes by itself, offers to fight for him, and afterwards goes for the light of people he saved. The key that takes darkness in is the key that holds it back. One key, one meaning.
- **It must never feel like broken controls.** It always calls first (a sound, black arms, one line that names the key), holding on always works, and it never flies him through a wall or cuts into a film.
- **When a round repeats, change what the hand does, not only what comes after it.** One to three: hold on. Four to six: it escapes and is chased. Seven to nine: it holds him, and he has to let go in time. Three groups of three can be learned; nine different rules cannot.
- **What runs away must be seen going.** Round the corners, never through the building, with the first place in view and the camera looking after it. Black birds on black glass were invisible until they burned.

**A temptation and its price**
- **Give both answers a thrill.** Letting go: double blows, nothing hurts him. Holding: a golden pulse knocks everybody off balance.
- **Do not make a temptation safe.** I offered to let silence mean no; the owner refused: *"The power should have a side effect"*, and giving in is fun in a fight. Saying nothing for two seconds stays a yes.
- **The price lands at once, on something the player loves.** *"Is the consequences stark enough?"* It was not: a few dark rooms you could walk away from. Now the painting he earned there can burn to ash beside his hand. List what each choice costs in the fight, right after, for the rest of the game and at the end; an empty row is a hole.
- **An effort must save something, at once.** Any press, however short, saves the painting; only the lights are the price. The worst loss is for doing nothing.
- **Judge by what can be seen and mended.** Only the dark windows count, not how often he said yes. A room lit again is forgiven, so there is always a way back.
- **Measure a limit with a player before choosing it.** One who took the power nine times but guarded the windows lost about 0.2 of the light; the first limit had been a guess.

**Showing evil**
- **By something beautiful, never by something ugly,** and never over the hands of the player. A line of fire that follows his outline, a reflection that becomes somebody else.
- **Turn a thing the world already has instead of adding one,** then check that the player's own camera ever sees it. The reflection was always out of the picture, so he stops and looks down.
- **A strong picture is shown one time, and it is earned.** The reflection first came after a single yes. The owner moved it: only when his choices keep siding with the dark.
- **Work backwards from the last costume.** *"That's why his final costume is the same."* Everything he wears before must lead there; check each step beside the final picture.
- **One colour, one meaning.** Black stood for the darkness he takes in and also for the light he owes, so neither could be read. The owner: *"Gold as the darkness he has mastered. Black as the darkness he has consumed to save people. Red as the darkness that he has let win over him."* Write such a table before colouring anything, and keep the last step (all red) for the last act. Then give each colour its own place, so they never fight: gold his boots and seams, black his body, red whatever is taking him over right now, and the far towers where the darkness has already won. Red was once kept to a thin line round him; in a fight he then turned into a black shape on a red world, and the owner corrected it: *"Instead of all black when the darkness takes over during the fight, his clothes should get red, maybe eyes too, but keep showing his face and neck."* **The clothes carry the meaning, the face stays.** A hero without a face is one more shadow, and beside his black enemies nobody can tell who strikes. The first answer went too far and coloured him in every hard blow as well: *"He becomes red when the darkness takes over, not at any other time."* **A sign that also comes without its cause means nothing.** Count that (`painting/check/red.cjs`). Colour the cloth, keep skin, hair and eyes, and look at it next to the enemy at the size of a stamp.
- **Not everything needs a sign on the hero.** What he owes was drawn on him three ways in one day (black skin, red cloth, a thick red outline) and each spoiled the costume. The dark windows and the dead painting had said it all along. Before adding a sign, look whether the world already shows it.
- It starts at the first yes, never before, and goes back when he mends. Check what else could set it off: holding on too long also drained light.

**The end**
- **A choice the ending does not answer is not a choice.** *"What happens if we listen to the darkness?"* The honest answer was: hardly anything. Before adding a choice, write down what the last scene does with each answer.
- **Turn the player's own lesson against him, once, and fairly.** Buildings 7 to 9 teach "let go in time". At the end the darkness says "Let go of E" when he must hold. The game warns first in its own voice, the lie is red and in quotes, and he has a second and a half to take it back.
- **The fall becomes a rescue.** *"The story is becoming way too dark and I'm not liking it."* Every price was fair alone; together they made a horror story. He still falls, and the people he helped light their windows and call him home. A price may hurt, but the story ends in light. After each new dark thing, read the whole story from the start, not only the new part.
- **The fallen hero keeps his face,** and turns round to look at you. You must see that it is still him.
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

## After the end

- **The ending must be remembered.** Vesper gave everything for the city, and the page then forgot it: next day the same first page, as if nothing had happened. Now the last page keeps his city, the first page shows him as the star, and one press brings him down (`painting/home.js`, test `painting/check/home.cjs`).
- **One small new thing each real day, and it stays.** One lantern, one sentence, one kind of weather, all chosen from the number of the day, so no server is needed. What he finds hangs in his sky for good. After sixty evenings the first page itself shows sixty. It asks for a minute, never for a streak: a missed day costs nothing.
- **Build it from what is there.** City, people, paintings, rain, cape and star already existed. New were one lantern, its thread of light and fourteen sentences.
- **Reward in his hand, not beside his path.** He flew past the lantern so fast that nobody saw it. Now coming within nine metres is enough, and it flies along at his shoulder while they speak.
- **A sequel begins with a question inside the first story, not with an announcement.** After the seventh lantern a second star lights, and the only words are "There are two of them tonight." No name, no "coming soon". Look for the door that is already open: who was left without an ending? Here it was Umbra, healed and with nowhere to go.
- **The new story needs its own sentence, and it answers the first.** First: let go of the darkness. Then: you can come back from it. If the sentence is the same, it is more of the same.
- **A quiet thing that happens once must be impossible to miss, and still never forced.** The first time, the star lit behind a tower. Now it waits until he is high and the way is free, he rises a little as it lights, and the view goes there by itself, unless the player is looking around: then their hand wins. After that it is there every evening, so nothing is lost.
- **Look at the whole sky before placing a light in it.** Photograph all eight directions in every weather. Beside the sunset a silver star was one more bright spot; opposite, in a dark gap between clouds, it is the only one, and it stands where the morning would come from.
- **An effect has a reason, and the reason can end.** Light puffed from his hands because he had no cape yet. With the cape they went on and hid the city. When a power changes, look what its old signs still do.
