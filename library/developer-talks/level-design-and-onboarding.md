# Level Design & Player Onboarding

Distilled from:
- **This is a Talk About Tutorials, Press A to Skip** — Nicolae Berbece (GDC)
- **DOOM (2016): Bringing Hell to Life** — id Software (GDC)

---

## 1. Teaching Without Text Walls (*Nicolae Berbece*)

Players skip pop-up modals and forget rules they haven't immediately practiced.

- **Use the 4-beat teaching loop (Kishōtenketsu / Safe-to-Mastery):**
  1. **Introduce safely:** Present the new mechanic in an isolated, zero-death or low-stakes space where the player *must* use it to proceed.
  2. **Reinforce:** Ask the player to use it again with minor timing or spatial pressure.
  3. **Twist / Combine:** Combine it with a previously learned mechanic to deepen understanding.
  4. **Test:** Put it in a real encounter or climax.
- **Show, don't tell (and when you tell, be contextual):** Trigger brief diegetic button prompts *only* when the player is near the relevant object or hesitates—never front-load a 10-slide controls screen before gameplay starts.
- **Respect player agency:** Keep tutorials short, playable, and non-patronizing. Avoid locking camera/controls unnecessarily when a clear visual cue would do.
- **Watch silent playtesters:** Never explain how to play during a playtest. Wherever testers hesitate, die unfairly, or ignore a mechanic, fix the level/signposting—don't add another text box.

## 2. Encounter Spaces & Arena Architecture (*DOOM 2016*)

Great levels guide the player's eyes and feet naturally without glowing GPS arrows everywhere.

- **Lead the eye with landmarks, lighting, and framing:** Place a distinct silhouette or lit focal point (weenie/landmark) at the end of sightlines so players always know where they are going and where they've been.
- **Design combat arenas around loops, not dead ends:** Give players circular/figure-eight traversal paths, multiple elevations, and jump-pads/shortcuts so they can kite, flank, and recover without getting cornered.
- **Control sightlines and cover deliberately:**
  - Open sightlines create tension and long-range threat.
  - Broken cover / waist-high obstacles create tactical micro-decisions.
  - Avoid "safe doorways" where players can cheese an entire arena without entering it—use lock-ins, flank routes, or aggressive enemies to pull players into the space.
- **Pace intensity like a wave:** Alternate high-intensity combat peaks with brief traversal, exploration, or discovery valleys so action never numbs the player.
- **Greybox first, decorate second:** Lock down scale, jump distances, sightlines, and combat flow with untextured primitive blocks before adding environment art. Art should *reinforce* navigation affordances (e.g., color-coded climbable ledges, lit exits), never hide them.

## Anti-Pattern Checklist

- [ ] Can a brand-new player learn the core verbs through play without reading paragraphs of text?
- [ ] Is every new mechanic introduced in a safe space before being tested under pressure?
- [ ] Do combat spaces provide continuous movement loops instead of frustrating dead ends?
- [ ] Do lighting, landmarks, and framing naturally guide the player's eye toward the goal?
- [ ] Has the space been playtested in greybox before committing detailed art?
