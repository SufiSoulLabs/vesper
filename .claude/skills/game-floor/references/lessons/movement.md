# Movement and powers

## About flying low (skimming, 24 December 2026)

- **Reward the dangerous line.** Gliding close above a street now carries him and speeds him up: 49 metres a second against 26 for the same glide high up, after the same 1.8 seconds. A tap of jump throws him out of it. The best place to fly is now the most exciting one.
- **At full speed, what stands still is not seen.** The first dust stayed where it was made, and the camera flew past it in a tenth of a second. It has to travel along with him, only a little slower.
- **Never make an effect once per picture.** Count it by time, or a slow phone gets a quarter of the dust.

## About chases

- **What flees needs a way of its own, and stays near.** It uses the space nobody else uses, slows down when the player falls behind, and only really leaves when the time is up. The world makes way for it, which is cheaper than making it clever.
- **A hit must keep you in the chase:** the next dash is always possible.
- **An attack on a moving target must allow for its movement.** The dash was timed for a target standing still and ended just short. The player would only have felt that the game was unfair. It came back with the flock the darkness turns into: one press reached it 3 times in 24, because the dash only aimed once and the flock flew on. Now he follows it to the end, 24 in 24.
- **Whatever looks like an enemy is hit like an enemy.** The owner, 27 December 2026: *"The dash isn't attack the bats that darkness becomes."* It could be caught, but he only flew near it and it was gone. Everything he can catch gets what every enemy gets: he goes after it, a real blow, contact, the word, and the view from beside him.
- **Straight up there is no "beside".** The side view was worked out from the level part of the blow. Straight up that part is nothing, and the view ended up inside him. Then take the side from where the view already stands.
- **While the picture is beside him, the view does not say where he wants to go.** A second quick dash would have gone along the picture, away from the flock.
- **A pause added for the eye is a door left open.** The last blow was given .3 s to be seen before the building empties. In that gap he counted as free, and one press of E began the same building again. During such a pause the state is still busy (`will.last`). A check that fails twice is never luck.
- **When a simulation reports a problem, print who and why before changing the game.** The first repair was made to the wrong thing. And zero is believable only once the same counter has caught something.

## Test the power with the real key
The hero could always glide, but from the ground he never got high enough to do it. Try each ability from where a player first stands, with the key they will press.

## Let powers be earned, and let one be seen
The owner wants a hero who starts as an ordinary person. Take away everything first, clothes and cape included, then give one thing back at a time. A power that can be worn is better than one that is announced: he takes the cape from the enemy who had it.

## What separates big-studio movement is invisible help

From Insomniac's own slides on Spider-Man (link in `toolbox.md`), then measured here with `skyline/courier.mjs`, 120 trips before and after:

- People blame the game for a corner they clipped. So he clears roof edges he would just miss, and slips past corners he would just clip. Dead stops fell from 39 to 5.
- Help only where he is already heading. The first version steered people around the very roof they wanted, and trips got slower. Stop helping when he steers at the wall, brakes or turns away.
- After a lift over an edge, take the extra upward speed away again, or he sails past.
- "Do not grab a wall yet" must mean the wall he just left, not every wall. That one rule caused the worst crashes.
- Players go full speed and only then try to stop. Pulling back must brake hard, in every kind of flight. Roofs flown past fell from 0.56 to 0.34 a trip.
- One camera rule for all moves beats a special camera for each. Speed widens the view, and a burst leaves the camera behind. Vesper already did this.
- **Measure a snag, do not guess it.** Half of the first count was couriers braking on purpose. Look at single cases before changing the game.

## Growth the player can see

It beats numbers. In Crackdown the city is the ladder: buildings that took a climb become one jump. For Vesper: reach, not percentages. Built on 24 December 2026 (`skyline/star.js`, `flight` and `reach` in `places.js`):

- Hang the prize where he can see it before he can have it. The first star hung straight over the tower and nobody would have looked up. Now it leans out past the tower, and lit beads run down its chain so the eye follows it.
- Prove the lock and the key with one test (`reach.mjs`): never without a relit street, yes from the tower with one, yes from home with four.
- A gift that only just reaches is a gift that fails. Three seconds of flight worked for a perfect launch and failed one time in four otherwise. Four seconds, a wide catch and a gentle pull near the star made it six out of six.
- Two choices, two kinds of growth. Giving back lends reach. Keeping makes him drink faster and dash more, and never gets him to a star. Neither can buy the other.
- Test with the limits the player has. The first measurement tilted the view further than a mouse can.

## The foot that is down stays down (26 December 2026)

- **He had the fault we had cured in the enemies.** His legs were drawn 14 times a second on a body that glides 60 times, so the standing foot slid at 8 metres a second. Drawing on twos is for somebody who stands still. When a fault is found in one figure, look for it in all the others.
- **Hold the foot where it came down** until the leg is stretched or the recorded move lifts it (`Plant` in `library/parts/meet.js`). It slides 0 now, and the stride got longer and stronger by itself.

## Film the moves in between (26 December 2026)

