# Combat, Core Loops & Enemy AI

Distilled from:
- **The Illusion of Intelligence: The Integration and Level Design in Halo** — Jaime Griesemer & Chris Butcher (GDC 2002)
- **Halo's "30 Seconds of Fun" Design Philosophy** — Jaime Griesemer (Bungie)
- **Managing Complexity in the Halo 2 AI System** — Damian Isla (GDC 2005)
- **DOOM (2016): Embrace Push-Forward Combat** — id Software (GDC)
- **Less is More: Designing Awesome AI for Games** — GDC

---

## 1. The "30 Seconds of Fun" Micro-Loop (*Halo*)

Fun games are built from a tight micro-loop that stays engaging when repeated in changing contexts.

- **Build a "Golden Triangle" of complementary verbs:** In *Halo*, guns (sustained ranged pressure), grenades (area denial / flush from cover), and melee (high-risk finisher / close-range burst) each cover the weaknesses of the others. Every verb should have a distinct role and feed naturally into the next.
- **Vary the macro-context, not the rules:** Keep core player verbs consistent; create variety through enemy combinations, terrain elevation, cover geometry, and resource pressure.
- **Test the loop in a greybox room:** If 30 seconds of fighting in a plain box isn't fun, adding story, loot, or graphics won't fix it.

## 2. Perception > Complexity in Enemy AI (*Halo*, *Less is More*)

Players cannot see your AI's internal state machine—they only see animations, barks, positioning, and timing.

- **Enemies must live long enough to show their behaviors:** In *Halo* playtests, simply increasing enemy health and damage made testers rate the exact same AI as dramatically smarter—because enemies survived long enough to flank, dive, and react.
- **Telegraph intent loudly:** Add audio barks ("Flanking!", reload cues), distinct wind-up poses, and visual tells *before* an enemy executes a behavior. If an AI makes a clever decision silently, players assume it was random.
- **Design AI to be *fun to fight*, not optimal to win:** An optimal AI camps behind cover and headshots the player frame-one. A great game AI commits to readable patterns, leaves counterplay windows, and reacts dramatically to player actions (e.g., grunts fleeing when their leader dies).
- **Use attack tokens / pacing directors:** In multi-enemy encounters, cap how many enemies can attack simultaneously (typically 1–2 active attackers while others flank, taunt, or reposition) so combat stays intense yet fair.

## 3. Managing AI Complexity with Behavior Trees (*Halo 2*)

- **Separate decision-making from execution:** Use a hierarchical Behavior Tree (or clean state hierarchy) where high-level priorities (Survive > Engage > Patrol) cleanly preempt lower-level actions without spaghetti transitions.
- **Add hysteresis / commitment timers:** Prevent AI from thrashing between two states every frame (e.g., ducking in and out of cover). Once an AI commits to a behavior, hold it for a minimum duration unless a high-priority interrupt occurs.
- **Keep shared squad awareness simple:** A lightweight blackboard (last known player position, active flanker slot, grenade warning) creates convincing squad tactics without expensive multi-agent planning.

## 4. Push-Forward Combat (*DOOM 2016*)

Reward the playstyle you actually want players to adopt—don't lecture them.

- **Tie survival to aggression:** If health/ammo drops come from enemies (e.g., stagger finishers, close-range kills) rather than hiding behind cover for passive regen, players naturally play aggressively.
- **Eliminate "optimal boring play":** If the safest strategy is slow, repetitive, or passive (e.g., sniping from a doorway for 5 minutes), players *will* do it and hate your game. Make staying still dangerous (flankers, flush grenades, arena pressure) and moving rewarding.
- **Build clear enemy archetypes (chess pieces):** Every enemy should enforce a different spatial or tactical rule:
  - *Pressure/chaser* (forces movement)
  - *Area denial / artillery* (breaks up camping spots)
  - *Heavy / anchor* (commands focus and target prioritization)
  - *Fodder / resource pinata* (keeps rhythm and recovery flowing)

## Anti-Pattern Checklist

- [ ] Does every player combat verb have a clear, non-overlapping purpose?
- [ ] Do enemies visibly and audibly telegraph attacks and state changes?
- [ ] Can enemies survive long enough for players to observe their personality/behaviors?
- [ ] Is the most *effective* way to play also the most *fun* way to play?
- [ ] Are simultaneous enemy attacks throttled so players can read and counter them?
