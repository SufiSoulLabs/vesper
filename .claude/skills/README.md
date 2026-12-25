# Skills for the game

What the trust labels mean is in `../../library/README.md`. Copied from public projects. Each folder keeps its own licence. The character pipeline's scripts have been run to make Vesper; most of the others have not.

| Skill | Used for | Source | Licence | Trust |
|---|---|---|---|---|
| **game-floor** | **Start here.** Everything learned so far, as the starting standard for the next game | made in this repository | | |
| character-animation-pipeline | Character sheet, drawn faces, 3D character shown as 2D art | github.com/miketropi/character-animation-skill at cfbc8db | MIT | **Proven**: its rig code builds Vesper |
| character-animation | Timing, weight and acting | github.com/SaifMHAlrefay/character-animation at e39b703 | MIT | **Read**: general advice on timing and weight |
| blender-core, -character-rigging, -animation, -stylized-npr, -sculpting, -facial-shapekeys | Making and posing the character | github.com/EL4CTEO/blender-skills at 04fbfe6 | MIT | **Barely used**: we drove Blender from Python directly. The first to remove |
| create-game-assets, game-feel, web-game-playtest | Art direction, feel and testing | github.com/gamedev-skills/awesome-gamedev-agent-skills at 2edd54a | Apache-2.0 | **Proven**: approving the hero at real size, freezes and shake on a hit, and how every scene is tested |
| pixijs | The light 2D engine | npm package pixi.js 8.24.0 | MIT | **Proven** in `earlier/city/`, not in Vesper |

Changes: `charkit.py` in character-animation-pipeline takes `knee_l` and `knee_r`, so a figure can kneel. The character-animation-pipeline tests and its Star Girl example were left out, because that character belongs to its artist.

This project uses free tools only. The character-animation-pipeline skill asks for Tripo and ElevenLabs, which spend credits. Use a free, rigged model instead unless the owner agrees to pay.
