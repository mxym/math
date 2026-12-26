"""Exact finite certificate for weyl-five.md, using the Python 3 standard library."""

from itertools import accumulate, combinations, product

F = range(5)
POINTS = tuple(product(F, repeat=2))
# The first direction is vertical. The five others have equations ax+by=t.
OTHER = ((0, 1), (1, 1), (1, 2), (1, 3), (1, 4))
NORMALS = ((1, 0),) + OTHER
TESTS = ((2, 3, 5, 5, 8), (1, 2, 3, 4, 7), (0, 1, 1, 2, 2),
         (1, 1, 1, 1, 4), (0, 1, 1, 1, 3), (1, 2, 2, 2, 3),
         (0, 1, 2, 3, 4), (0, 1, 3, 3, 4), (0, 0, 1, 1, 5))
# A ten-digit word gives the powers of the fifth root for the factors a,b.
PRODUCTS = {
    "00001": ("0002304100", "0011301130"),
    "00011": ("0003201342",),
    "00012": ("0023103004", "0011400123"),
    "00013": ("0002301121",),
    "00101": ("0001400221",),
    "00102": ("0012203002",),
    "00134": ("0032002102",),
}


def line_indices(a, b, t):
    return tuple(k for k, (x, y) in enumerate(POINTS) if (a*x+b*y) % 5 == t)


LINES = tuple(tuple(line_indices(a, b, t) for t in F) for a, b in NORMALS)


def candidate(t):
    v = [-1]*25
    for i, j in enumerate(t):
        for k in LINES[i][j]:
            v[k] += 1
    assert sum(v) == 5
    return tuple(v)


def pt(s):
    pairs = [x*y for i, x in enumerate(s) for y in s[:i]]
    return sorted([x*x for x in s] + pairs + [-a for a in pairs])


def profiles():
    # Translations set the first two offsets to zero, preserving which
    # coordinates change. Check all other offsets and all two-line changes.
    pool = {t: candidate(t) for t in product(F, repeat=6)}
    two = set()
    for rest in product(F, repeat=4):
        t = (0, 0) + rest
        v = pool[t]
        for i, j in combinations(range(6), 2):
            for a, b in product(range(1, 5), repeat=2):
                u = list(t)
                u[i], u[j] = (u[i]+a) % 5, (u[j]+b) % 5
                w = pool[tuple(u)]
                two.add(tuple(sorted(x+y for x, y in zip(v, w))))
    # Five concurrent lines. Translate their common point to the origin.
    exceptional = set()
    for i in range(6):
        for a in range(1, 5):
            v = pool[tuple(a if j == i else 0 for j in range(6))]
            for b in F:
                if a == b:
                    continue
                w = pool[tuple(b if j == i else 0 for j in range(6))]
                exceptional.add(tuple(sorted(x+y for x, y in zip(v, w))))
    print("Sorted profiles for the two families", len(two), len(exceptional))
    assert len(two) == 47 and len(exceptional) == 2
    counts = [0]*len(TESTS)
    for w in sorted(two | exceptional):
        assert sum(w) == 10
        for k, s in enumerate(TESTS):
            d = pt(s)
            if all(x*sum(d) >= 10*y for x, y in zip(accumulate(w), accumulate(d))):
                counts[k] += 1
                break
        else:
            raise AssertionError(w)
    print("First passing spectral tests", counts)
    assert counts == [21, 13, 7, 3, 1, 1, 1, 1, 1]


def orbit(t):
    # Pull the five lines back through x'=ax+r, y'=cx+dy+s, ad=+1 or -1.
    out = set()
    for a, d in product(range(1, 5), repeat=2):
        if a*d % 5 not in (1, 4):
            continue
        for c, r, s in product(F, repeat=3):
            new = [None]*5
            for (u, v), b in zip(OTHER, t):
                x, y, z = (a*u+c*v) % 5, d*v % 5, (b-u*r-v*s) % 5
                g = pow(x or y, -1, 5)
                k = OTHER.index((x*g % 5, y*g % 5))
                new[k] = z*g % 5
            assert None not in new
            out.add(tuple(new))
    return out


# A pair of integers denotes a + b sqrt(5). Bell weights are scaled by 2.
def add(zs):
    a, b = 0, 0
    for u, v in zs:
        a += u
        b += v
    return a, b


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def nonnegative(z):
    a, b = z
    if b < 0:
        return a >= 0 and a*a >= 5*b*b
    return a >= 0 or 5*b*b >= a*a


def weight(word, i, j):
    a = list(map(int, word[:5]))
    b = list(map(int, word[5:]))
    phases = [(a[k]+b[(k+i) % 5]-j*k) % 5 for k in F]
    # 4 cos(2 pi r/5) on the ten unordered pairs, plus ten.
    table = ((4, 0), (-1, 1), (-1, -1), (-1, -1), (-1, 1))
    return add([(10, 0)] + [table[(u-v) % 5] for u, v in combinations(phases, 2)])


def corrections():
    seen = orbit((0, 0, 0, 0, 0))
    assert len(seen) == 25
    for text, words in PRODUCTS.items():
        t = tuple(map(int, text))
        o = orbit(t)
        assert not (seen & o)
        seen.update(o)
        p = [add(weight(w, i, j) for w in words) for i, j in POINTS]
        total = add(p)
        assert total == (250*len(words), 0)
        scores = [[add(p[k] for k in line) for line in direction] for direction in LINES]
        assert len(set(scores[0])) == 1
        chosen = [vals[b] for vals, b in zip(scores, (0,)+t)]
        gap = sub(total, add(chosen))
        assert nonnegative(gap) and gap != (0, 0)
        for val, choices in zip(chosen, scores):
            for other in choices:
                assert nonnegative(sub(gap, sub(other, val)))
        print(text, "orbit", len(o), "twice the correction gain", gap)
    assert seen == set(product(F, repeat=5))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    profiles()
    corrections()
    print("All 3125 selections and both spectral comparisons verified.")
