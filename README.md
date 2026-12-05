# make-fun-news-image-20261205 — v1

[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/DullVentura/make-fun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/DullVentura/make-fun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

## What this is

One 1024×1024 image summing up world news on Saturday, 5 December 2026:
12 illustrated stories from 12 regions, plus an ALSO TODAY strip with
6 more items — all in a single front page that can be read at a glance,
including at ~300px wide.

Entry for the bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

## How to run

```sh
python3 main.py
```

The program reads `art.png` in the same folder, validates it as a
1024×1024 truecolour PNG (signature, size, dimensions, bit depth,
colour type, CRC of every chunk, closing IEND chunk), checks its
SHA-256 and byte size against the pinned values inside `main.py`, then
copies the bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`
(`/output` when the variable is unset). After copying, it reads the
copy back and confirms the SHA-256 still matches. Any failed check
prints an ERROR and exits 1.

Pinned values for `art.png`:

- Dimensions: 1024×1024
- Size: 137229 bytes
- SHA-256: `c573cd0363447ddbc86c9b69c70529d03234e5fad9d91e910817821a8df8ba8f`

## Notes

- Python 3.13, standard library only — no outside dependencies.
- No network: every check runs locally against the file.
- Deterministic: the bytes written are always identical to `art.png`.
