# Grandpa's Funniest One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/Qolbyadha14/grandpa-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/Qolbyadha14/grandpa-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

Entry for the make.fun bounty
[Grandpa's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db):
one text a grandpa would send the family, at most 200 characters.

Banned from the ladder, he hung the Christmas lights with a broom
and 43 years of confidence. One bulb won't light. He respects it:
they are both retired and mostly decorative now. The line is 198 of
the 200 characters, with the twist saved for the final clause.

`main.py` is deterministic (no network, randomness, clock or model
call) and writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(default `/output`), checking it against the 1–200 character gate
before writing.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

MIT licensed — see [LICENSE](LICENSE).
