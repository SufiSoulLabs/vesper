# The world

## About worlds that never end

- **More of the same is not more.** Each kind of place needs its own landmark, its own way to move and its own rule. Differences that change no decision are not noticed.
- **Make a place from its coordinates, not from chance.** Then only what the player *did* has to be saved.
- **Check the generator in bulk, by script,** and go to the edge in tests: of 1,681 districts, 387 shared a name with a neighbour.

## About borrowed things, and the street

- **The owner said "the car etc aren't rendering well", and it was three faults, not one.** Stock models that never got the style, lamps that were never lit, and a road painted half a block off, under the houses. When one thing looks wrong, stand next to it and look at everything around it.
- **A recoloured stock model still looks borrowed.** Everything that stays on screen is drawn by the same hand: flat faces, one light, ink in the gaps, a hard streak on the glass.
- **At night a vehicle is its lights.** Headlamps, tail lamps, lit bus windows and the light they lay on the road do more than any detail on the body. A dark patch under it keeps it on the ground.
- **Photograph every place the player can stand**, not only the places the tests go. All the pictures were taken on roofs, so the street stayed wrong through many versions.
- **Simulate anything that moves by itself.** Minutes of traffic can be checked in seconds without a picture. It found cars that ran red lights, because they decided again on every frame. Decide once and keep to it.
- **Let a moving world run for ten hidden seconds** before the player arrives.
- When a generator loses a feature, keep using up its random numbers, or every place after it moves.

## About the street (24 December 2026)

- **Look where the player goes now.** Skimming brought him down to the pavement, where the walls were blank. Shops, painted shutters and doors changed the look of the game more than any other single step that week.
- **Paint it, do not build it.** All of it is drawn in the wall's own paint (`shop()` in `skyline/look.js`), with no new shapes. It goes dark and comes back with the building.
- **Printed dots are for small sizes.** Large ones on a wall look like leopard skin. Pen strokes suit big dark walls, one way only: crossed, they look like tartan, and wavy, like wood.
- **Wet asphalt pulls lights into tall streaks.** Mirrored windows looked like scribble. A few wide streaks look like rain.
- **What must be seen from far away has to burn through the haze.** The far towers were red only in their small windows; at a distance those melt into the wall, and the black glass and the haze then covered them. `burn` in `TOWN_F` (`painting/look.js`) lets that red through both. Judge such a thing from a roof, not from its foot.
- **Paint is not free.** The first version was about a quarter slower at street level. Skipping what is sunlit or far away brought it to 10 to 14% with software drawing. Not measured on a real graphics card.

## About big empty surfaces (roofs, 24 December 2026)
- **Half of every picture was one flat colour.** Players of a rooftop game look at roofs more than at anything else. Photograph the ground they stand on, not only the skyline.
- **Paint before props.** Skylights, painted suns, stripes, ball courts, tar patches and rain puddles are all drawn on the flat roof. No new objects, nothing to trip over, and the same time per frame in the software test (256 before, 263 after, on a computer without a graphics chip).
- **One idea to a roof.** The building's own number picks it. Some roofs stay plain, so the painted ones are noticed.
- **Tie the decoration to the main verb.** The skylights look into lit rooms, and go black when Vesper drinks the building. Now standing on a roof shows what he is taking.
- **Paint must lose to the hero.** The first version used pure yellow, cream and violet, and he vanished in it. Mix every paint with the roof's own colour until he is the brightest thing there.
- **A puddle that mirrors the top of a night sky is a black hole.** Bend the reflection down to the horizon, where the colour is.
- **Give a pattern a far version.** Past a certain size only its average colour is drawn, or it sparkles.

## About crowds

- **Measure the space first.** The pavement was one metre wide with lamp posts down the middle. Nobody could have walked there, so nobody would have looked right there.
- **Routes, queues and small dodges are enough** for passers-by. No path-finding library is needed.
- **Let the graphics chip swing the limbs.** 150 people with moving arms and legs cost two drawing calls and 600 triangles each.
- **People are believable when they answer.** Looking round, waving, pointing up and jumping back at a landing matter more than how they are drawn.
- **A perfect score is a reason to look again.** A crowd test reported no overlaps at all because half the people had no valid position, and every comparison with "not a number" is false. Count the invalid ones first, and always count who is not moving.
- **"Never appear in view" needs an exception for fast arrivals,** or every street he drops into is empty.
- Choose hair, coat and skirt separately. Whole ready-made characters repeat within one queue.

