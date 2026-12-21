#!/usr/bin/env python3
"""Alternative counts and deterministic verification of the optional witness stream."""
from argparse import ArgumentParser
from bisect import bisect_right
from gzip import decompress
from math import gcd, prod
from pathlib import Path
from struct import iter_unpack

from finite import require

CORE = (3, 5, 7, 11, 13, 19, 23, 47)
EXTRA = (17, 31, 37)
HERE = Path(__file__).resolve().parent
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
PSI = 3317044064679887385961981


def primes(n):
    small = []
    for i in range(2, n+1):
        if all(i % p for p in small if p*p <= i):
            small.append(i)
    return small


def products(P, limit):
    factors = [1] if limit else []
    for p in P:
        prev, factors = factors, []
        a = 1
        while a <= limit:
            factors.extend(v*a for v in prev if v*a <= limit)
            a *= p
    return factors


def count(P, start, limit):
    # Split into two non-adjacent sets. W=1 mod 4 determines the second class.
    T = (2*limit+1)//start
    left = products(P[::2], T)
    right = products(P[1::2], T)
    odd = {m: sorted(y for y in right if y % 4 == m) for m in (1, 3)}
    total = even = 0
    for x in left:
        r = start*x % 4
        hits = bisect_right(odd[r], T//x)
        even += hits
        total += hits + bisect_right(odd[4-r], T//x)
    return total, even


def controls(P, start, limit):
    # On the small run form actual outside labels before any trial tests.
    screen = prod(p for p in primes(997) if start % p)
    buckets = [0]*len(P)
    trial = 0
    for mul in products(P, (2*limit+1)//start):
        W = start*mul
        if W % 4 != 1:
            continue
        R = [(W//(2*p+1)-1)//2 for p in P]
        if any(gcd(screen, r) != 1 for r in R):
            trial += 1
            continue
        for i, r in enumerate(R):
            if pow(2, r-1, r) != 1 or pow(3, r-1, r) != 1:
                buckets[i] += 1
                break
        else:
            raise ArithmeticError(("unresolved small tuple", W))
    return trial, buckets


def check_negative(path, digits):
    limit = 10**digits
    lines = path.read_text().splitlines()
    require(lines[0] == f"N <= {limit}" and len(lines) == 9, "family count")
    even_sum = trial_sum = 0
    for i, line in enumerate(lines[1:]):
        P = CORE+tuple(q for k,q in enumerate(EXTRA) if (i >> k) & 1)
        start = prod(P)
        for p in P:
            v = 2*p+1
            start = start*v//gcd(start, v)
        words = line.split()
        require(words[:4] == ["family", str(i), "start", str(start)], "initial")
        require(words[4::2][:3] == ["total", "even", "trial"], "fields")
        total, even, trial = map(int, (words[5], words[7], words[9]))
        require(total >= even >= trial >= 0, "ordering")
        require(words[10] == "Fermat" and words[-2:] == ["unresolved", "0"], "witnesses")
        buckets = list(map(int, words[11:-2]))
        require(min(buckets) >= 0 and len(buckets) == len(P)
                and sum(buckets)+trial == even, "exhaustion")
        require(count(P, start, limit) == (total, even), ("split count", i))
        if digits <= 20:
            require(controls(P, start, limit) == (trial, buckets), ("direct labels", i))
        even_sum += even
        trial_sum += trial
    print("paired exponent counts PASS", digits, even_sum, trial_sum, even_sum-trial_sum)


def witnesses(start, P, top):
    if not P:
        if start % 4 == 1:
            yield (start-1)//2
        return
    while start <= top:
        yield from witnesses(start, P[:-1], top)
        start *= P[-1]


def verify_log(path, stream=None, use_stdlib=False):
    lines = path.read_text().splitlines()
    limit = int(lines[0].split()[-1])
    require(10**10 <= limit < PSI, "published deterministic range")
    total = count(CORE+EXTRA, prod(CORE), limit)[1]
    old = count(CORE+EXTRA, prod(CORE), min(limit, 4*10**18))[1]
    fields = lines[-1].split()
    require(fields[0:4] == ["centers", str(total), "beyond4e18", str(total-old)],
            ("Goldbach center count", total, old))
    bound = int(fields[-1])
    require(2 < bound <= 65535 and fields[-2] == "largest_small_prime", "two-byte witness bound")
    small = set(primes(bound))
    small.remove(2)
    if not use_stdlib:
        try:
            from gmpy2 import is_strong_prp
        except ImportError:
            use_stdlib = True

    def prime(q):
        if not (41 < q < PSI and q % 2):
            return False
        if not use_stdlib:
            return all(is_strong_prp(q, a) for a in BASES)
        # Test backwards along the powers using Python's exact modular powers.
        for a in BASES:
            d = q-1
            while d % 2 == 0:
                d //= 2
                u = pow(a, d, q)
                if u == q-1:
                    break
                if u != 1:
                    return False
        return True

    last = 0
    for line in lines[1:-1]:
        record, N, p, q = line.split()
        N, p, q = int(N), int(p), int(q)
        require(record == "record" and N <= limit and N == p+q and p > last
                and p in small and prime(q), line)
        last = p
    require(last == bound, "maximum witness")
    print("Goldbach count and printed pairs PASS", total, total-old, bound)
    if stream is None:
        return
    data = stream.read_bytes()
    if stream.suffix == ".gz":
        data = decompress(data)
    require(len(data) == 2*total, "stream length")
    checked = high = 0
    for N, (p,) in zip(witnesses(prod(CORE), CORE+EXTRA, 2*limit+1),
                       iter_unpack("<H", data)):
        require(p in small and prime(N-p), ("invalid prime pair", N, p))
        checked += 1
        high = max(high, p)
    require(checked == total and high == bound, "certificate count")
    print("full two-prime certificate replay PASS", checked)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--negative", type=Path, default=HERE/"paired_search_40.txt")
    parser.add_argument("--small", type=Path)
    parser.add_argument("--positive", type=Path, default=HERE/"paired_goldbach_24.txt")
    parser.add_argument("--stream", type=Path)
    parser.add_argument("--stdlib", action="store_true")
    args = parser.parse_args()
    check_negative(args.negative, 40)
    if args.small:
        check_negative(args.small, 20)
    verify_log(args.positive, args.stream, args.stdlib)
