# Vesper

Small browser games, each better than the last, and what was learned making them.

**Starting something new, a game or not?** Read [this one page](.claude/skills/game-floor/references/start.md) first: what is ready to use, and the mistakes that cost the most.

**A game?** Then [the way from an empty folder to this level](.claude/skills/game-floor/references/from-zero.md), and [the game floor](.claude/skills/game-floor/SKILL.md): the process, the quality bar, the numbers, the free tools and the mistakes already paid for. The skills, tools and movement files it relies on are stored in [the library](library/README.md), so nothing has to be searched for again. Claude Code loads the playbook by itself. Just say what you want to make, for example: *"Use the game floor. I want a game about…"*

| Folder | What it is |
|---|---|
| [`painting/`](painting/README.md) | **Vesper, the painting**, the newest game. The world is a painting, fights spread the comic. He begins as a man, cleanses nine buildings, faces nine packs of his own shadows and then Umbra, and has to let the darkness go. With each building the night moves on and people come home; at the end he becomes the evening star |
| [`skyline/`](skyline/README.md) | **Vesper**, the original game. A 3D comic-book city: climb, glide, drink the light, choose who gets it back, in a city without an end |
| [`fighters/`](fighters/README.md) | A small model, trained here, that gives any number of game fighters a style of their own. **Moved to [its own repository](https://github.com/SufiSoulLabs/fighter-model)**; this is an old copy |
| [`art/`](art/README.md) | Two quiet pieces: *One window* and *What the water kept* |
| [`library/`](library/README.md) | Skills, tools and recorded movement for the next game, with licences |
| [`hero/`](hero/README.md) | How Vesper is modelled, from code |
| [`.claude/skills/`](.claude/skills/README.md) | Skills used, with sources and licences |
| [`earlier/`](earlier/README.md) | The steps before: the first game, a lakeside scene, the first hero, Vesper in 2D, the first painted city |

## Use the game floor in another project

In Claude Code, in any folder:

```
/plugin marketplace add SufiSoulLabs/vesper
/plugin install game-floor@sufisoullabs
```

Then say what you want to make: *"Use the game floor. I want a game about…"* It brings the whole library along, about 40 MB. To fetch newer lessons later: `/plugin marketplace update sufisoullabs`, then `/plugin update game-floor@sufisoullabs`.

## Play Vesper

```bash
cd skyline && python3 -m http.server 8124
```

Open http://localhost:8124.

The painting and *What the water kept* are laid over the original game, so build them first:

```bash
bash painting/build.sh /tmp/painting && cd /tmp/painting && python3 -m http.server 8171
```

Because they borrow from it, `skyline/` is kept as it is. New work goes in a folder of its own. Everything was made with free tools; credits are in [`skyline/vendor/credits.txt`](skyline/vendor/credits.txt).
