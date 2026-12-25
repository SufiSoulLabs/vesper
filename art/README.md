# Two quiet pieces

Artistic experiments that grew out of Vesper. Finished enough to look at, kept here to come back to.

## `one-window/`
At dusk he stands on still water before a house with one lit window. Press and hold, and its light crosses to him: the window goes dark, but the water keeps it lit, and it glows through a crack in his back. Tap, and he gives it back. A switch shows the same moment painted or as a comic.

    cd art/one-window && python3 -m http.server 8131

The room was modelled and lit in Blender, without a graphics card. Each kind of light (dusk, lamp, heart) is its own picture, and the page adds them together, so the lights can change while it plays without rendering again. `making/` holds the set: `run.sh` renders the layers (`pip install bpy numpy pillow` first), then `pack.py` and `ink.py` make the pictures. They write to `making/page/`; copy the pictures into `img/` from there.

## `what-the-water-kept/`
A dark city stands across still water, and he looks at it. Press and hold, and the reflection slowly fills with every lit window. Let go and it fades.

    bash art/what-the-water-kept/build.sh OUT_FOLDER
    cd OUT_FOLDER && python3 -m http.server 8132

It holds only the twelve files that differ from `skyline/`; `build.sh` adds the rest. So `skyline/` must stay as it is, or this piece and `painting/` change with it.
