# Placard from 3026

[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/aahcoba8-maker/makefun-placard-from-3026-20261201/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/aahcoba8-maker/makefun-placard-from-3026-20261201/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

Entry for the make.fun bounty
[Placard from 3026: Explain a 2026 Household Object to Future Archaeologists](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae):
one deadpan sentence of museum wall copy from the year 3026, explaining an
ordinary 2026 household object to future archaeologists.

## The placard

> Smoke Detector, 2026: fixed to the ceiling, this disc chirped once a minute through the night to report that its own battery was dying, and its owners, rather than changing the battery, learned to sleep through it until it fell silent on its own.

**246 characters** (gate: 1–280), one sentence, one line.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (standard library only) writes the text above to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to the script directory when
the variable is unset, after checking the 1–280 character gate. The output
is byte-identical on every run.
