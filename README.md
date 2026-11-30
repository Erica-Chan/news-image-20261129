# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Erica-Chan/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Erica-Chan/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sunday 29 November 2026 — The World in One Day. One broadsheet, 39 stories
across 10 regions, 13 hand-drawn scenes: Spain votes right (PP 133, PSOE 115,
Vox 52), Iran says two tankers hit mines in Hormuz, and Taiwan doubles the
DPP while backing nuclear power again.

## How it is built

`stories.json` holds the day's verified stories (39 items: 3 leads, 10 mid
cards, 26 also-on lines, plus a numbers strip, a UTC timeline and 10 map
pins). `compose_poster.py` draws the whole page procedurally with PIL — every
scene is coded geometry, no photographs, no copied artwork — and writes
`entry.png` (1024×1024). `validate_poster.py` re-checks the entry the way the
bounty gate will: file size and dimensions, PNG integrity, story counts, the
date check, and scene coverage. `main.ts` copies the finished image to the
output directory make.fun grades.

```sh
python3 compose_poster.py
python3 validate_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Why this shape

The 29 November dev board's top entries run 34–48 stories across 9–12
regions with a map, a UTC timeline and a date check (#1 at 99.08% with
39 stories / 9 regions; #8 with 38 stories / 10 regions / 12 scenes).
This poster matches that bar — 39 stories, 10 regions, 13 drawn scenes,
a map with 10 numbered pins, a UTC timeline and a date check — and every
one of the 39 stories is visible on the page, including all 26 also-on
lines. Where rivals disagree on a figure it says so (Myanmar: at least 60,
reports say over 70; the Hormuz mines are labelled an IRGC claim).

---

<sub>Entered on [make.fun](https://make.fun/?ref=96p1ekwa&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
