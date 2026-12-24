---
name: game-visual-polish
description: Use when building, reviewing or fixing anything a player sees in a game - an environment or room, a prop, set dressing, lighting, a VFX, a character model on screen, a cinematic, an intro or cold open, a screenshot review, or a visual bug (flicker, shimmer, z-fighting, popping, parts detaching, things looking like flat PNGs). Covers art-direction cohesion, detail density, environmental storytelling, surprise and delight, VFX quality, readability, cinematic staging and Godot 4 techniques for adding detail cheaply with procedural and 3D tools. Includes a rubric for judging a still.
---

# Game visual polish: the operating manual

Distilled from art-direction talks and interviews (Hyper Light Drifter, Hades, Cyberpunk: Edgerunners, Diablo III, Firewatch, Dead Cells), the League of Legends VFX style guide, the GDC talk "What Happened Here?", The Level Design Book, the Godot 4 docs, and film editing grammar. The chapters in `references/` hold the depth. This file is the part you run every time.

**Use it like this:**
1. **Before building** a room, prop, effect or shot, read §1 (laws) and the section for that job.
2. **Before calling anything done,** take a still at the real game camera and score it with **§10, the rubric**. Look at the image yourself. Never report "looks good" from code alone.
3. **For any visual bug,** start at **§8, the diagnosis table**, then open `references/06-visual-bugs-flicker.md`.
4. **For cinematics, intros and close-ups,** run **§9** before and after. Close cameras expose everything the game camera hid.

---

## 1. The laws

### Cohesion
1. **One hand made this.** Every asset must look like it came from the same artist on the same day: the same palette, line weight, shape language, material set, lighting logic and level of detail. Mixed fidelity, such as a detailed model next to a flat box or a painted portrait next to a procedural cube, is the fastest way to look cheap.
2. **Style is a list of rules, written down.** Keep a one-page art bible covering palette by area, value structure, shape language, line rules, what glows, texel density and scale references. Judge every new asset against it. "It looks cool on its own" is not the test.
3. **Colour is assigned, not chosen per asset.** Each area gets a dominant hue, a secondary hue and one accent. Hades picks each region's palette from its story tone before any asset is drawn. Diablo III tied colour schemes to story events. Saturated accents are rationed. If everything is neon, nothing is.
4. **Value before colour.** Check every scene in greyscale first. If the player, the enemies and the danger don't read in greyscale, colour won't save them.

### Detail
5. **Detail is a hierarchy, not a quantity.** Primary forms read at thumbnail size. Secondary forms break up the primaries. Tertiary detail rewards a close look. A scene with only primaries looks like a blockout. A scene with only tertiary detail looks like noise.
6. **Busy edges, calm centre.** The arena floor where combat happens stays low-contrast and low-frequency. Density, height, story and light pile up at the edges, in the corners and on the walls. Diablo III dimmed and stylised its backgrounds so they never competed with the action.
7. **Clusters, not sprinkles.** Props sit in groups with a big piece, a medium piece and small pieces, usually against a wall or a corner and asymmetrical. Evenly spaced single props look procedural, because they are.
8. **Repetition is visible.** The same hero prop in two different areas reads as a template. A signature prop belongs to one place. Reuse only tertiary and secondary pieces, and vary their scale, rotation, tint and wear.
9. **Everything sits in the world.** Contact shadows, ambient occlusion, dirt at the base, a lip, a puddle, cables running into it. Objects with no contact read as stickers, and effects flat on the floor read as PNGs. Ground every object and effect.
10. **Motion is detail.** One moving thing (a fan, a flickering sign, steam, a crawling insect, a swaying cable) does more for "alive" than ten static props. Every frame should have some ambient motion, and none of it should compete with gameplay motion.

### Story and surprise
11. **Every space answers "what happened here?"** A room without a story is wasted (Smith and Worch). Let the player infer a sequence of events from props, damage and placement. Never explain it in text.
12. **It must be possible to miss things.** Secrets, rare events and odd details only feel like discoveries if most players won't see them all. Spread them by rarity (§5).
13. **The world reacts.** Breakables, lights that swing when hit, scorch marks that stay, bodies and stains that remain, NPCs who notice. The player leaving marks on the world is environmental storytelling they write themselves.

