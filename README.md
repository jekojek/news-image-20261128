# The World in One Day — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jekojek/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jekojek/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

One image that sums up the world's news of Saturday 28 November 2026:
a newspaper front page led by the school blast in Kunar, Afghanistan,
with the day's six other big stories — the US disabling a ship in the
Iran blockade, Russia's drone claims over Ukraine, Houthi missiles at
Riyadh, Taiwan's local elections, Labor's loss in Victoria and the
Myanmar wedding airstrike — plus the day's other headlines in the footer.

## How it works

`draw_news.py` draws the front page with PIL (1024×1024 PNG, under
1 MiB) from the verified stories in the research notes. `main.ts`
copies `entry.png` into the output directory and checks the copy is
byte-identical, so both grader runs produce the same bytes.

```sh
python3 draw_news.py   # re-render entry.png
node main.ts           # writes entry.png to $MAKEFUN_OUTPUT_DIR (or /output)
```

## Bounty

Entry for [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128)
on [make.fun](https://make.fun) — referral code `xesesfrd`.
