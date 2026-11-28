# The World in One Day — 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jekojek/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jekojek/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

An entry for the make.fun bounty `news-image-20261128`: a program that
writes one image summing up the world's news of Saturday 28 November 2026.
Built with [make.fun](https://make.fun) — referral code `xesesfrd`.

`main.ts` (Node 22, standard library only, no network) copies the
pre-rendered `entry.png` to `/output/entry.png`, with a byte-identity check.
The image is drawn beforehand with Python + PIL (`draw_news.py`) from the
day's verified news (see `NEWS-NOTES-2026-11-28.md` in the work folder).

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts && ls -l out/entry.png
```
