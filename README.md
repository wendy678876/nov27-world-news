# Nov 27 World News — One-Day Front Page

Entry for the make.fun news-image bounty: [Make the best news image — https://make.fun/bounty/news-image-20261127](https://make.fun/bounty/news-image-20261127).

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/wendy678876/nov27-world-news/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/wendy678876/nov27-world-news/reward.svg)](https://make.fun/bounty/news-image-20261127)

![The world in one day — Friday 27 November 2026](entry.png)

A single 1024×1024 front page summing up the world news of Friday
27 November 2026. The masthead names the day; the lead story is the
world hitting back at the new US tariffs — Japan, Singapore and Brazil
protesting the levies. Four second-tier stories follow — the Houthi
strike on Saudi Arabia's Jazan refinery, Trump's "victory at hand" claim
on Iran, Nvidia halting chip shipments to four Southeast Asian nations,
and New Zealand's ruling coalition losing its parliamentary majority —
and a grid of 32 smaller tiles covers the rest of the day across every
region: the Middle East, Asia, Europe, Africa, the Americas, Oceania,
culture and sport. Tile size, colour and position show importance; every
tile carries a region colour chip, a short headline and one fact line;
every pictogram is drawn from simple PIL shapes. No generated imagery,
no stock or copyrighted art, no logos.

## How to run

Entry point: `main.ts` (Node 22, standard library only). It copies
`./entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to
`/output` when the variable is unset. The image itself is produced by
`draw.py` (Python 3 + Pillow 10.2.0, DejaVu fonts).

Install (drawing only; the copy program needs nothing):

```sh
python3 -m pip install "Pillow==10.2.0"
```

Re-draw the image:

```sh
python3 draw.py
```

Run the entry program:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Or use the one-line wrapper (same effect, `MAKEFUN_OUTPUT_DIR` respected):

```sh
./run.sh
```

## Program summary

- `draw.py` — the whole image, drawn in code. It defines the paper-style
  palette (off-white paper, dark ink, one red accent for the lead), the
  region colour map (Americas blue, Europe violet, Middle East amber,
  Africa green, Asia pink, Oceania cyan, Culture slate, World stone), a
  small library of geometric pictograms (bars, flame, rocket, chart,
  jet, ship, satellite, gavel, scales, train, percent, target, quake,
  guitar, film, crown, ball, house, drone, wheat, storm, boat, globe,
  flag, people, exit, mine, pick, smoke), a word-wrap helper, and the
  layout: masthead band, full-width red lead tile, four medium tier-2
  tiles, an 8×4 grid of small tier-3 tiles, and a region legend strip.
  It writes `entry.png` only; the PNG encoding is deterministic, so
  repeated runs are byte-identical.
- `main.ts` — written for this entry: copies `./entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output`), with a clear error if
  the image is missing and a log line reporting the copied size.
- `run.sh` — one line, `node main.ts`, so the entry can be run directly.
- `entry.png` — the finished front page, 1024×1024, under 1 MiB.
- `.makefun/owner.json` — the entry wallet for the submission.
- `LICENSE` — MIT.

## Transcript log

What was done, in order (27 November 2026, all times local):

1. Researched the day's news across major outlets (Reuters, SCMP,
   Al Jazeera, Gulf News, NHK, ECNS, Qatar Tribune, UEFA, The Hindu):
   37 verified stories (1 lead, 4 tier-2, 32 tier-3), none invented.
   The kit's `RULES.txt` was not read.
2. Reused the proven 26 November layout (draw.py pictograms and grid)
   with a new masthead ("FRIDAY 27 NOVEMBER 2026") and new stories.
3. Wrote a fresh `main.ts` for this entry (own code, not the kit
   starter): copies `./entry.png` to the output directory, errors
   clearly if the image is missing, logs the copied byte size.
4. Rendered the image and read it back visually; fixed any clipped
   headline or fact line before committing.
5. Verified: `node main.ts` run twice into two different output
   directories produces byte-identical files; `entry.png` is exactly
   1024×1024 and under 1 MiB.
6. Committed everything to the `main` branch. Nothing was pushed
   and nothing was submitted from here.

## License

MIT — see `LICENSE`.
