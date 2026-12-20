#!/usr/bin/env python3
"""Exact controls for PrimeTensor.md. No numerical tensor functionals are assumed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, prod

from check_mixed import TABLE, components, factors
from finite import odd_primes, require


def tensor(z):
    data = {(0, i, i): 1 for i in range(8)}
    data.update({(i, 0, i): 1 for i in range(1, 8)})
    if z:
        data.update({(i, i, i): z for i in range(1, 8)})
    return data


def check_format():
    for z in (0, 1, -1, 2, 3, 9, 15, 49, 77, 2200, 3**7*13**3):
        T = tensor(z)
        require(sum(a*a for a in T.values()) == 15+7*z*z, "Frobenius")
        for i, j in product(range(8), repeat=2):
            for key in [(i, 0, j), (0, i, j), (0, j, i)]:
                require(T.get(key, 0) == int(i == j), ("minor", key))
        if not z:
            continue
        # Each list gives columns of the change of basis in (2).
        first = [{0: 1}] + [{0: 1, i: z} for i in range(1, 8)]
        last = [{0: 1, **{i: Q(-1, z) for i in range(1, 8)}}]
        last += [{i: Q(1, z)} for i in range(1, 8)]
        out = Counter()
        for a, b in zip(first, last):
            for i, j, k in product(a, a, b):
                out[i, j, k] += a[i]*a[j]*b[k]
        require({t: c for t, c in out.items() if c} == T, ("diagonal", z))
    print("three identity minors, diagonal decomposition and norm PASS")


def check_projections():
    # The two integer gradings are additive on tensor words of every length.
    terms = list(tensor(1))
    for i, j, k in terms:
        a, b, c = int(i > 0), int(j > 0), int(k > 0)
        require(a+b-c == int(i == j == k > 0), "weighted entry grade")
        require(2*c-a-b == int(i != j), "cross entry grade")
    total = 0
    for n in range(1, 5):
        diagonal = Counter()
        plain = 0
        for word in product(terms, repeat=n):
            total += 1
            a, b, c = (sum(t[leg] > 0 for t in word) for leg in range(3))
            if a+b == c:
                require(all(i*j == 0 for i, j, _ in word), "T0 projection")
                plain += 1
            if a == b == c:
                require(all(i == j == k for i, j, k in word), "diagonal")
                diagonal[a] += 1
        require(plain == 15**n, "full T0 support")
        for h in range(n+1):
            require(diagonal[h] == comb(n, h)*7**h, ("block", n, h))
    print(f"two projection identities PASS on {total} words")


def check_margins():
    require(Q(37, 10)**3 > 49, "second wire")
    require(8-4-Q(37, 10) == Q(3, 10), "reference gap")
    require(7/Q(3, 10) < 24 and Q(24, 2**9) < 1, "local error")
    # log p <= p/2, then sum n^-8 <= 2^-8 + integral from 2 to infinity.
    error = 12*(Q(1, 2**8)+Q(1, 7*2**7))
    require(error == Q(27, 448) < Q(1, 16), "global error")
    # log 3 = 2 atanh(1/2), with a strictly positive series tail.
    require(2*(Q(1, 2)+Q(1, 2)**3/3) > 1, "prime power margin")
    print(f"uniform one-sided error <= {error} < 1/16 PASS")


def check_loss_thresholds():
    m = 1000
    require(100**3 == m*m and 100**3 > (m-1)**2, "two wire sizes")
    pair = Q(200, m)
    single = Q(100, m)
    common = pair+Q(1, 2**4)
    require(common == Q(21, 80) and common**2 < single, "scale 12")
    prime = (1+(m-1)*Q(1, 2))/m
    power = pair+Q(1, 4)
    distinct = (pair+Q(1, 2))**2
    require(prime == Q(1001, 2000) > Q(1, 2), "prime threshold")
    require(power == Q(9, 20) < Q(1, 2), "power threshold")
    require(distinct == Q(49, 100) < Q(1, 2), "multiple primes threshold")
    print("common-scale and place-dependent loss thresholds PASS")


def elementary_score_terms(labels, powers):
    """D = count_gap + log(repetition). Small inputs with exact trial division."""
    require(len(labels) == len(powers) and min(powers) > 0, "column coverage")
    require(all(gcd(x, y) == 1 for x, y in combinations(labels, 2)), "coprime")
    support = set()
    for x in labels:
        require(x > 1 and x % 2, "odd nonunit")
        support.update(factors(x))
    X = prod(labels)
    Y = prod(x**d for x, d in zip(labels, powers))
    for p in support:
        while Y % p == 0:
            Y //= p
    require(Y == 1, "support of Y")
    return len(support)-len(labels), X//prod(support)


def check_distinctions():
    cases = [
        ([3, 5, 7], (0, 1)),       # all prime
        ([9, 5, 7], (0, 3)),       # repeated prime, same support size
        ([15, 7, 11], (1, 1)),     # squarefree composite
        ([45, 7, 11], (1, 3)),     # both effects
        ([9, 25, 49], (0, 105)),   # three prime powers
    ]
    for labels, terms in cases:
        for powers in [(1, 1, 1), (6, 4, 2), (1, 9, 5)]:
            got = elementary_score_terms(labels, powers)
            require(got == terms, (labels, powers, got))
    print("prime powers, multiple primes, repeated columns PASS")


def check_prime_components():
    for N, counts in TABLE.items():
        rows = {x: factors(N-x) for x in odd_primes(N-2) if gcd(N, x) == 1}
        closed = [C for C in components(rows) if len(C) > 1 and all(
            rows[x].keys() <= C and sum(rows[x].values()) >= 2 for x in C)]
        require(len(closed) == 1, ("components", N))
        labels = sorted(closed[0])
        require((len(labels), sum(len(rows[x]) for x in labels)) == counts, N)
        degrees = [sum(rows[x].get(q, 0) for x in labels) for q in labels]
        Y = prod(N-x for x in labels)
        require(Y == prod(q**d for q, d in zip(labels, degrees)), N)
        require(elementary_score_terms(labels, degrees) == (0, 1), N)
        print(f"N={N}, k={len(labels)}: D=0, certified 0 <= S < 1/16")


def check_coprime_component():
    P = [3, 5, 7, 11, 13, 19, 23, 47]
    proper = [2203, 53, 599, 83, 5171, 163, 9767, 1061]
    W = 25*prod(P)**58
    N = (W-1)//2
    R = [(W//(2*p+1)-1)//2 for p in P]
    require(all(gcd(x, y) == 1 for x, y in combinations(P+R, 2)), "gcd")
    require(all(x > 1 and x % 2 for x in P+R), "odd")
    for p, r, d in zip(P, R, proper):
        require(1 < d < r and r % d == 0, "composite certificate")
        require(gcd(d, r//d) == 1, "two distinct prime divisors")
        v = 2*p+1
        require(W % (v*prod(P)) == 0, "all small labels used")
        require(N-p == v*r and N-r == p*(W//v), "formal rows")
    # Product of the two rows for p equals W*p*R_p.
    X = prod(P+R)
    Y = prod(N-x for x in P+R)
    require(Y == W**len(P)*X and set(factors(25)) <= set(P), "same support")
    print("16 formal labels: 8 proper divisors certify S >= 8")


if __name__ == "__main__":
    check_format()
    check_projections()
    check_margins()
    check_loss_thresholds()
    check_distinctions()
    check_prime_components()
    check_coprime_component()
