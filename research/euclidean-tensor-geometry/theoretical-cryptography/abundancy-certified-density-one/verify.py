"""Finite exact controls for the proof. No input or factorization interface."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def divisor_sums(bound):
    ans = [0] * (bound + 1)
    for d in range(1, bound + 1):
        for n in range(d, bound + 1, d):
            ans[n] += d
    return ans


def strip(n, cutoff):
    # Only used on the fixed tiny controls below.
    r = n
    for d in range(2, cutoff + 1):
        while r % d == 0:
            r //= d
    return n // r, r


def certificate(lower, upper, r, threshold):
    if lower > threshold or lower == threshold and r > 1:
        return True
    if upper <= threshold:
        return False
    return None


def envelope_checks():
    N = 8192
    sigma = divisor_sums(N)
    comparisons = envelope_rows = uncertain = 0
    for n in range(1, N + 1):
        L = max(2, n.bit_length())
        exact = F(sigma[n], n)
        for Y in (2, 3, 7, 13, L * L):
            s, r = strip(n, Y)
            lower = F(sigma[s], s)
            upper = lower * F(Y + 1, Y) ** L if r > 1 else lower
            assert lower <= exact <= upper, (n, Y, s, r)
            assert (lower < exact) == (r > 1)
            envelope_rows += 1
            for t in (F(1), F(1) + F(1, 2 * Y), F(3, 2), F(2),
                      lower, upper, exact, (lower + exact) / 2):
                decision = certificate(lower, upper, r, t)
                if decision is not None:
                    assert decision == (exact > t), (n, Y, t)
                else:
                    assert lower < t < upper
                    uncertain += 1
                comparisons += 1
    # Predeclared rough composites matching the actual L^2 cutoff.
    for n, p, q in ((347 * 349, 347, 349), (503 * 509, 503, 509),
                    (541 * 547, 541, 547)):
        L = n.bit_length()
        Y = L * L
        assert p > Y and q > Y
        assert strip(n, Y) == (1, n)
        b = F(Y + 1, Y) ** L
        assert certificate(F(1), b, n, F(1) + F(1, 2 * Y)) is None
    return envelope_rows, comparisons, uncertain


def capped_valuation(n, p, e):
    k = 0
    while k < e and n % p == 0:
        k += 1
        n //= p
    return k


def crt_checks():
    rows = 0
    for P, caps in (((2, 3), (4, 3)), ((2, 3, 5), (3, 2, 2)),
                    ((3, 5, 7), (3, 2, 1)), ((2, 3, 7), (7, 3, 1))):
        D = prod(p ** e for p, e in zip(P, caps))
        counts = Counter(tuple(capped_valuation(n, p, e) for p, e in zip(P, caps))
                         for n in range(D))
        marginals = [[F(p - 1, p ** (k + 1)) if k < e else F(1, p ** e)
                      for k in range(e + 1)] for p, e in zip(P, caps)]
        for ks in product(*(range(e + 1) for e in caps)):
            expect = prod(marginals[j][k] for j, k in enumerate(ks))
            assert F(counts[ks], D) == expect
            rows += 1
        assert sum(counts.values()) == D
    return rows


def deletion_checks():
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    rows = injective_records = 0
    for P in (primes[:8], primes[:10], primes[:12], primes,
              primes[1::2], tuple(p for p in primes if p not in (3, 11, 29))):
        w = P[-1]
        ratio = 1 + F(1, 2 * w * (w + 1))
        points = [(F(1), ())]
        for p in P:
            points += [(t * F(p + 1, p), S + (p,)) for t, S in points]
        points.sort()
        right = 0
        bound = 1 + sum(F(1, 2 ** j) * prod(1 + F(1, p) for p in P if p < 2 ** (j + 1))
                        for j in range(1, w.bit_length()))
        for left, (t, _) in enumerate(points):
            while right < len(points) and points[right][0] <= t * ratio:
                right += 1
            sums = F(0)
            images = set()
            for _, S in points[left:right]:
                sums += F(1, prod(S))
                if S:
                    assert S[:-1] not in images, (P, t, S)
                    images.add(S[:-1])
            assert sums <= bound
            rows += 1
            injective_records += len(images)
    return rows, injective_records


if __name__ == "__main__":
    print("PASS envelope / threshold / finite abstentions:", *envelope_checks())
    print("PASS capped CRT valuation weights:", crt_checks())
    print("PASS prime-deletion windows / nonempty records:", *deletion_checks())
