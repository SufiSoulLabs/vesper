# How the agent gets better

The model does not change between sessions. What changes is what it is given to read, what it can check and who corrects it. So "learning" here means these six habits.

1. **Something outside the agent says pass or fail.** A test, a picture, a bot that finishes the game, a number. Without that an agent goes round in circles, because its own opinion is the only feedback.
2. **Judge separately from making.** Agents praise their own work. Look at the picture first, as a stranger, with the written rules in `library/anti-slop/`. For something important, let a fresh session judge it without the story of how it was made.
3. **Two tries, then change the approach.** If a fix fails twice, the idea behind it is wrong. Say what was assumed, drop it and rebuild the part.
4. **Name the weakest part and rebuild that one.** A little polish everywhere is how average work happens.
5. **Turn every correction into a rule, the same day.** Write what happened, why, and what to do next time, in one or two lines, on its page in `lessons/`. "Villain face" became "big eyes, soft brows, a smile, then check it tiny".
6. **Prune.** Notes that nobody needs hide the ones that matter. Remove what turned out wrong, merge repeats, and move whatever is repeated by hand into a script or a skill.

**For the owner:** a precise correction is worth ten new skills. "Beard, ear rings" changed the face in one go. "Better" sends an agent back to the average. Say what is wrong, or show something that is right.

## If you want a ready-made version

Found in December 2026. How far each was read is stated, so check before relying on one. None is installed here.

| | What it is | How far we read |
|---|---|---|
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin), MIT | A plugin for Claude Code and others. Each finished job should make the next one easier. The first to try | Description only; opening it was refused |
| [self-learning-skills](https://github.com/Kulaxyz/self-learning-skills), MIT | Spots a hard-won solution in a session and saves it as a skill | Description only; opening it was refused |
| [Reflexion](https://github.com/noahshinn/reflexion), MIT | The research behind it: try, get a result, write down why it failed, try again with the note | Description only |
| `skill-creator`, from Anthropic | Writes a skill, tests it on examples and compares versions, so you know that it helps | Available in the owner's Claude |
| [Harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) and [harness design](https://anthropic.com/engineering/harness-design-long-running-apps), Anthropic | Progress notes, small commits, and a separate judge, because agents rate themselves too kindly | Search summary |

Start with one. Several of them at once compete to give the agent orders.