### Readability and effects
14. **Gameplay first, beauty second.** Supergiant calls itself design-led. Anything that hides a threat, a telegraph or the player is wrong, however pretty it is.
15. **Primary shape first.** Every VFX has one shape that reads at a glance (its radius, direction or danger zone). Secondary elements dress it and must not compete with it (Riot).
16. **Anticipation, impact, dissipation.** Lead the eye before the hit, overload it on the hit, then get out of the way. If an effect feels long, it is far too long.
17. **Scale of importance.** A basic attack must look smaller than a special, and a special smaller than a super. Spend value range, glow and size in proportion to power.

### Craft and bugs
18. **Close cameras expose everything.** A model, shader or outline tuned for a far isometric camera will break at 2 m. Every close-up asset needs its own pass: the inside of hats, the tops of heads, hands touching props, outline widths, the backs of buildings.
19. **No cards in 3D.** A flat textured plane standing in for a building, crowd or object always reads as a cut-out once the camera moves or looks from an angle. Use real depth (insets, overhangs, roofs, layered silhouettes) or keep cards so far away that parallax never reveals them.
20. **Flicker is a bug until proven intended.** Players can't tell deliberate strobe from z-fighting. Intended flicker must be slow, rare, motivated by a source (a broken sign), and never cover a whole screen.

---

## 2. Cohesion checklist (run on every new asset or room)

Answer each in writing. One "no" means it isn't finished.
- [ ] **Palette:** uses only the area's dominant, secondary and accent colours, plus neutrals. Accents cover under 10% of the frame.
- [ ] **Value:** in greyscale, the asset sits in the value band its role allows (walls mid-dark, floor darker or lighter than actors, actors highest contrast).
- [ ] **Shape language:** matches the area's shapes (for example, angular and sharp for hostile tech, rounded for organic, long horizontals for calm). Its silhouette reads at the game camera.
- [ ] **Line:** the outline and ink width matches its neighbours at the game camera, and holds at the cinematic camera if it appears in a close shot.
- [ ] **Material set:** uses the shared material library (painted metal, bare steel, concrete, wood, glass, emissive). No one-off material.
- [ ] **Texel and detail density:** the same pixels per metre as the rest of the scene. No razor-sharp asset next to a blurry one.
- [ ] **Scale:** checked against the player model, a door and a crate.
- [ ] **Lighting logic:** every glow has a source, every light has a fixture, and light colour follows the area key.
- [ ] **Wear and story:** at least one sign of use (scuffs, stains, repairs, stickers, rust at the base).
- [ ] **Grounding:** a contact shadow or AO, a base, or dirt where it meets the floor.
- [ ] **Uniqueness:** if it's a hero prop, it appears in this area only.
- [ ] **Reference check:** set beside a reference frame (HLD, Hades, Edgerunners), does it look like it belongs in the same game?

---

## 3. The detail-density method

Work in passes, from big to small. Check the thumbnail after each pass.

**Pass 1, primary (massing):** the floor shape, the walls, the height changes, the one **landmark** and the void or edge. At a 160 px thumbnail you should be able to tell this room from every other room in the run. If you can't, add a landmark and change the massing, not the props.

**Pass 2, secondary (breakup):**
- **Wall rhythm:** pilasters, pipes, panels, doors, windows and signs, with the rhythm broken once on purpose (one collapsed column draws the eye).
- **Floor:** material zones (a grate over a pit, a worn path, a painted line, a drain).
- **Clusters:** three to six prop clusters along the edges (big, medium and small, against the walls).
- **Verticals:** things that rise (lamp posts, cables overhead, hanging signs, pipes) so the camera sees layers.
- **Foreground:** one or two dark silhouettes along the bottom edge of the frame (railings, chains, a pipe, a cable). Hades frames its arenas this way; it gives depth for free.

**Pass 3, tertiary (reward):**
- decals: grime, scorch, leaks, stencils, footprints, graffiti, posters, tape, cracks;
- small scatter: bolts, cans, paper, cables, glass, puddles, moss or rust;
- **wear concentrated where hands and feet go:** door edges, step noses, handrails, the base of walls.

**Pass 4, motion and light:** two to five ambient movers per room (steam, fans, a flickering sign, drips, crawling vermin, a swinging lamp, drifting dust in light shafts, a screen loop), plus light pools with sources, a rim or key from the area's hue, and fog depth.

**Pass 5, story and surprise:** one vignette (§4) and one rare detail (§5).

**Budgets per combat room (a starting point; tune by screenshot):**
| Layer | Count | Where |
|---|---|---|
| Landmark | 1, unique to the set | back wall or a corner, always in frame |
| Hero props | 2-4 | edges, story vignettes |
| Secondary clusters | 4-8 | edges and corners, never in lanes |
| Tertiary scatter and decals | 30-150 instances (MultiMesh) | edges heavy, centre light |
| Ambient movers | 2-5 | edges and background |
| Foreground framers | 1-3 | bottom edge of frame |

