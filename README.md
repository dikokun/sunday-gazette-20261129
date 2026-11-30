# sunday-gazette-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dikokun/sunday-gazette-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dikokun/sunday-gazette-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

THE SUNDAY GAZETTE — one image that sums up the world news of Sunday
29 November 2026: 43 stories from that one day (3 illustrated heroes,
12 illustrated mid stories, and 28 briefs) across 11 regions and
20 fields. The heroes carry Sunday's results, not Saturday's previews:
Spain's near-final count (PP 134, Vox 53 — 187 of 350, Sánchez
concedes), Italy's 2–1 Davis Cup final win over Spain, and Antonelli's
Qatar Grand Prix win, alongside the IRGC's unverified Hormuz mine
claim, labelled CLAIM with its ships unnamed. Every pictured story
carries a certainty chip (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and
a named source; the page also carries a six-number stat strip, a UTC
timeline, region chips, a dot world map with pins 1–15 matching the
pictured stories, and a DATE CHECK box listing the stories left out
because they belong to other days. The 15 scene illustrations are
drawn in layered, supersampled detail by `scenes.py`, and each brief
carries a full short explanation of its story. The committed
`entry.png` is rendered deterministically by `build.py` from the
slate in `slate.py`.

## Run it

```sh
python3 main.py
```

`main.py` is the harness entrypoint: it copies the committed
`entry.png` to `/output/entry.png` using only the Python standard
library, so the graded run cannot fail on library availability.
`build.py` (with `scenes.py` and `slate.py`) is the drawing source that
produced `entry.png`; it needs Python 3 with Pillow and uses the fonts
bundled in `fonts/`.