## People without models: pose a real body, keep the outline
Free body data (MakeHuman, CC0) posed by the bones, dressed, and reduced to a black shape behind lamplight gave warmth no small 3D figure did. `painting/making/shadows.py`. Trousers and sleeves must be drawn as cloth, or everybody looks undressed.

## Repeats are seen at once
Sixteen figures in hundreds of windows read as copies. What helped, in order: more figures (48), then a rule instead of chance for who stands where (column times nine plus floor times five, modulo thirty, keeps equal ones eighteen metres apart), then mirroring, small changes of size, and empty rooms. Chance alone puts twins side by side.

## About neighbours and small jobs

- **An empty roof needs a home, not a crowd.** One table laid for supper, a string of lanterns and somebody beside it changed the title screen more than any effect.
- **Light tells you where people are.** The homes were dark lumps until each stood in its own warm pool. Objects people own should be lit by their own lamp, not only by the sun.
- **Whatever the player is looking for is never in shadow.** The kite, the cat and the parcel are drawn flat and bright.
- **Pay in something that stays.** Points are forgotten. A lantern line that you can ride, and that is still there next week, is not.
- **Optional means optional.** Small jobs never move the mission's marker, never count towards it and go quiet in a boss fight.
- **One balloon at a time.** The nearest person speaks, and the caption steps out of the way.
- **Additive light on a bright floor turns white.** Mix towards the colour instead, and leave the alpha channel alone if it carries the glow.

## About people who remember

- One flat list of facts about the world, and a table of lines that each name the facts they need. The line that needs the most wins. General lines catch the rest. A new line is a new row, never new code (`skyline/talk.js`).
- Say a line once, ever, and only count it once he has had time to read it. When the good ones run out, say something very short.
- What he did for this very person beats everything they have heard about him. Without that rule the cat's owner talked about the street lamps.
- People give their name before their opinion.
- Two people who answer each other are worth ten who talk to him. One field in the row does it.
- Leave a pause between speakers. Back to back they become noise.
- Show it as well as say it: the rescued cat has kittens the next time, the kite has company.
- A speech bubble needs the speaker in the picture. While somebody talks he turns to them and the camera moves aside so his cape does not hide them.
- Tips belong at the edge as soon as a fight starts. Ours sat on top of the enemies.

## Soft is not blurred
The owner asked for the city to feel soft, like a painting. A brush filter over the old picture came back as "you've just made it vague". When a reference is named, open it, run it and read how it is made before changing anything. Halcyon turned out to be sharp paintings, mist, few colours and still water. What made it work then:

- Halcyon is soft because of light, mist and few colours, not blur. Its skies are detailed paintings, kept sharp.
- Sky first: open air, few and mostly warm lights, buildings in one family of colour taken from the sky.
- Only action spreads the comic. It runs outward from the blow like ink in water, stays beautiful while it does, and then the painting comes back.
- Solid gold needs the costume's own light and dark under it, or he looks like a bare statue.

For a new game take `library/parts/painted.js`; `painting/look.js` is the same with Vesper's city in it. The prototype is in the history: `cc08242:earlier/painting-prototype/`.

Learned while taking it out (27 December 2026):

- **The painting of the sky is the whole palette.** Shadows, mist, the edge of light and the colour of far hills are read from that one picture, so nothing can clash. Change the picture and the light changes with it.
- **A sky for a game is not a landscape picture.** The player sees a sixth of the way round at once. A cloud that looks right in the whole picture fills the screen in play. One whole heap of cloud must fit in one view.
- **A cloud has one light side and one dark side.** Lighting every puff by itself gives popcorn.
- **Lamps go green when they are made brighter than white:** red stops first, green catches up. Keep the colour and add the glow.

## Rare is what makes a thing dangerous
Every hut had the red energy: 234 of 284 buildings. Now only towers do, 55 of them, and only a few are in view. The same red means more, and there is somewhere calm to look.

## Anything pinned to a building goes on the building, not on its number
`world.js` sorts the buildings nearest first as he moves. Marks kept by slot number end up on somebody else's wall.