**The 70/20/10 frame:** about 70% of the frame calm (floor and big planes), 20% medium detail, 10% high-contrast focus (the player, enemies, telegraphs, the landmark). Squint at the still. Whatever pops first should be the player or a threat.

**Variety without new assets:** recolour by area palette, change scale ±20%, rotate, combine two kits, add damage states (intact, broken, burnt), add or remove wear, swap the emissive pattern, change the cluster recipe. A kit of 15 pieces with 4 states and 3 tints covers a lot of rooms.

---

## 4. The environmental storytelling recipe

1. **Pick the event.** One sentence in the past tense: "A courier was jumped here and her cargo split open." It must connect to the game's premise. An anonymous story ("some boxes fell") wastes the chance (Smith and Worch).
2. **Stage before, during and after.** Show the normal state (the stall as it was), the moment (the overturned cart, scorch marks fanning from one point), and the aftermath (scavenged gaps, footprints leading away, a body or a dropped item).
3. **Use juxtaposition.** Two things that shouldn't be together tell the story: a child's toy in a weapons cache, a dinner table set in a bombed room, a sponsor's banner over a mass grave.
4. **Lead with one prop.** One prop can transform a scene. Light it, put it on a sightline, and keep the rest supporting.
5. **Leave a gap.** Don't show the cause. Let the player close the gap between the clues.
6. **Accumulate.** Echo the story across rooms (the same courier's crates appear three rooms later, opened) so meaning builds over a run.
7. **Let the player write some.** Persistent scorches, bodies, broken props and blood trails from their fights.

**Vignette kit (cheap and procedural):** an overturned object, a spill decal, a trail decal leading out of frame, one lit prop, one personal item (a photo, a hat, a toy, a mug), one sign or graffiti line, and one sound loop. Ten of these, recombined and recoloured, give each run new little stories.

---

## 5. Surprise and delight: a rarity schedule

Plan surprises by how often they appear. Most players should see the common ones and almost nobody should see all the rare ones.
| Tier | Rate | Examples |
|---|---|---|
| Always | every room | ambient movers, reactive props (lamps swing when hit, cans roll, screens glitch on a hit, posters flap in a dash) |
| Common | 1 in 3 rooms | a vignette, a critter that flees from the player, an NPC going about their life in the background (a cook, a worker, someone watching from a window) |
| Uncommon | 1 in 10 rooms | a background event (a ship passes overhead, a train goes by, power cuts and the emergency lights come on, a fight between two factions in the distance) |
| Rare | 1 in 50 rooms | a secret (a breakable wall, an inert cache, a hidden room), a visual joke, a cameo |
| Legendary | about once in 20 runs | a full set piece variant (a room that's flooded, upside down, on fire, or under a different light key), an Easter egg |

**Rules:**
- Surprises must fit the world's premise. A random joke breaks tone.
- They never hide threats or cost the player a hit.
- They pay off attention: the player who looks gets something (lore, a resource, a laugh).
- Log them in analytics so you know which ones players actually see.

---

## 6. VFX rules

- **Shape:** one primary shape that tells the gameplay fact (radius, direction, length). Secondary shapes add theme. Mix hard and soft edges. Don't stack contradictory shapes.
- **Timing:** anticipation, then a 1-3 frame peak at maximum value and size, then fast dissipation (most of the effect's life is fading, and the core is gone in under 0.3 s for a hit). Front-load the power and avoid linear fades.
- **Value and colour:** the hot core is near white, the body is the owner's hue, and the edges shift in hue as they cool (yellow to orange to red to dark, or white to cyan to blue to violet). Keep one dominant colour and one secondary. Saturation and value are the attention budget, so spend them on the effects that matter.
- **Ownership colour:** player effects, enemy effects and neutral hazards each own a hue family, and never share it. Enemy danger must read differently from player power at a glance.
- **Ground it:** a floor effect needs at least two of: a light that lights the floor and the actors, a decal or scorch that stays a moment, debris that falls and lands, dust kicked up at the edges, distortion, or a bright rim where it meets geometry. A flat additive circle alone reads as a PNG.
- **Upgrades must change the effect:** a new colour alone is not an upgrade. Change shape, count, trail, impact or after-effect.
- **Edgerunners and Trigger vocabulary:** graphic, flat shapes in pure accent colours; frames of solid colour or inverted colour on the biggest hits; stepped, held frames instead of smooth interpolation; afterimage trails in shifting hues; hard speed lines; chunky geometric sparks. Use them for peaks only.
- **HLD vocabulary:** crisp pixel-shaped bursts, square particles, limited palettes per effect, bright magenta and cyan against dark teal, and strong negative space around the hit.

---

## 7. Readability and colour hierarchy (top-down and isometric)

Order of visual priority, highest first:
1. **Telegraphs and danger** (enemy attack zones, projectiles): highest contrast and a hue the environment never uses.
2. **The player:** a unique rim or outline colour that nothing else uses, readable on every floor.
3. **Enemies:** silhouettes that are distinct by role, with a value contrast against the floor.
4. **Pickups and interactables:** saturated, animated (a bob or pulse), with a small light.
5. **The landmark and the room's exits.**
6. **Mid-ground props.**
7. **Floor and walls:** the calmest, with a limited value range.

**Tests:**
- **Squint or blur:** the order above must survive.
- **Greyscale:** the player and threats still separate from the floor.
- **Busy floor test:** drop the enemy roster onto every floor material. If any enemy vanishes on any floor, fix the floor, not the enemy.
- **Colour reservation:** list the hues reserved for gameplay (danger, the player, pickups) and keep them out of environment emissives. Neon environments are the most common way this rule gets broken.

---

## 8. Flicker and visual-bug diagnosis table

Look at what it does, then where. The full guide with Godot fixes is `references/06-visual-bugs-flicker.md`.
| Symptom | Likely cause | First check | Fix (Godot 4) |
|---|---|---|---|
| Two surfaces fight in stripes and patches, worse far away | Z-fighting (coplanar or nearly coplanar faces) | Toggle one mesh off; check y offsets under 0.01 m on decals and floor overlays | Move apart (more at distance), use a Decal node instead of a plane, raise the camera's `near`, lower `far` |
| A transparent thing pops in front of or behind another as the camera moves | Transparency sorting by node origin | Are both transparent? Are their origins far from their visual centres? | `render_priority`, `sorting_offset`, split the mesh, alpha scissor or hash instead of blend, depth pre-pass |
| Fine patterns crawl, sparkle or moire as the camera moves | Texture aliasing: no mipmaps, nearest filtering on a minified texture, high-frequency procedural textures | Is the texture on screen smaller than its texel size? `ImageTexture.create_from_image` without `generate_mipmaps()`? | Generate mipmaps, use `TEXTURE_FILTER_*_WITH_MIPMAPS`, lower the pattern frequency at distance, add TAA |
| Shadow edges swim or shimmer as the camera moves | Directional shadow texels move with the camera; hard filter | `soft_shadow_filter_quality`, shadow size, max distance | Shorter `directional_shadow_max_distance`, a softer filter, blur, TAA; for a fixed iso camera, tighten the splits |
| Speckled dark acne on lit surfaces | Shadow bias too low | Does it change with `shadow_normal_bias`? | Raise normal bias first, then bias |
| Shadows float off objects | Bias too high (peter-panning) | Lower the bias | Lower bias, thicken thin geometry |
| Things vanish and reappear at a distance | LOD or visibility range popping, culling | `visibility_range_*`, `lod_bias` | Margins with hysteresis, fade mode, or dithered crossfades |
| Ghost trails behind moving things | TAA or volumetric fog temporal reprojection | Toggle TAA; set fog `temporal_reprojection` | Lower reprojection, set fog energy 0 on fast lights, avoid TAA on particles |
| A whole pixel-art scene crawls when the camera moves | Low-res render with a sub-pixel camera | Is the camera snapped to the texel grid? | Snap an orthographic camera to the grid and offset the upscaled image by the remainder |
| An outline or second silhouette is offset from its model in close-ups | A hull shader with pushes or widths tuned for one camera | Does it change with camera distance or FOV? | Scale hull push and width by view depth, or switch hulls off and use a post outline in cinematics |
| Something blinks on and off at a steady rate | Intended strobe (emission flicker, a blinking sign) | grep for `flicker`, `sin(TIME` and step functions | Slow it, desync it, limit it to one source, never the whole screen |
| An animation jumps once an hour | TIME rollover breaks `sin(TIME*k)` loops | `rendering/limits/time/time_rollover_secs` | Use loop periods that divide the rollover, or drive by script |
| Banding in dark gradients and fog | 8-bit output | Use debanding | `rendering/anti_aliasing/quality/use_debanding`, add noise |
| Parts of a model detach, float or vanish (a hat, a head, a weapon) | Attachment to the wrong bone or space, a part mask hiding more than the part, a missing mesh under an accessory | Freeze a frame and orbit the camera in the editor | Model what's under every removable accessory, attach to the right bone, check masks at a close camera |

**Method:** reproduce it in a still pair (frame N and N+1), toggle suspects one at a time, and fix the cause rather than masking it with blur. Write a scenario that renders the fixed frame.

---

## 9. Cinematic staging checklist

**Before blocking:**
- [ ] One sentence per shot: what the viewer must learn or feel from it. If two shots say the same thing, cut one.
- [ ] The story is clear with the sound off and no captions (watch the film as stills). If a caption is doing the work, the image has failed.
- [ ] A cold open starts in motion, on a specific detail or a character, not a wide establishing shot that holds. Establish after the hook.

**Composition:**
- [ ] Each frame has one subject, placed on a third or framed by architecture, with clear foreground, midground and background layers.
- [ ] Depth cues: foreground silhouettes, atmospheric fog falloff, light falloff, and overlap.
- [ ] Lens: wide (24-35 mm equivalent) for scale and space, longer (50-85 mm) for faces and isolation. Don't change FOV without a reason.
- [ ] Camera moves are motivated (following an action, revealing, pushing in on a realisation). Slow pushes for tension, a held frame for weight.

**Continuity and cutting:**
- [ ] 180-degree rule: keep the camera on one side of the line of action between characters, or cross it on screen with a move.
- [ ] 30-degree rule: consecutive shots of the same subject change angle by at least 30 degrees or change size clearly. Otherwise it's a jump cut.
- [ ] Eyelines match across cuts. Screen direction matches (a ship exits frame right, so it enters the next shot from the left).
- [ ] Cut on action (start the move in shot A and finish it in shot B). Hold shots long enough to read: about 2 s minimum for a simple image, longer for text or a complex reveal.

**Models and acting (what breaks at close range):**
- [ ] Orbit every model in the shot from the shot's camera. Look for holes, open tops of heads, back faces, interpenetration, floating feet, hands that don't touch what they hold, and outlines offset from the body.
- [ ] Remove an accessory (a hat, a helmet, a mask) only if the geometry under it exists and is textured. Otherwise keep it on or cut away during the removal.
- [ ] Props held in hands are parented to the hand bone, with a hand pose that grips. No world-space tweening of a held object toward a body part.
- [ ] Mirrors and reflections: either a real mirrored copy (scale -1 on one axis, with the animation mirrored) or avoid mirrors.
- [ ] Characters breathe, blink, shift weight and turn their heads before their bodies. Nothing stands perfectly still in a close shot.
- [ ] Anticipation before every big action, and settling after.
- [ ] Silhouette: each pose reads in solid black.

**Environments in cinematics:**
- [ ] No flat cards where the camera can see parallax. Buildings need depth: inset windows, ledges, roof clutter, signs that stick out, lit interiors, uneven roofline silhouettes.
- [ ] Crowds: 3D instanced bodies with a few animation offsets, or keep them in deep shadow as silhouettes with motion (heads bob, arms wave, lights sweep over them).
- [ ] Hero light per shot (key, rim and a practical in frame), and a fog falloff that separates layers.
- [ ] Every surface the camera gets close to has tertiary detail. The game camera's detail budget is not enough for a cinematic.

**After:** review as a contact sheet of every shot at 25%, 50% and 75%, then as video at real speed. Check sound sync on cuts.

---

## 10. Judge a still: the rubric

Use this on any screenshot, including your own. Look at the image. Score each line from 0 to 3, write one sentence of evidence per line, and name the single biggest fix.

| # | Criterion | 0 | 3 |
|---|---|---|---|
| 1 | **Focus:** what the eye hits first | noise or the wrong thing | the player or threat, then the landmark |
| 2 | **Value structure (squint)** | a flat or muddy mid-grey soup | clear light and dark masses, actors separated |
| 3 | **Palette cohesion** | random hues, every neon at once | dominant, secondary and accent, with rationed accents |
| 4 | **Shape language and silhouette** | boxes and blobs, unreadable shapes | a consistent family, readable silhouettes |
| 5 | **Detail hierarchy** | blockout or uniform noise | primary, secondary and tertiary all present, calm centre |
| 6 | **Grounding** | stickers and floating objects | contact shadows, bases, wear, effects lit into the world |
| 7 | **Depth and layers** | flat, one plane | foreground framers, midground, background, fog |
| 8 | **Story** | nothing has happened here | one or more readable vignettes |
| 9 | **Life** (needs a pair of frames or video) | static | ambient movers and reactive props |
| 10 | **Uniqueness** | could be any room in the game | identifiable at a thumbnail |
| 11 | **Craft and bugs** | holes, z-fighting, card buildings, broken models, clipped text | clean |
| 12 | **Reference match** | wouldn't sit beside the references | could sit in the target games' trailers |

**Reading the score (out of 36):** under 18 is not shippable. 18-26 is a solid base that needs one more pass. 27 or more is in good shape. Always report the lowest three lines and their fixes, not the total alone.

**Quick tests to run alongside:**
- **Thumbnail:** shrink to 160 px. Can you tell which area and room it is?
- **Squint and greyscale:** the priority order from §7 survives.
- **Swap test:** paste this room's landmark into another set. If nothing looks wrong, neither set has an identity.
- **"Count the stories":** name what happened here. If you can't, score line 8 as 0.
- **Close-up test** (for cinematics): crop to the subject at 200%. Look for broken geometry.

When you report back, show the still, the three lowest lines and what you'll change. Don't oversell.

---

## 11. Godot 4 techniques for cheap detail (summary; code in `references/07-godot-detail-techniques.md`)

- **Decal nodes** for grime, leaks, scorch, stencils, cracks, footprints and posters. Keep the projection short, set `normal_fade` so they don't wrap round edges, use distance fade, and add a cull mask so they skip characters. They replace z-fighting planes. Forward+ caps clustered elements at 512 by default.
- **MultiMeshInstance3D** for scatter (bolts, cans, cables, debris, crowd bodies, windows on facades). Chunk by area so culling works. Use per-instance colour and custom data for tint and wear.
- **Vertex-colour wear:** bake curvature or edge masks into vertex colour in Blender or procedurally, and use it in the shader for chipped paint, edge highlights and dirt at the base (mask by world height).
- **Trim sheets:** one texture of horizontal strips (panels, vents, pipes, rivets, hazard stripes, signage). Map strips onto procedural geometry UVs. That's huge variety from one texture.
- **World-space triplanar noise** in the base shader breaks tiling on floors and walls for free. Add a height gradient (darker at the base, AO-like) to every wall.
- **Interior mapping / parallax windows:** a fake room behind each window from a cubemap or atlas, so buildings stop reading as flat textures. Cheap and convincing at any angle.
- **Light projectors (cookies)** on SpotLight3D for gobos (window frames, fan blades, foliage, rotating signs). A rotating cookie is instant ambient motion.
- **FogVolume** with a NoiseTexture3D density for low ground mist, light shafts and depth falloff (Forward+). Thicken thin volumes to avoid flicker.
- **GPUParticles3D** for ambient motes, steam, drips, sparks and embers, with collision for landing debris and trails for streaks.
- **Animated props** in shaders: vertex-wave cables and cloth, UV-scroll screens and belts, emission blink with a desynced phase per instance.
- **Procedural geometry** with `SurfaceTool` and CSG baked to meshes: bevels, insets and overhangs. Always bevel or ink edges; a sharp untreated box reads as a placeholder.
- **Screen-space passes:** edge or ink, a colour grade per area (a LUT), vignette, and a subtle grain. Keep them shared across every scene so cinematics match gameplay.

---

## 12. The chapters

| Chapter | Open when |
|---|---|
| `references/01-art-direction-cohesion.md` | Setting or checking a look; HLD, Hades, Edgerunners, Diablo III and Firewatch lessons; writing an art bible |
| `references/02-detail-density-set-dressing.md` | Dressing a room, landmarks and wayfinding, visual noise, kits and variety |
| `references/03-storytelling-surprise-life.md` | Vignettes, "What Happened Here?", rare events, secrets, ambient life |
| `references/04-vfx-readability.md` | Building or judging any effect, colour ownership, top-down readability |
| `references/05-cinematics-intros.md` | Cold opens, intros, cutscenes, shot grammar, character close-ups |
| `references/06-visual-bugs-flicker.md` | Any flicker, shimmer, popping, detaching or "looks like a PNG" bug |
| `references/07-godot-detail-techniques.md` | Implementing detail in Godot 4: decals, MultiMesh, shaders, fog, cookies, interior mapping |
| `references/sources.md` | Where each idea came from, with URLs |

---
