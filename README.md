# make-fun-news-image-20261205 — v1

[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/DullVentura/make-fun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/DullVentura/make-fun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

## What this is

One 1024×1024 image summing up world news on Saturday, 5 December 2026:
12 illustrated stories from 12 regions, plus an ALSO TODAY strip with
6 more items — all in a single front page that can be read at a glance,
including at ~300px wide.

The lead stories are Bitcoin's crash to $42,832 — its lowest since
February 2024, down 16.5% in a day — and a truck fire in a Fujian
highway tunnel that killed 26 people. The rest: fighters kill five and
seize 30 hostages at Pakistan's Reko Diq mine, a US F-16 crashes near
the Strait of Hormuz and its pilot is rescued, ex-Trump adviser John
Bolton is jailed for six months, Rubio tells NATO Russia is not
serious about peace, Haitian and Salvadoran forces secure a base near
Port-au-Prince, a bid to oust Netanyahu clears hurdles, a US-led force
is set to enter Gaza, leaflets fall over Havana, the Nobel Peace Prize
committee head is denied a second term, and UN shipping talks end with
no carbon deal.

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

## Notes

- Python 3.13, standard library only — no outside dependencies.
- No network: every check runs locally against the file.
- Deterministic: the bytes written are always identical to `art.png`.
- Same winning grid as news-image-20261204 v2 (provisional judge
  982.621): 12 illustrated stories in big panels (headlines ≥22px,
  decks ≥15px), a 6-item ALSO TODAY strip at 16px, no micro-index.
- Pinned image: `art.png`, 1024×1024, 137.229 byte, SHA-256
  `c573cd0363447ddbc86c9b69c70529d03234e5fad9d91e910817821a8df8ba8f`
  (verified byte-identical across two runs of `main.py`).
  All 12 stories are events that happened, or were first reported,
  on 5 December 2026 — stories from earlier days (Kyiv Oasis mall
  3 Dec, Greenland vote 1–3 Dec, Tunisia boat 4 Dec, EU €1.8bn
  4 Dec) were deliberately left out.
