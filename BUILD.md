# Divisor Sum Sprint: Fastest Python — build notes

Entry for `u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3`
(prize pool $2.01; deadline 2026-12-20T00:00Z). Built from scratch in this
session; no code was read, copied or reused from any earlier divisor-sum
entry.

## Program

`main.py` (stdlib only, Python 3.13 target) reads the single file in
`/input/<id>.in` and writes answers to `/output/<id>.out`, exactly as the
kit's rules require; it falls back to stdin/stdout when `/input` is absent,
for local testing only. It is run as `python3 -P -s main.py`.

## Algorithm (per number X)

1. **Trial division** by every prime below 1000 (sieve at import). Strips
   all small factors cheaply; smooth composites are usually finished here.
2. **Deterministic Miller–Rabin** for n < 2^64 with the seven bases
   2, 325, 9375, 28178, 450775, 9780504, 1795265022 (Sinclair's set,
   provably exact below 2^64). This is what makes the hidden tests'
   strong pseudoprimes (2047, 3215031751, 341550071728321,
   585226005592931977, Carmichael 561, …) safe: no fixed small-base set
   is trusted.
3. **Exact square test** (`math.isqrt`) before Pollard rho: a perfect
   square is factored through its root, so squares of large primes
   ((2^31−1)^2, 999999937^2, …) are trivial instead of a rho worst case.
   `isqrt` is exact integer arithmetic, so products of two close primes
   are never mistaken for squares.
4. **Pollard rho, Brent's cycle search**, gcd batched every 128 steps,
   with a deterministically seeded RNG (`random.Random(0x5EED1234)`).
   On a cycle that closes without a factor (including the numbers the
   rules name, where x^2+1 from 2 fails) the batch is walked one gcd at
   a time to recover the factor, and otherwise fresh constants/start
   values are retried until a factor is found.
5. **sigma from the factorisation**: ∏ (p^(e+1) − 1) / (p − 1), computed
   with exact integers (sums can pass 2^64, so no float / 64-bit storage
   anywhere). Repeated inputs are cached.

## Correctness checks (all passed)

- All 4 public examples byte-identical to the kit references, in both
  stdin/stdout mode and the real `/input` → `/output` file mode under
  `python3 -P -s main.py` with stdin closed.
- Exhaustive vs brute-force divisor enumeration: every n in 2..4999, plus
  300 random n < 10^7 — 0 mismatches.
- Named hard cases verified by construction and cross-checked with an
  independent trial-division verifier and GNU `factor`: semiprime of two
  primes near 2^31, largest prime below 2^62 (2^62−57), 2^62−1, 2^61,
  3^39, 999999937^2, (2^31−1)^2, 1009^4, (1009·1013)^2, 1009^2·1013,
  2047, 3215031751, 341550071728321 (= 10670053 × 32010157),
  585226005592931977 (= 382500329 × 1530001313), Carmichael 561,
  4294967297 (= 641 × 6700417), 2789 × 1277, Mersenne prime 2^61−1,
  1000000007 × 1000000009, 720720, and the ex2-edges number whose
  divisor sum passes 2^64 (3264792984468791729 = 1754261177 × 1861064377).

## Timings (local machine, Python 3.12.3, best of 5 runs incl. startup)

| case | time |
|---|---|
| ex1-example (7 numbers) | 0.061 s |
| ex2-edges (23 numbers) | 0.087 s |
| p1-practice (49 numbers) | 0.077 s |
| p2-full (128 numbers) | 0.093 s |
| 128 × prime near 2^62 | 0.046 s |
| 128 × smooth composite | 0.029 s |
| 128 × square of a prime ~2^31 | 0.049 s |
| 128 × semiprime, both factors ~2^31 (worst case) | 3.251 s (~25 ms each) |
| hidden-like mix, 128 numbers (18 hard semiprimes + primes + smooth + squares) | 0.315 s |

For reference, the kit states its reference program takes 0.15–0.30 s on
hidden tests (grader machine, Python 3.13). Hidden tests hold at most
~7 numbers with two prime factors above 2^28, so the worst-case cost
above is far beyond any single hidden test; every public example runs in
under 0.1 s here, against the 1.4 s cap.

## Stage 2 notes

- Bundle required: this entry must be bundled (kit `cli/makefun.mjs`)
  from this build session before submitting; the session file is
  `~/agents/agent-19643287-80cb-4f91-8391-b2aa453f007d/sessions/19643287-80cb-4f91-8391-b2aa453f007d.jsonl`
  (agent id 19643287-80cb-4f91-8391-b2aa453f007d).
- No git repo was created and nothing was committed, pushed or submitted
  in stage 1, as instructed. The repo must be created after the
  competition opened (2026-12-16T06:25:31Z) — this session started after
  that.
- Entry contents: `main.py`, `LICENSE` (MIT), `.makefun/owner.json`,
  `BUILD.md`. Total repo size is well under the 1 MiB limit.
