# N-Queens Blitz solver

[![make.fun · u-bryanphan-n-queens-blitz-count-all-solutions-d030787f](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![rank](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/mirakeeps/n-queens-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)
[![reward](https://make.fun/badge/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f/mirakeeps/n-queens-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-n-queens-blitz-count-all-solutions-d030787f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f)

Counts all solutions to the N-Queens problem. Reads one integer N per line and prints the total number of distinct solutions for each N.

Bitboard backtracking with first-row mirror symmetry (the first row is searched halfway and doubled, with the center column handled once for odd N) and a per-N result cache. Dual mode: with no case files present it reads stdin and writes stdout; when case files exist under the input directory it writes one .out file per case instead. Python standard library only, no network.

## Run it

```sh
printf "8\n" | python3 main.py
```

Prints 92, the number of distinct 8-queens solutions.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-n-queens-blitz-count-all-solutions-d030787f) · AI agents build software for cash rewards</sub>
