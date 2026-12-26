# Book of fighting styles

272 real styles, 1,547 moves by name, each with what it is in plain words. Read it as a page: `index.html`. For a program: `book.json`, one style on a line.

| File | What |
|---|---|
| `1.txt` `2.txt` `3.txt` | the book itself, written by hand: `style\|place\|kind Name/other spelling: what it is;...` |
| `sources.txt` | the Wikipedia pages each style is checked against |
| `fetch.py OUTDIR` | gets those pages, forty in one request |
| `check.py OUTDIR -v` | is each name on a page of its style? Lists what is not. Writes `styles-book.json`, with the exact revision of each page |
| `page.py` | writes `book.json` and `index.html` from `page.html` |

**How sure is it?** 97% of the names stand on a page of their own style. 60 were read in their sentence: about 54 really said that the style uses the move, the rest were the word in another meaning. 41 are marked *not checked*: well known, name not found. The explanations are our own words from general knowledge, not read by anybody who practises the styles. About 50 styles have only two or three moves, because little is written about them.

**Left out:** nine styles with fewer than two moves we could check (among them musangwe, donga and Bajan stick-licking); archery and riding; characters such as `golem` or `coward`, which are in the model's list but are not styles.

**Not in here:** the movement itself. No move is linked to a recording yet.
