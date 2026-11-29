# The World in One Day — Sunday 29 November 2026

A one-page drawn newspaper summing up Sunday 29 November 2026's world news
in a single 1024×1024 image: Spain's snap-election voting day, Iran's claim
that two more tankers struck mines off Hormuz, Taiwan's final election
count, the collapse of Israel's unity talks — plus 39 more dated stories
across 10 regions, each with a named source and a certainty tag
(CONFIRMED / OFFICIAL / REPORTED / CLAIM).

Built for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129).

## How it is made

- `build/content.py` — every story on the page, with its source and tag.
  Saturday events appear only through a Sunday development, and the card
  says what that development is.
- `build/draw.py` — draws the whole page in code (Pillow): masthead,
  numbers strip, region chips, UTC timeline, three illustrated heroes,
  eleven mid cards, a pin map, 29 briefs and the date-check box.
  Renders at 2× and downscales; output is byte-identical across runs.
- `entry.png` — the committed render (243 KB, ≤1024×1024, ≤1 MiB).
- `main.py` — the grader entry point: copies `entry.png` to the output
  directory. No network, no dependencies beyond the standard library.

## Run it

```sh
python3 main.py            # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
python3 build/draw.py out.png   # rebuild the page from the story data
```

## Licence

MIT — see `LICENSE`.
