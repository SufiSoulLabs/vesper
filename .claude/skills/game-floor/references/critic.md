# The critic

Tests say that a game works. This page finds what the owner would point at first. It exists because a road was painted in the wrong place, and unlit cars drove on it, while every test passed.

Where it comes from: other people building in the browser with Claude describe one builder and one separate critic that sees only pictures, from the same camera spots each round (we could only read a search summary of those write-ups, not the articles). The ninety-second test is from `mixel-quality-bar` in [mixel-desktop](https://github.com/mixel-games/mixel-desktop) `2c2207e`, MIT. The list of questions is ours.

## Each round

1. **Take the tour.** `node tour.js OUT` photographs six fixed spots in every kind of place: a corner, the road, the kerb, above, a roof, and looking up. A new game needs its own spots, chosen where a player can stand and not where the tests go.
2. **Look at the pictures before the code.** Write down what a stranger would see. Do not explain it away: "that is only the camera" is a fault too.
3. **Answer every question below with yes or no**, naming the picture. "Fine" is not an answer.
4. **Fix the worst three**, then take the *same* pictures again and compare. If a picture did not change, the fix did not work, whatever the code says.
5. **Stop** when a round finds nothing a player would mention, or after three rounds. Then ask the owner.

## The questions

- Can you see the hero, whole, in every picture?
- Can you still see him in grey, and at thumbnail size? (`scripts/value.py`)
- Does a marker or a message box cover him?
- Is anything standing between the camera and the hero?
- Does everything touch the ground, and is it the right size beside the hero?
- Is everything that should be lit, lit? Does its light land on something?
- Is each thing where it belongs: cars on roads, doors at street level?
- Are edges of shadows and shapes clean?
- Do things that should differ, differ? Count the colours.
- Does anything look borrowed from another game?
- Is anybody there? Do they notice the hero? Do two people beside each other look like twins?
- Which picture would you be embarrassed to show? Begin there.

A critic only finds what it is asked about. When the owner sees something this list missed, **add the question the same day**.

## The first ninety seconds

Give the game to someone who has not seen it, say nothing, and note:

- by 15 seconds: do they know who they are, what to do, and how to begin?
- by 60 seconds: can they say why something happened, and try another way?
- by 90 seconds: can they win or lose, name one choice they made, and start again?

An agent can rehearse this. It cannot replace it.
