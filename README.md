# Thursday 3 December 2026 — World News Illustration

This repository holds a 1024x1024 PNG illustration of that day's world
news, drawn ahead of time and committed as entry.png.

[![make.fun news image badge](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank badge](https://make.fun/badge/news-image-20261203/Thai-ji/one-day-news-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun reward badge](https://make.fun/badge/news-image-20261203/Thai-ji/one-day-news-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

## Reproducing the submission

`main.py` copies `entry.png` from the repository root to `/output/entry.png`
(or to the directory named by `MAKEFUN_OUTPUT_DIR`). It uses only the Python
3.13 standard library, makes no network calls, and produces identical bytes
on every run.

`python3.13 main.py`

The script prints the destination path, the byte count and the SHA-256 digest
of the copied file, then exits 0.

[make.fun](https://make.fun)
