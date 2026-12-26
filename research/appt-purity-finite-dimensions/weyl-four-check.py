"""Finite certificate for weyl-four.md. Python 3, standard library only."""

from collections import Counter
from itertools import accumulate, product

POINTS = list(product(range(4), repeat=2))
BITS = list(product(range(2), repeat=2))
DIRS = BITS[1:]
SEEDS = (
    ((-1, -1, 1, 1,   0, 0, 0, 0,   -1, 1, 1, -1,   2, 0, 2, 0),
     (0, 1, 1, 1j), (1, 0, 1j, 1)),
    ((-1, -1, -1, 3,  0, 0, 0, 0,    1, 1, 1, 1,    0, 0, 0, 0),
     (0, 0, 1, 1), (0, 0, 1, 1j)),
)
TESTS = ((5, 3, 2, 1), (7, 2, 1, 1), (2, 2, 1, 1), (5, 3, 1, 0))


def index(i, j):
    return 4*(i % 4) + j % 4


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def candidates():
    out = set()
    for a, b in BITS:
        for choices in product(range(4), repeat=3):
            z = [0]*16
            for k, l in BITS:
                z[index(a + 2*k, b + 2*l)] = 1
            for (u, v), c in zip(DIRS, choices):
                i, j = (a, b) if c < 2 else (a ^ u, b ^ v)
                for k, l in BITS:
                    z[index(i + 2*k, j + 2*l)] += (-1)**((c + u*l - v*k) % 2)
            assert sum(z) == 4
            out.add(tuple(z))
    assert len(out) == 256
    return out


def lines():
    out = set()
    for i, j in POINTS:
        out.add(tuple(sorted(index(i + 2*k, j + 2*l) for k, l in BITS)))
        for a, b in POINTS:
            if a % 2 or b % 2:
                out.add(tuple(sorted(index(i + a*k, j + b*k) for k in range(4))))
    assert len(out) == 28
    return out


def affine_group():
    out = set()
    for a, b, c, d in product(range(4), repeat=4):
        if (a*d - b*c) % 4 == 1:
            for r, s in POINTS:
                out.add(tuple(index(a*i+b*j+r, c*i+d*j+s) for i, j in POINTS))
    assert len(out) == 768
    return out


def permute(z, g):
    return tuple(z[i] for i in g)


def bell_weights(a, b):
    # Gaussian integer arithmetic on pairs. Only read the integer coordinates
    # of the input symbols 0, 1, i. No roots or floating point FFT.
    def pair(x):
        return (0, 1) if x == 1j else (x, 0)

    def mul(x, y):
        return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])

    phases = ((1, 0), (0, -1), (-1, 0), (0, 1))
    w = []
    for i, j in POINTS:
        terms = [mul(mul(pair(a[k]), pair(b[(i+k) % 4])), phases[(j*k) % 4])
                 for k in range(4)]
        w.append(sum(x for x, _ in terms)**2 + sum(y for _, y in terms)**2)
    return tuple(w)


def pt(s):
    pairs = [a*b for i, a in enumerate(s) for b in s[:i]]
    return tuple(sorted([a*a for a in s] + pairs + [-x for x in pairs]))


def dominates(s, w):
    # w and pt(s) are increasing. Compare after dividing by their sums.
    h = pt(s)
    assert sum(w) > 0 and sum(h) > 0
    return all(a*sum(h) >= b*sum(w) for a, b in zip(accumulate(w), accumulate(h)))


def main():
    rays, group, ls = candidates(), affine_group(), lines()
    assert all(sum(v[i] for i in line) >= 0 for v in rays for line in ls)
    good = [pt((2, 0, 0, 0)), tuple(x//2 for x in pt((2, 2, 0, 0))),
            pt((1, 1, 1, 1))]
    classes = Counter(tuple(sorted(v)) for v in rays)
    assert [classes[s] for s in good] == [16, 16, 32]
    covered = {v for v in rays if tuple(sorted(v)) in good}
    profiles = set()
    for v, a, b in SEEDS:
        orbit = {permute(v, g) for g in group}
        assert len(orbit) == 96 and orbit <= rays and covered.isdisjoint(orbit)
        covered.update(orbit)
        p = bell_weights(a, b)
        print("Product weights", p)
        assert dot(v, p) == -8
        for u in rays - {v}:
            k = max(8, dot(p, u))
            profiles.add(tuple(sorted(8*x+k*y for x, y in zip(u, v))))
    assert covered == rays
    counts = [0]*len(TESTS)
    for w in sorted(profiles):
        for i, s in enumerate(TESTS):
            if dominates(s, w):
                counts[i] += 1
                break
        else:
            raise AssertionError(w)
    assert len(profiles) == 72 and counts == [66, 3, 2, 1]
    print("28 lines, 256 candidates, 2 orbits of 96, 510 comparisons.")
    print("72 distinct sorted profiles. First successful tests", counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
