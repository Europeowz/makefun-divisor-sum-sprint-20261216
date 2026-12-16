"""Divisor-sum (sigma) for up to 128 integers in [2, 2**62 - 1].

Reads the single /input/<id>.in file, writes answers to /output/<id>.out
(falls back to stdin/stdout when /input is absent, for local testing).

Method, per number X:
  1. trial-divide by every prime below 1000 (cheap, strips all small factors);
  2. deterministic Miller-Rabin for n < 2**64 (bases 2, 325, 9375, 28178,
     450775, 9780504, 1795265022 -- provably exact below 2**64);
  3. exact integer square-root test: a perfect square is factored through
     its root, which makes squares of large primes trivial instead of a
     worst case for Pollard rho;
  4. Pollard rho with Brent's cycle search, gcd batched every 128 steps,
     fresh (deterministically seeded) polynomial constants on retry, so a
     number on which x^2 + 1 from one start cycles without a factor is
     still split;
  5. sigma from the factorisation: prod (p**(e+1) - 1) // (p - 1).
Repeated inputs are cached.
"""

import math
import os
import random
import sys
from math import gcd, isqrt

# ---------------------------------------------------------------------------
# small primes below 1000, by a sieve at import time
# ---------------------------------------------------------------------------

def _sieve(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(limit + 1) if sieve[i]]

_SMALL_PRIMES = _sieve(1000)

# ---------------------------------------------------------------------------
# deterministic Miller-Rabin for n < 2**64
# ---------------------------------------------------------------------------

_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n, trial=True):
    if n < 2:
        return False
    if trial:
        for p in _SMALL_PRIMES:
            if n % p == 0:
                return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


# ---------------------------------------------------------------------------
# Pollard rho, Brent's cycle search, batched gcd
# ---------------------------------------------------------------------------

_rng = random.Random(0x5EED1234)


def _rho(n):
    """Return a non-trivial factor of composite n (n not a perfect square)."""
    while True:
        y = _rng.randrange(1, n)
        c = _rng.randrange(1, n)
        m = 128
        g = 1
        r = 1
        q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(m if m < r - k else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            # The batch swallowed the factor: walk the last stretch one
            # gcd at a time to recover it; if that fails, retry fresh.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                continue
        return g


# ---------------------------------------------------------------------------
# factorisation (recursive, small factors first)
# ---------------------------------------------------------------------------

def _factor(n, out):
    """Append the prime factors of n (with multiplicity) to out."""
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            return
    if n == 1:
        return
    if _is_prime(n, trial=False):
        out.append(n)
        return
    # Perfect square: factor the root twice instead of rho on p**2.
    r = isqrt(n)
    if r * r == n:
        _factor(r, out)
        _factor(r, out)
        return
    d = _rho(n)
    _factor(d, out)
    _factor(n // d, out)


_cache = {}


def sigma(n):
    got = _cache.get(n)
    if got is not None:
        return got
    facs = []
    _factor(n, facs)
    facs.sort()
    total = 1
    i = 0
    m = len(facs)
    while i < m:
        p = facs[i]
        e = 1
        i += 1
        while i < m and facs[i] == p:
            e += 1
            i += 1
        total *= (pow(p, e + 1) - 1) // (p - 1)
    _cache[n] = total
    return total


# ---------------------------------------------------------------------------
# I/O: /input/<id>.in -> /output/<id>.out (stdin/stdout fallback)
# ---------------------------------------------------------------------------

def _find_input():
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                return "/input/" + name
    except OSError:
        pass
    return None


def main():
    path = _find_input()
    if path is None:
        data = sys.stdin.buffer.read().split()
        out = sys.stdout
    else:
        with open(path, "rb") as f:
            data = f.read().split()
        out = None
    if not data:
        return
    nums = list(map(int, data[1:1 + int(data[0])]))
    res = "\n".join(str(sigma(x)) for x in nums) + "\n"
    if out is not None:
        out.write(res)
    else:
        stem = os.path.basename(path)[:-3]
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + stem + ".out", "w") as f:
            f.write(res)


if __name__ == "__main__":
    main()
