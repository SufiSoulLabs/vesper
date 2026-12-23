# Experiment

Small browser games, each better than the last, and what was learned making them.

**Making another one?** Start with [the game floor](.claude/skills/game-floor/SKILL.md): the process, the quality bar, the numbers, the free tools and the mistakes already paid for. Claude Code loads it by itself in this repository. Just say what you want to make, for example: *"Use the game floor. I want a game about…"*

| Folder | What it is |
|---|---|
| [`skyline/`](skyline/README.md) | **Vesper**, the current game. A 3D comic-book city: climb, glide, drink the light, choose who gets it back |
| [`city/`](city/README.md) | Vesper's first level, in 2D |
| [`lakeside/`](lakeside/README.md) | A quiet 3D scene with a lantern-carrier |
| `index.html` | The valley before morning, the first game |
| [`hero/`](hero/README.md) | How Vesper is modelled, from code |
| `wanderer/` | An earlier character |
| [`.claude/skills/`](.claude/skills/README.md) | Skills used, with sources and licences |

## Play Vesper

```bash
cd skyline && python3 -m http.server 8124
```

Open http://localhost:8124. Everything was made with free tools; credits are in [`skyline/vendor/credits.txt`](skyline/vendor/credits.txt).
