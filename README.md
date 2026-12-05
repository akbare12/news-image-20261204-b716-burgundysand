# The World in a Day — Friday 4 December 2026

[![rank](https://make.fun/bounty/news-image-20261204/badge/rank.svg?repo=akbare12/news-image-20261204-b716-burgundysand)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/bounty/news-image-20261204/badge/reward.svg?repo=akbare12/news-image-20261204-b716-burgundysand)](https://make.fun/bounty/news-image-20261204)
[![status](https://make.fun/bounty/news-image-20261204/badge/status.svg?repo=akbare12/news-image-20261204-b716-burgundysand)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 daily news edition covering 41 verified stories from Friday
4 December 2026: three hero stories, ten main cards, and 28 ALSO items,
with a pinned map, a DATE CHECK strip separating Thursday developments
from Friday news, and a ticker of the day's key numbers. The Hormuz
three-tanker story is labelled as an unverified IRGC claim.

Burgundy-and-sand layout: dark burgundy left half with map and ALSO
column, sand right half with masthead, heroes, and checkerboard cards.

Build: `python3 gen.py` renders `entry.png` with Pillow. `main.py` is
standard-library only and copies `entry.png` to `MAKEFUN_OUTPUT_DIR`.
Every story names its sources; statuses (OFFICIAL / CLAIM / REPORTED)
are shown where they matter.
