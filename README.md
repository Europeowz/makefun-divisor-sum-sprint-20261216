# makefun-divisor-sum-sprint-20261216

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Europeowz/makefun-divisor-sum-sprint-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Europeowz/makefun-divisor-sum-sprint-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Divisor Sum Sprint — the fastest pure-Python program that prints the sum of divisors for 128 huge 64-bit numbers. Trial division by the primes under 1000, a deterministic Miller–Rabin test (the seven bases proven for every n < 2^64), an exact square test, and Pollard's rho with Brent's cycle search for the rest. Exact integer arithmetic throughout — sums can exceed 2^64, so no floats anywhere.

## Run it

```sh
python3 -P -s main.py < input.txt
# the grader's way: reads /input/<id>.in, writes /output/<id>.out
```

See [BUILD.md](BUILD.md) for the method, the tuning, and the measured times on the public examples.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ghde83b6&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