Asked again for the highest level in fights, bodies, poses and parkour. The vaults and flips were good, because we had filmed them. The fault was in what nobody films: setting off, stopping, turning round, landing.

- **He ran backwards.** Run ahead, press back: his direction was *mixed* from ahead to behind, and two opposite directions cancel out, so he never turned. It had been so since the first version. Turn by the angle, never by mixing directions (`face` in `library/parts/footwork.js`).
- **He stopped like a post.** From 16 metres a second to standing straight in a tenth of a second. Now a real athlete does it: body side on, one leg far out, low (`skid`, from `127_05`). Pull back and he pushes off that leg the other way. Left and right in turn.
- **Setting off, he falls forward first** (`burst`, from `127_19`). **After a landing he gets up,** a third of a second, and does not pop up.
- **The player loses almost nothing.** The turn takes a twelfth of a second longer to come through, and any key takes over at once. Near an edge he brakes as hard as before.
- **Before looking for new material, film every single thing he can do (`painting/check/moves.cjs`), the dull ones first.**
- **A wall runner stands up; he does not lie on the wall.** About 45 degrees from it, not 60 (`1.05` in `painting/game.js`). And a corner is a leap: when the wall ends he pushes off with a recorded running leap (`bound`), where he used to hang with his arms out for half a second. What looks like a stiff pose in one move is often the empty moment after it: film past the end.
- **Test what a new player does on the first street, not what a strong hero does.** The recorded leap needed 9 metres a second and he starts with 8.3, so for the whole first part of the game he jumped in one stiff pose. Nobody saw it, because every film was made with a hero who had already grown. The limit is 5 now.
- **"Sometimes he jumps weird"** (the owner, 27 December 2026) was four faults, and no still picture had shown one of them. Measure hands and feet from one picture to the next (`painting/check/snap.cjs`), then film the worst moments picture by picture.
  - Two recordings mixed by weight: when a leg is turned far apart in them, halfway it goes the other way round, up to two metres in one picture. Play the new move at once and fade out only the difference (`library/parts/blend.js`).
  - Drawn 14 times a second in the air. The leap was one pose, there at once, and then a statue. On twos is only for somebody who stands.
  - The leap had a fixed length and the jump did not: a new hero landed with his knees still up. Now it ends as his feet arrive, whatever the height.
  - Off a wall he turned round in the middle of the flip, as soon as the player steered. A move keeps the direction it began with.
- **Variety is worth nothing if it looks like a mistake.** The plain jump had five kinds in turn, two of them with both legs thrown 43 cm out, once left and once right. One by one each was a fine recorded move. In a row, from behind, his legs flipped from side to side for no reason (the owner, 27 December 2026: "his legs still flip left and right unnecessarily"). Vaults and flips may be many, because something is in the way or he wants to show off. The plain jump goes where he goes: straight, with the leg in front that already was (`leaps`, `painting/check/straight.cjs`).
- **"Are we overfitting or fixing the root cause"** (the owner). When a fault comes back, the first repair answered the measurement and not the complaint: I had smoothed how one pose becomes the next, and never asked whether it was the right pose. The cause was a list played in turn that did not look at what his legs were doing. Then prove it on cases the repair was not made for: other places, speeds, moments, and the old version beside it.
- **Look from where the player looks.** The five leaps were chosen from pictures taken from the side. The player stands behind him, and only from there does a leg swing out. Film every move from behind as well.
- **Cut a recording half a second before the hand touches.** The game starts a vault as early as the way there is long. With less than a third of a second before the touch the hand came down in thin air.
- **The best air move is a butterfly** (`wing`, from `87_01`): he lies flat in the air and both legs sweep round. One leg up and one leg low reads from any distance.
- **A flyer must be able to come down.** With only "hold to climb" he sank a metre a second, and circled over the lantern without ever reaching it. Now he dives where you look (`C.pitch` in the glide of `painting/game.js`). Let a test pilot fly to a point low down, and count the seconds: 5 to 7.
- **A recorded walk has a speed of its own, and sometimes walks by itself.** The woman's walk went 1.3 m in its second and then jumped back, so a game that moved her too sent her twice as far, and no test of the feet came out right. `person.js` now keeps walks on the spot and says their speed: `pace`.
- **On a hill, measure the shoe and not the ankle.** With the ankle alone toes sank 15 cm into a stair. Seven points under each shoe brought it to 1 to 5 cm, on hills, slopes and stairs. Only the foot that carries pulls the hips down, or the whole body bobs with every step (`library/parts/check/slope.cjs`).

## "Isn't glide and ride low over the water the same thing?"

The owner, 26 December 2026, on the list of Vesper's powers. Yes: same button, same pose, a small difference in the numbers, announced as a gift of its own after the fifth win.

- **A power is something the player can do that he could not do before.** Judge it by the button and by what changes in the world, not by its name. A better version of an old power belongs inside the old one, to be found. Say what it is when the player finds it, not before. And be sure it is found: 24 plain glides with nobody aiming at the water, 17 of them rode it. Many of those lasted a blink or were over a wet roof, and the one line about it was spent there. **A hint that comes only once waits for the real thing**: half a second, over water.
- **Write the whole list before adding to it.** One table, when he gets it and what it is for, shows doubles and gaps at once: here nearly everything was movement.

