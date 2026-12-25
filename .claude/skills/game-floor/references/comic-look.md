# The comic look, as techniques

How Vesper's printed look works, and how to push it further. These are general techniques. Never use another studio's characters, names or art.

| Where 3D would normally have | Use instead | In Vesper |
|---|---|---|
| A smooth gradient | Two or three flat tones, meeting in dots or hatching. Skin too | `look.js` |
| Blur in the distance | The colour plates slip apart, more with distance | `look.js`, the final pass |
| Motion blur | Two or three crisp copies, plus straight speed lines | dash copies in `game.js` |
| Soft shadows | Hard shapes filled with dots or hatching | `look.js` |
| A soft glow | A flat bright disc whose dots shrink outward | sun, lamp |
| A fading rim light | A hard band in one hot colour | Vesper's pink edge |
| Smooth motion | Poses held for two frames, camera left smooth. Only for the hero while he runs: enemies done this way looked as if they hang (`lessons/fights.md`) | `T.twos` |
| Straight, aligned edges | Lines that overshoot, tilt and miss the fill a little | ink pass |
| Realistic sparks | Jagged shapes, redrawn, with a dark edge and a pale core | `bolt.js` |

**Colour.** Each scene gets one ruling hue, near-black, and one light. Give places and feelings their own colour and keep to it. Shadows change hue as well as getting darker. The hero is the most saturated thing in the picture, or the clearest jump from light to dark.

**Shape.** Choose each character's simple shape first: a wedge, a block, a reed. Put opposites side by side. Remove detail until something is lost, then put one thing back.

**Camera.** Go very low or very high, and tilt for danger. Leave big empty areas. Use dark foreground shapes as frames.

**Lettering.** Sounds sit in the world, tilted, with a dark outline and an offset second colour. Captions are flat boxes, a few words, at the edge.

**Check before showing anyone**

1. Any smooth gradient left?
2. Any blur left?
3. Does the hero stand out when the picture is thumbnail size?
4. Are the darks clean shapes, not murk?
5. Does something line up too perfectly?
6. Would you know it was a comic with the captions removed?
