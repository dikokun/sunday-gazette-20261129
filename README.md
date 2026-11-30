# sunday-gazette-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/dikokun/sunday-gazette-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/dikokun/sunday-gazette-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

THE SUNDAY GAZETTE \u2014 one image that sums up the world news of Sunday
29 November 2026: 60 stories from that one day (3 illustrated heroes,
12 illustrated mid stories, and 45 briefs) across 11 regions and
24 fields. The heroes carry Sunday's results, not Saturday's previews:
Spain's completed count (PP 132, Vox 52 \u2014 184 of 350, S\u00e1nchez
concedes, turnout 79.5%), the IRGC's unverified Hormuz mine claim,
labelled CLAIM with its ships unnamed, and Zelensky's front-line
truce offer after the war's largest counted drone night. Every
pictured story carries a certainty chip (OFFICIAL / CONFIRMED /
REPORTED / CLAIM) and a named source; the page also carries a
six-number stat strip, a UTC timeline, region chips, and a DATE
CHECK box listing the stories left out because they belong to other
days. The 15 scene illustrations are drawn in layered, supersampled
detail by `scenes.py`, and each brief carries a full short
explanation of its story. The committed `entry.png` is rendered
deterministically by `build.py` from the slate in `slate.py`.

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
