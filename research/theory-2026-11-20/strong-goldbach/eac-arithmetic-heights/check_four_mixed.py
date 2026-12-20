#!/usr/bin/env python3
"""Audit four_mixed.cpp output with exact integers. No dependence on abc or ATG."""
from argparse import ArgumentParser
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path

from finite import odd_primes, require


def supported_by(value, alphabet):
    """Every listed base must occur at least once, with no residue."""
    if value <= 1:
        return False
    for base in alphabet:
        if value % base:
            return False
        while value % base == 0:
            value //= base
    return value == 1


def certify(row, limit):
    N, a, b, c, d = row
    require(4 <= N <= limit and N % 2 == 0, "center")
    require((a, b) == (3, 13) and b < c < d, "specific surviving family")
    C = (a, b, c, d)
    require(all(x % 2 and gcd(x, N) == 1 for x in C), "odd units")
    require(all(gcd(x, y) == 1 for x, y in combinations(C, 2)), "coprimality")
    require(N-a == 169*d and N-b == 729*c, "two large-label rows")
    for x in [c, d]:
        require(supported_by(N-x, (a, b)), "two small-label rows")
        z = isqrt(56*x+1)
        require(z*z == 56*x+1, "square certificate")
        divisor = gcd(x, z-1)
        require(1 < divisor < x and x % divisor == 0, ("proper divisor", x))


def balanced(limit):
    """Generate independently using W=3^i 13^j and the fixed multiplier 56."""
    bound = 56*limit+1
    out = set()
    v = 729
    while v*169 <= bound:
        W = v*169
        while W <= bound:
            N, rem = divmod(W-1, 56)
            if not rem and N % 2 == 0:
                c, t = divmod(N-13, 729)
                d, u = divmod(N-3, 169)
                if not t and not u and 13 < c < d and gcd(c, d) == 1:
                    if all(gcd(x, 78) == 1 and supported_by(N-x, (3, 13))
                           for x in (c, d)):
                        out.add((N, 3, 13, c, d))
            W *= 13
        v *= 3
    return out


def independent_small(limit):
    """Scan c in its progression, including g+h=2. No divisor or root sieve."""
    require(limit <= 10**9, "small control only")
    primes = list(odd_primes(isqrt(limit)))
    out = set()
    checked = 0
    for a in primes:
        if a*a*3 > limit:
            break
        ag = a
        while ag*a*3 <= limit:
            at = ag*a
            h = 1
            while at*3 <= limit:
                for b in primes:
                    c0 = a+b+a*b
                    if ag*c0**h+b > limit:
                        break
                    if a == b or (at//a-1) % b:
                        continue
                    c = c0
                    while (N := b+ag*c**h) <= limit:
                        checked += 1
                        if (N-c) % (a*b) == 0 and supported_by(N-c, (a, b)):
                            T = N-a
                            require(T % b == 0, "second small prime")
                            while T % b == 0:
                                T //= b
                            # Obtain all perfect power representations by
                            # binary search without the floating point seed.
                            f = 1
                            while (c+1)**f <= T:
                                lo, hi = c+1, T+1
                                while lo+1 < hi:
                                    mid = (lo+hi)//2
                                    if mid**f <= T:
                                        lo = mid
                                    else:
                                        hi = mid
                                d = lo
                                if d**f == T:
                                    residue = N-d
                                    active = [x for x in (a, b, c) if residue % x == 0]
                                    if len(active) >= 2 and supported_by(residue, active):
                                        out.add((N, a, b, c, d))
                                f += 1
                        c += 2*a*b
                at *= a
                h += 1
            ag *= a
    return checked, out


def audit(path, digits):
    limit = 10**digits
    lines = path.read_text().splitlines()
    stats = dict(token.split("=") for token in lines[-1].split())
    require(int(stats["X"]) == limit, "range")
    rows = set()
    for line in lines[:-1]:
        tag, *fields = line.split()
        require(tag == "candidate", "unexpected output")
        data = dict(token.split("=") for token in fields)
        row = tuple(int(data[key]) for key in ("N", "a", "b", "c", "d"))
        certify(row, limit)
        require(row not in rows, "duplicate")
        rows.add(row)
    require(len(rows) == int(stats["survivors"]), "candidate count")
    require(rows == balanced(limit), "independent multiplier list")
    if digits == 27:
        require(len(rows) == 18, "published list")
    if digits <= 9:
        count, small = independent_small(limit)
        require(small == rows, "progression control")
        print("independent progression entries PASS", count)
    print(f"10^{digits}: {len(rows)} formal candidates, {2*len(rows)} "
          "proper divisor certificates, no prime component")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=Path(__file__).with_name("four_mixed_27.txt"))
    parser.add_argument("--digits", type=int, default=27, choices=range(4, 28))
    args = parser.parse_args()
    audit(args.output, args.digits)
