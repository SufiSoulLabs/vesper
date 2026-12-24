# 05. Cinematics, intros and cold opens in-engine

**Summary.** An in-engine cinematic is judged like film: every shot says one thing, cuts follow continuity rules, and the image tells the story without captions. It is also judged harder than gameplay, because the camera gets close. Most "the intro looks bad" problems are close-camera problems: models built for a far camera, flat cards that parallax gives away, shaders tuned for one distance, held props that aren't actually held, and characters that don't act.

---

## 1. Story and structure

- **One shot, one idea.** Write the sentence each shot must deliver. Cut any shot that repeats another.
- **The image must carry it.** Watch the film as a contact sheet with the sound and captions off. If you can't follow it, captions are papering over weak images.
- **Cold open:** start on something specific in motion (a hand, a face, an object, an event already happening), not a slow wide establishing shot. Give the "where" after the hook.
- **Show cause and effect on screen:** if the city is taken, show the beam lift a block with people in the windows; don't say it.
- **Escalate:** each shot bigger, closer or stranger than the last; end on the player character and a clear goal.
- **Length:** each shot about 2-5 s; complex reveals longer; the whole cold open short enough that nobody wants to skip it, and skippable anyway.
- **Explanatory images:** a diagram-like shot (a screen showing the rules, a map, a broadcast graphic) explains faster than lines of text, and fits a broadcast premise.

## 2. Composition

- One subject per frame, on a third or framed by architecture or a doorway.
- Foreground, midground, background layers in every shot. Foreground silhouettes (a railing, a shoulder, a cable) add depth.
- **Depth cues:** overlap, fog and light falloff with distance, size change, a darker or desaturated far plane.
- **Value grouping:** the subject is the highest-contrast area; the rest is grouped into a few masses.
- **Lens:** wide (24-35 mm) for spaces and scale, normal to long (50-85 mm) for people and isolation. Wide lenses close to faces distort.
- **Lighting per shot:** a key, a rim from the area's accent, and a practical (a lamp, sign or screen) in frame that motivates the light.
- **Leading lines:** the street, cables, a beam of light point at the subject.

## 3. Camera movement

- Move for a reason: follow action, reveal, or push in on a realisation.
- Slow push-ins build tension; static frames give weight; handheld drift adds documentary tension (God of War's one-shot camera aimed for intimacy and documentary feel).
- Ease every move in and out; avoid linear camera paths.
- Don't move and zoom at once without a reason.

## 4. Continuity and cutting

- **180-degree rule:** keep the camera on one side of the line of action between two subjects. Crossing it flips screen direction and confuses (a famous *Mass Effect 2* cutscene breaks it and heads appear to swap sides). Cross only with an on-screen move or a neutral shot.
- **30-degree rule:** two consecutive shots of the same subject differ by at least about 30 degrees in angle, or clearly in size; otherwise it's a jump cut.
- **Eyelines and screen direction** match across cuts: if a ship leaves frame right, it enters the next frame from the left.
- **Cut on action:** begin a move in one shot and finish it in the next.
- **Match cuts:** shape or motion matches between shots tie ideas (a round ship hatch cuts to a round arena gate).
- **Sound leads picture** by a few frames at big cuts; music phrases land on cuts.

## 5. Characters at close range (why models look "off")

**Geometry:**
- Orbit every model from the shot's camera position. Look for holes, open tops of heads, back faces, intersections, and parts that only existed as a lump for the game camera.
- **Accessories:** if a hat, helmet or mask comes off, the head under it must exist (skull, hair, ears). Generated or scanned models often fuse the accessory and the head into one surface; removing the accessory then removes the top of the head. Fix the mesh (model the crown and hair under the hat) or keep the accessory on.
- Hands: fingers must close on held objects. A floating object near a hand reads as broken.
- Feet: planted, no sliding, no floating.

**Attachments:**
- Parent held props to the hand bone (BoneAttachment3D) with a hand pose; animate the arm to carry the prop. Tweening the prop through world space toward a body part with the arm idle looks like telekinesis.
- When an accessory moves between bones (hand to head), switch parent at a moment of contact and keep its global transform.

**Shaders at close range:**
- Outline hulls and rim bands tuned in pixels or with a fixed push for a far camera can separate from the body at a close perspective camera (pushed hulls shrink toward the screen centre). Scale push and width by view depth, or use a different line setup for cinematics.
- Vertex-shader deformations (cloth flare, scaled hats) that assume the character is upright break when the character lies down or is rotated.
- Texture resolution and texel density: a 512 px texture is fine at the game camera and mush at a close-up.

**Acting (animation basics):**
- Nothing stands still in a close shot: breathing, blinks, weight shifts, small head turns.
- Eyes lead, then the head, then the body.
- Anticipation before an action, follow-through after it, overlap on cloth and hair.
- Strong poses: each key pose reads in solid black silhouette.
- Pose to pose: key poses first with few frames; add in-betweens near the keys (Dead Cells' Vasseur put interpolation only before or after keys, never evenly between).
- Mirror reflections: a mirrored copy needs negative scale on one axis and mirrored animation; a second, unmirrored copy facing the camera reads as a twin, not a reflection.

## 6. Environments in cinematics (why buildings look like PNGs)

- **Flat cards fail under parallax.** Any plane or single box face carrying a building, crowd or sign gives itself away as soon as the camera moves or angles. Give facades real depth: inset windows, sills, ledges, balconies, awnings, signs on brackets, roof clutter (tanks, antennas, AC units), lit interiors.
- **Window textures on boxes** read as wallpaper. Use interior mapping (a fake room behind each window), real inset geometry for near buildings, and varied roofline silhouettes. Avoid unlit dark faces next to emissive windows: real buildings have bounce, lit signage and edge light.
- **Everything emissive is everything flat.** If all colour comes from emission, nothing is shaded and nothing has volume. Keep emission for light sources and let the rest be lit.
- **Crowds:** instanced 3D bodies with offsets in animation, or deep-shadow silhouettes with motion (bobbing heads, waving arms, lights sweeping over them). A still black cut-out crowd reads as a backdrop.
- **Scale cues:** people, vehicles and doors near big structures.
- **Atmosphere:** fog layers, light shafts, particles (dust, rain, embers) between the camera and the subject.
- **Detail budget:** surfaces near the camera need tertiary detail (decals, wear, bolts, cables). A game-camera detail level isn't enough for a close shot.

## 7. Review method

- Render a contact sheet of every shot at 8%, 25%, 50%, 75% and 92% of its length.
- Check each frame with the still rubric (SKILL.md §10).
- Crop each character to 200% and look for broken geometry.
- Watch at real speed with sound, twice: once for story, once for errors.
- Show reviewers video, not just stills, but look at the stills yourself first.

## 8. Pitfalls
- Captions explaining what images should show.
- A sequence of wide shots with no close-ups or people.
- Shots of the same length, giving a slideshow rhythm.
- Repeating sound cues; music that doesn't match the cut points.
- Cinematic shaders and post that don't match gameplay.
- Strobing emissives (city lights flickering) read as rendering bugs.

## 9. Questions to ask
- What does each shot tell me, in one sentence, with the sound off?
- Where is the subject, and what frames it?
- Have I orbited every model in this shot from the camera?
- Which surfaces would a moving camera reveal as flat?
- Where does this shot cut, on what action, and does the next shot respect the line?
