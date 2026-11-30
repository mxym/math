"""Small exact arithmetic replays for the moment bounds and uniqueness argument."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd, prod
import random


def integer_root(n, r):
    lo, hi = 0, 1 << ((n.bit_length() + r - 1) // r + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** r <= n:
            lo = mid
        else:
            hi = mid
    return lo


def check_moments(levels, counts, A, h):
    r = sum(counts)
    P = prod(x ** e for x, e in zip(levels, counts))
    assert P % A == 0
    N = P // A
    L = N.bit_length()
    assert r <= L
    B = L + 2
    E = B + L
    S = sum(e * x for x, e in zip(levels, counts))
    mu = F(S, r)
    assert sum(e * abs(x - mu) ** h for x, e in zip(levels, counts)) <= B * mu
    if mu <= 2 ** (h + 4) * E:
        assert max(levels) <= L * 2 ** (h + 4) * E
        return 0
    J = integer_root(r ** r * P, r)
    assert J <= S <= J + 2 * E + 2
    R = mu ** r / P - 1
    assert 0 <= R <= F(4 * E, 1) / mu <= F(1, 2)
    estimate = sum(F((-1) ** (i + 1), i) * R ** i for i in range(1, h + 1))
    W = 2 * h * E + 2 * h * (4 * E) ** (h + 1)
    T = [sum(e * x ** j for x, e in zip(levels, counts)) for j in range(h)]
    prefix = T[:2]
    earlier = []
    for j in range(2, h):
        total = (-1) ** j * j * mu ** j * (estimate - sum(earlier))
        shift = sum(comb(j, k) * (-mu) ** (j - k) * prefix[k] for k in range(j))
        recovered = sum(e * (x - mu) ** j for x, e in zip(levels, counts))
        assert recovered == T[j] + shift
        assert abs(total - shift - T[j]) <= W
        earlier.append(F((-1) ** j, j) * recovered / mu ** j)
        prefix.append(T[j])
    return max(0, h - 2)


def random_moments():
    rng = random.Random(20261130)
    rows = high_moments = 0
    for h in range(2, 7):
        for _ in range(24):
            r = rng.randrange(h, 3 * h + 8)
            d = rng.randrange(1, h + 1)
            w = [1] * d
            for _ in range(r - d):
                w[rng.randrange(d)] += 1
            base = (1 << rng.randrange(47, 84)) + rng.randrange(1001)
            half = integer_root(base, h) // 3
            offs = rng.sample(range(-half, half + 1), d)
            x = sorted(base + a for a in offs)
            high_moments += check_moments(x, w, 1, h)
            rows += 1
    return rows, high_moments


def determinant(a):
    ans = F(0)
    for perm in permutations(range(len(a))):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(len(a)) for j in range(i + 1, len(a)))
        ans += sign * prod(a[i][j] for i, j in enumerate(perm))
    return ans


def check_unique():
    keys_checked = pairs_checked = jacobians = 0
    alphabet = range(2, 10)
    for d in range(2, 6):
        choices = list(combinations(alphabet, d))
        for es in product((1, 2, 3), repeat=d):
            seen = {}
            for x in choices:
                P = prod(v ** e for v, e in zip(x, es))
                y = tuple(sum(e * v ** j for v, e in zip(x, es)) for j in range(1, d))
                assert (y, P) not in seen
                seen[y, P] = x
                keys_checked += 1
            x = choices[0]
            P = prod(v ** e for v, e in zip(x, es))
            jac = [[e * j * v ** (j - 1) for e, v in zip(es, x)] for j in range(1, d)]
            jac += [[F(e * P, v) for e, v in zip(es, x)]]
            right = ((-1) ** (d - 1) * P * prod(range(1, d))
                     * prod(x[j] - x[i] for i in range(d) for j in range(i + 1, d))
                     * prod(F(e, v) for e, v in zip(es, x)))
            assert determinant(jac) == right
            jacobians += 1
        for x, y in combinations(choices, 2):
            events = sorted(set(x + y))
            last, changes, excursions, prev = 0, 0, 0, 0
            for t in events:
                val = sum(v <= t for v in x) - sum(v <= t for v in y)
                if val and not prev:
                    excursions += 1
                sign = (val > 0) - (val < 0)
                if sign:
                    changes += bool(last and sign != last)
                    last = sign
                prev = val
            assert excursions <= d and changes <= d - 1
            pairs_checked += 1
    return keys_checked, pairs_checked, jacobians


def fixtures():
    for b in range(10, 62, 2):
        C = (1 << (b // 3)) + 3
        if C % 5 == 0:
            C += 2
        A = 1 << b
        M = A * C
        d = 1
        while (5 * d) ** 3 <= M:
            d *= 5
        xs = (M, M + d, M + 3 * d)
        N = C * xs[1] * xs[2]
        assert gcd(A, N) == 1 and gcd(N, sum(xs)) == 1
        assert tuple(gcd(N, x) for x in xs) == (C, xs[1], xs[2])
        assert prod(gcd(N, x) for x in xs) == N
        assert max(xs) >= (1 << b) * C
        check_moments(xs, [1, 1, 1], A, 3)
    # At least one true higher-order signed term for variance and cubic estimates.
    base = (1 << 80) + 1
    assert check_moments([base, base + 3, base + 7],
                         [2, 4, 11], 1, 5) == 3
    return 27


if __name__ == "__main__":
    print("PASS synthetic moment datasets / higher moments:", *random_moments())
    print("PASS ordered moment keys / excursion pairs / Jacobians:", *check_unique())
    print("PASS restored blocks versus sum-gcd controls:", fixtures())