## Progress belongs in the world, not on top of it
Nine small windows with shapes under them, in a corner, were meant to show the whole path. To the owner they looked "erratic and random". If it needs a legend, it does not belong. What replaced them (since removed as well, see *A handsome villain, and a night that moves* in `people.md`): one star for each building freed, in an arch with the top stone missing. Nobody has to be told that something is still to come, and at the end it is him.
- **A counter needs a reason in the story.** Those nine stars were pretty and said nothing about people coming home, so they went too. The lit windows already count.
- Leave a gap in the shape of the answer. Unfinished shapes ask to be finished.
- Fill it from the outside in, so every new one points at the gap.
- Give each step two quiet seconds of its own, looking up, and a note that climbs.
- A thing in the sky needs a place to see it from. The first spot showed four of nine between two towers. Now the map is searched for open water with the whole arch clear, and no wire in front.

## Make the world move because the player moved

Wind alone is a screensaver. Washing that whips after Vesper as he passes tells the player how fast he is, without a number on the screen.

## "Let the city guide the player. A very gentle signal, and nothing that's not aesthetic"

The owner's words, 26 December 2026. The answer is `painting/calls.js`: one person in the nearest dark building holds a lamp to the window.

- **Do not point at the goal. Let somebody there want him to come.** An arrow says "objective". A child with a bear and a lamp says why. Look for the guide among the people, light and music the world already has.
- **It is found by contrast, not by size.** One gold window in a wall of black glass needs no blinking. It keeps the game's own colour meaning (gold is light, red is the darkness that won).
- **It must belong to the drawing.** The first lamp lay across two windows. Work out the same grid the wall is drawn with and fill one real window.
- **A guide has to work when it is hidden.** Behind a corner a few small lights show the way. They follow the real path through the streets (filled out from the goal in squares), not the direction that points nearest, which leads into dead ends. And it must still be in the picture when he stands below it: the lamp first hung eight metres up and left the view on arrival.
- **The guide goes with him.** Owner: "Shouldn't the lamp move to the building he's nearest to instead of sticking to wherever it got lit on". Nearest is the only rule. The lamp first preferred a building in view and held on to the old one, and burned up to 9 seconds in the wrong place while he stood beside another. Moving buildings is not enough either: on a long wall it must take a window a few steps ahead, where he is looking, or it burns behind his back.
- **Nothing may call him over the edge.** Owner: "The lights also lure him outside the boundary of the city". Eight dark towers stood in the outermost ring, some with the lamp in the wall that faces out, and the small lights found a way through the water beyond. Now the outermost ring never has a goal, and the map of the streets ends before the border does. `painting/check/border.cjs` stands him in forty places along the rim: wrong in 9 before, in none now. Every guide needs to know where the world ends.
- **What the lamp promises, the wall must keep.** Beside a corner the game took whichever wall was closest, a plain one, and said there was no darkness. A building that needs him now comes before one that only stands closer.
- **A sound that repeats must be music.** It waits for the score's own bar, uses a note that lies in all the chords it can fall on (D here), and sits about 8 dB under the music.
- **Help comes only when it is needed.** On a clock, every eight seconds, he ran 70 m past the corner. Now the lights come when he runs the wrong way or stands lost, and never when he goes right: faster, with no more lights in the air.
- **Look at a guide while he is running.** The lights hung where they were born and he ran past them; then they flew into a wall. They travel with him, and a wall pushes them out on his side, so they slip along it.
- **Spread the looking over many pictures.** Searching for the best window in one go cost 23 ms and would have been a stutter. One wall per picture costs under 1.
- **Measured, all nine buildings, the fights won for them:** 72 of 72 by eight pretend strangers, middle 20 seconds a building, longest 56, no press at an empty wall, the lamp never longer than 1.2 seconds away from the nearest building. Before the lamp: 21 to 152 for the first, with 2 to 10 empty presses.
- **A strange failure that will not come back is still a bug. Record it.** One stranger in many stood at the right wall and could not begin. Written down in full, it was the tallest tower: the darkness fled to the roof, the roof was further than the 130 m that count as "lost", so the chase was over as it began, every time. Measure "too far" along the streets, never through the height. Behind it sat a second one: the darkness waited on the tip of the spire. `check/tower.cjs` climbs it with real running (8 seconds).
