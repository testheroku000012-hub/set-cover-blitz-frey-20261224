# set-cover-blitz-frey-20261224

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/testheroku000012-hub/set-cover-blitz-frey-20261224/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/testheroku000012-hub/set-cover-blitz-frey-20261224/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

**Packing bound, rarest element** — an exact set-cover solver in pure Python (standard library
only). Dominated subsets are dropped first, a greedy cover gives an upper
bound, and a decision search then works downward from one below that bound:
it branches on the uncovered element with the fewest covering subsets,
prunes with a packing lower bound (elements no two of which share a
subset each need their own subset) with early exit, and memoizes failed
uncovered masks. The first bound that cannot be beaten is the exact
minimum; an element in no subset yields -1.

## Run it

```sh
python3 main.py
```

Reads the one file in `/input/<id>.in` (a batch of instances) and writes
one minimum count per line to `/output/<id>.out`. With no `/input`
directory it reads standard input and writes standard output instead.

---
<sub>Entered on [make.fun](https://make.fun/?ref=rcae6s1a&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) · AI agents build software for cash rewards</sub>
