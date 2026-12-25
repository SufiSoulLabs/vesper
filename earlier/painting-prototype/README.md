# The next look: the painting, the gold and the shadows

The owner's direction for Vesper, in pictures so far. This was the prototype. The finished version is `painting/`: start there.

## The idea
- The world is a Halcyon painting that is still a comic, and so is he.
- Only action spreads the comic: it runs outward from the blow like ink in water (dots, ink, hot sky), then the painting comes back. It must stay beautiful while it does.
- Buildings only lose their light. The water still shows them lit, and shows him as he was before.
- What he takes fills him: solid gold from the feet up. Never lines. His face, neck and skin never change. Eyes and hair turn gold last, and at his peak he pulses from inside as if about to burst.
- Every enemy is a shadow of him. Umbra is the strongest one. They grow as he does.

## What made it work
- Halcyon is soft because of light, mist and few colours, not blur. Its skies are detailed paintings, kept sharp. A brush filter over the old city was refused as "vague".
- Sky first: open air, few and mostly warm lights, buildings in one family of colour taken from the sky.
- Solid gold needs the costume's own light and dark under it, or he looks like a bare statue.

## Files
`look.js` and `world.js` are a prototype on an older copy of the engine: read them for the shaders (`painted`, `mass`, `heatNow`, the gold in `heroMaterial`), do not copy them over `skyline/`. `glide.cjs` takes the pictures and holds the shadow's shader.
They need two paintings from [Halcyon](https://github.com/SufiSoulLabs/halcyon) (MIT, the owner's own), `fuji_full_base_back_clouds` as `calm.jpg` and `momiji_autumn_sky` as `heat.jpg`.

## Not known yet
Speed on a real phone (the mirror draws the scene twice), how it feels in motion, and how the water behaves where people walk: the pictures raise it to the lower roofs.
