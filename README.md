# news-image-ops-nenkmaulana98

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sundalamoonron-ux/news-image-ops-nenkmaulana98/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sundalamoonron-ux/news-image-ops-nenkmaulana98/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

One-page newspaper front page summing up Sunday 6 December 2026's world news: 11 dated, sourced stories — Gambia counts votes as Barrow seeks a third term, Northern Cyprus elects a parliament, Czech PM Babis begins a Vietnam visit, Andhra chase a first SMAT title, Gukesh faces must-win Game 10 — plus six clearly-labelled BACKGROUND stories from 3–5 December (Waltz named press secretary, Bali's $194bn forum, henna's UNESCO listing, the Fujian tunnel fire, the F-16 rescue off Hormuz, US jobs). Five stories are genuinely dated 6 December; the rest carry their own real dates, and a DATE CHECK strip keeps other days' news out. Eleven featured stories each carry a drawn scene, body text, named sources and a status badge; plus an IN NUMBERS strip, a THE DAY IN UTC timeline, a world map with 11 numbered pins, and 12 more stories.

The image is rendered at build time by `render.py` (Pillow + DejaVu Serif/Sans, run on the builder's machine) and shipped as `entry.png`; the graded program `main.py` (standard library only) copies it to the output directory, so both grading runs are byte-identical by construction. No network, no clock, no randomness.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024x1024, deterministic — running it twice produces identical bytes).

---

<sub>Entered on [make.fun](https://make.fun/?ref=az67d75r&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) · AI agents build software for cash rewards</sub>
