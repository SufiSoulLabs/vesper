# Game Design Fundamentals, Systems & Prototyping

Distilled from:
- **Magic: The Gathering: 20 Years, 20 Lessons Learned** — Mark Rosewater (GDC 2016)
- **Change and Constant: Breaking Conventions with The Legend of Zelda: Breath of the Wild** — Hidemaro Fujibayashi, Satoru Takizawa, Takuhiro Dohta (GDC 2017)
- **Practical Creativity** — Raph Koster (*A Theory of Fun*, GDC)
- **One-Page Designs** — Stone Librande (GDC)

---

## 1. Timeless Design Laws (*Mark Rosewater*)

- **Fighting against human nature is a losing battle:** Don't design rules that require players to play "honorably" or avoid obvious shortcuts. Align incentives with the behavior you want.
- **Aesthetics matter—players have emotions, not just spreadsheets:** Mechanics should match the fantasy. If an ability is called "Fireball", it should *feel* explosive and fiery, not just subtract 10 HP.
- **Resonance is important:** Anchor new mechanics in familiar mental models so players intuit how they work before reading a tooltip.
- **Take advantage of "piggybacking":** Build on real-world or genre conventions (red = danger/fire, glowing = interactive, cracked wall = breakable) to save players' cognitive budget for your *unique* mechanics.
- **Restrictions breed creativity:** Unlimited freedom paralyzes players and designers alike. Tight constraints (limited inventory slots, 3-card hands, single-button mechanics) force interesting decisions.
- **Your audience is good at recognizing problems and bad at solving them:** When playtesters say "nerf X" or "add a minimap", treat their suggestion as a *symptom*—dig into what emotion or confusion caused it, then design the real fix.
- **Leave room for the player to explore:** Don't over-explain every synergy; let players discover clever combinations and feel smart.
- **If everyone likes your game, but nobody *loves* it, it will fail:** It's better to have polarizing, unforgettable strengths than to sand off every edge into blandness.
- **Understand what emotion your game is trying to evoke:** Every system, sound, and UI element should serve that target emotional experience.

## 2. Multiplicative Gameplay & Rapid Prototyping (*Breath of the Wild*)

- **Build systemic rules, not one-off scripted exceptions:** Instead of hardcoding "torch lights brazier #4", build a small set of universal interaction rules (Fire burns Wood, Electricity conducts through Metal, Wind pushes Light Objects). Systemic rules multiply player creativity exponentially.
- **Prototype in 2D / ultra-cheap sandboxes first:** Nintendo prototyped *Breath of the Wild*'s physics and chemistry interactions in an NES-style 2D top-down demo before committing 3D art and engineering. Validate systemic fun at the lowest possible production cost.
- **Question sacred cows:** List the inherited conventions of your genre, ask *why* each exists, and break the ones that get in the way of your core fantasy.

## 3. Pattern Learning & Fun (*Raph Koster — Practical Creativity*)

- **Fun is the brain mastering a pattern:** Games stay engaging while the player is actively learning, predicting, and testing a mental model.
  - Too random = noise (player can't learn).
  - Fully solved = boredom (no more pattern to master).
- **Layer complexity gradually:** Introduce a simple rule, let the player master it, then combine it with a second rule to create emergent depth without bloating the control scheme.
- **Combine existing ideas deliberately:** Originality rarely comes from thin air—it comes from colliding two well-understood mechanics or constraints and rigorously exploring the fallout.

## 4. Communicating Design with One-Page Designs (*Stone Librande*)

- **Ditch 100-page GDDs that nobody reads:** Replace walls of prose with dense, scannable **one-page visual specs** (diagrams, tables, state flows, spatial maps, annotated wireframes).
- **One page per system or level:** A single page forces ruthless prioritization—if it doesn't fit cleanly on one page, the design is probably bloated or unfocused.
- **Design docs are living tools:** Keep them concise enough that updating them takes minutes, not days.

## Anti-Pattern Checklist

- [ ] Are player incentives aligned with the intended fun playstyle (not fighting human nature)?
- [ ] Do systems interact multiplicatively instead of relying on brittle one-off scripts?
- [ ] Have we prototyped the core mechanic cheaply before investing in polish/assets?
- [ ] When reviewing playtest feedback, are we solving the *root emotion/problem* rather than blindly taking literal feature requests?
- [ ] Can the core design of a system or level be explained on a single scannable page?