## "Dash is so close to it": the lightning that went, and the water that came

26 December 2026: "How about 5 second electric teleports", "more like a fun thing". He raced through the city as lightning while dash was kept pressed. The next day: "i don't like the lightning power so much. Dash is so close to it." It was well made, tested and drawn, and it was the same thing twice: both only go fast. In its place he falls through his own reflection (`painting/deep.js`).

- **A new power is another verb, not a bigger number.** Say each one in one word: run, dash, climb, glide, strike. If the new word is already in the list, stop. "More of the same on the same key" was my own rule here, and it made the double.
- **Look for it in the idea of the game, not in a list of powers.** The water had shown the city as it should be since the first day. Going in was the obvious thing, and nobody had tried it. It could only be in this game, and the picture was already paid for: one line in the shader opened it.
- **Ask what a wish is for before building it: to win, or to enjoy.** "Spectacle" and "fun" were not a request for a stronger fight.
- **Count what a new thing needs to work.** A button, a charge, a limit, helpers, exceptions: more than one is a system, and nobody asked for a system. The best one needs no key: he falls, and it happens. But only when he is going somewhere: who stands still over the water only lands.
- **A jump in place needs one picture that is true on both sides.** The lens goes down to the water behind him and comes up out of it somewhere else at the same height. Nobody sees the cut. Look for a place with open water before, behind and above, or the first picture there is a wall.
- **Give the end back gently.** After it he glides by himself for two seconds while the lights go out. Falling at once, he went straight in again.
- **A test that forgives a fault you can see is a wrong test.** The one for the lightning let 15 pictures without him pass. Now none may.
- **Search for a name before giving it.** Two new functions had names the ending already used. One crashed, the other quietly began the ending in the middle of a fight.

## Round a post, and onto one hand (2 January 2027)

Three moves from a gymnast, with no new button: jump beside a post and he swings round it, point somewhere and he lets go that way, point nowhere and he goes up and stands on one hand.

- **Look for the place before the move.** Every rope in the city already hung between two posts, and a rope ride just ended in the air. Now the post at its end throws him on. Nothing new was built in the world, and every rope became a better ride.
- **"When he rotates around the pole, that looks weird"** (the owner, the same day). The first swing was one recorded pose on one hand, thrown outwards and carried round. Each still picture looked fine, and that is why it passed. Played one after another they showed a figure on a turntable: nothing in him changed. Judge a move on a strip of pictures from three sides, never on its best one.
- **A deed has beats.** Now: he grabs it and pulls his knees in, kicks out into a long level line, and his legs whip ahead before he lets go. He turns faster with his knees in, slower stretched out, and fastest at the end (`beats` in `library/parts/swing.js`).
- **Show what it costs.** On one arm with his head at the post nothing seemed to carry him. Two hands, one above the other, and a body held out level like a flag: everybody knows how hard that is, so it reads as strength. It also took the last of the dancer out of it.
- **Turn him first, then put the fists on the post,** and always last: 3 cm off at most, on any body.
- **Measure a hand before you move the body it hangs on.** `position.add(a).sub(hand.getWorldPosition())` moves him first and then measures the moved hand. The error doubles in every picture, and he was 400 m away.
- **Letting go starts gently too.** Turning upright at full speed from the first picture jerked his limbs by 59 cm. Easing into it: 31.
- **He lets go where the player points, not when a clock says so:** at the moment his way round meets their direction, after a little over half a turn at least. So it cannot be missed.
- **Upside down, front is behind.** Turned "to face the camera" he showed his back. Look at the picture and not at the number.
- **A ring of light that faces the way he flies fills the screen,** because the camera flies there too. Lay it flat and make it small.
- **Coming out of a turn, a body rights itself round its middle,** not round its feet. Otherwise letting go throws the hips a metre.
- **A flip over an edge needs a slowest speed** (`least` in `trick`). The rule that stretches a leap until he lands left him on his head for a whole second over a deep street.
- **The flip off a high roof belongs to his full strength.** He starts the game too slow for it, and it comes back with the rest of him.
- **Test a move from many sides, not where you built it:** `painting/check/poles.cjs` takes twenty posts, both ways round, and counts the fists, the direction, the walls and the jumps of a limb.
- **A new move sends the test down new streets, and old faults stand there.** The limb check went from 53 to 106 cm. Three guesses failed before I printed what turned in that one picture: he came out of the water upside down and turned over in front of the player. Run the published version on other routes as well before blaming the new work, and after one wrong guess print the numbers of that picture.
- **After a cut, set the body at once** (`C.cut`). Easing is for movement, and nobody moved.
- **Whatever starts must gather speed.** Flips off a wall and barrel rolls began at full speed in their first picture. Easing that first fifth of a second took a foot off a wall from 63 to 51 cm.
