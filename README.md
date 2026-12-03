# Late-for-Work Excuse V1

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?ref=h379tqrk)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/karmilanerila/late-for-work-excuse-v1/rank.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?ref=h379tqrk)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/karmilanerila/late-for-work-excuse-v1/reward.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?ref=h379tqrk)

Entry for the [One Line Only: The Late-for-Work Excuse Contest](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?ref=h379tqrk) on make.fun.

## The entry

`main.py` writes one line to `/output/entry.txt` (114 characters, inside the 1–120 gate):

> The lift broke down with me and the CEO's dog inside — the dog got a promotion and I got a warning for being late.

## How it works

- Pure Python 3 stdlib, no dependencies.
- Deterministic: the same exact text on every run.
- Respects `MAKEFUN_OUTPUT_DIR`; writes directly with `open("wb")` + `chmod 0644`, no temp files.
