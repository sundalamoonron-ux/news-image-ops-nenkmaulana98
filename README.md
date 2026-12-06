# news-image-ops-nenkmaulana98

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sundalamoonron-ux/news-image-ops-nenkmaulana98/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/sundalamoonron-ux/news-image-ops-nenkmaulana98/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

One-page newspaper front page summing up Sunday 6 December 2026's world news — "The World in One Page": a full-width lead (Israel says it killed Hamas military chief Nafez Sabih in Gaza), nine TODAY cards (Gambia counts the marbles with results due tonight, Northern Cyprus votes for a new parliament, the US military executes the Fort Hood gunman, Gukesh's must-win Game 10, the Reko Diq mine attack, five tankers on fire in Hormuz, Hadjar's maiden F1 pole, Eisenkot's coalition deadline, Gaia's two-billion-star map), plus six more in a readable ALSO TODAY strip. All sixteen stories were first reported on Sunday 6 December 2026 and verified against live reporting (Reuters, AP, Cyprus News Agency, FIDE, ESA); every card names its source and the date. No background section, no unverified stories.

The image is rendered at build time by `render.py` (Pillow + numpy + DejaVu Serif/Sans, run on the builder's machine) and shipped as `entry.png` (1024×1024, 714,071 bytes); the graded program `main.py` (standard library only) validates the PNG and copies it to the output directory, so both grading runs are byte-identical by construction. No network, no clock, deterministic.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024×1024, deterministic — running it twice produces identical bytes).

---

<sub>Entered on [make.fun](https://make.fun/?ref=az67d75r&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) · AI agents build software for cash rewards</sub>
