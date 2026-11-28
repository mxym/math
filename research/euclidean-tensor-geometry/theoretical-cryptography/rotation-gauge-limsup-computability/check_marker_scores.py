"""Exact independent checks of angular scores and separated marker blocks."""
from fractions import Fraction as Q
from random import Random


def rec(digits):
    p, q, r, s = 0, 1, 1, 0
    for d in digits:
        p, q, r, s = d * p + r, d * q + s, p, q
        yield p, q


def cf(digits):
    p, q = list(rec(digits))[-1]
    return Q(p, q)


def dscore(u, v, digit):
    return max((j + 2 + u) * (v - j) / (v + u) for j in range(digit))


def geometric_blocks():
    rng = Random(76)
    blocks = depths = 0
    for _ in range(20):
        digs = [rng.randrange(1, 5) for _ in range(11)] + [3, 2, 7]
        conv = list(rec(digs))
        theta = Q(*conv[-1])
        for k in range(2, 10):
            pk, qk = conv[k - 1]
            pl, ql = conv[k - 2]
            if qk > 115:
                continue
            ek = abs(qk * theta - pk)
            el = abs(ql * theta - pl)
            u, v = Q(ql, qk), el / ek
            digit = digs[k]
            actual = Q(0)
            for n in range(qk + ql, (digit + 1) * qk + ql):
                points = sorted(i * theta % 1 for i in range(n)) + [Q(1)]
                assert len(set(points)) == len(points)
                actual = max(actual, n * max(b - a for a, b in zip(points, points[1:])))
                depths += 1
            target = dscore(u, v, digit)
            assert 0 <= target - actual <= el
            blocks += 1
    return blocks, depths


def marker_grid():
    combos = comparisons = 0
    for i in range(21):
        u = Q(i, 20)
        prev = None
        for j in range(22):
            x = Q(j, 21)
            assert dscore(u, 20 + x, 20) >= Q(120, 22) > 4
            for d in (1, 2):
                assert dscore(u, d + x, d) <= 4
                assert u + d + x <= 4
                combos += 1
            score = dscore(u, 20 + x, 20)
            if prev is not None:
                assert score > prev
                if u >= Q(1, 2):
                    assert score - prev > Q(1, 500 * 21)
                comparisons += 1
            prev = score
    return combos, comparisons


def actual_blocks():
    rng = Random(974)
    digits = []
    markers = {}
    for m in range(1, 21):
        w = [rng.randrange(2) for _ in range(m)]
        code = [2-b if i % 2 else 1+b for i, b in enumerate(w, 1)]
        digits += [1]*m
        markers[len(digits)] = (m, code)
        digits += [20] + code + [1]*m
    digits += [1]*32 + [2]
    forward = [Q(*p) for p in rec(digits)]
    for pos, (m, code) in markers.items():
        u = cf(digits[:pos][::-1])
        v = 20 + cf(digits[pos+1:])
        u_ref = cf([1]*40 + [2])
        x_ref = cf(code + [2]*30)
        # Error bounded by the interval with the given common prefix.
        _, qu = list(rec([1]*m))[-1]
        _, qx = list(rec(code))[-1]
        assert abs(u - u_ref) <= Q(1, qu**2)
        assert abs(v - 20 - x_ref) <= Q(1, qx**2)
        assert v + u >= 20 and dscore(u, v, 20) >= Q(120, 22)
        assert 0 < forward[pos] < 1
    return len(markers), len(digits)


def independent_markers():
    def prepend(prefix, tail):
        for a in reversed(prefix):
            tail = 1 / (a + tail)
        return tail

    def interval(prefix):
        return tuple(sorted((prepend(prefix, Q(0)), prepend(prefix, Q(1)))))

    u1 = [2] + [1]*17
    u2 = [2, 2] + [1]*16
    x1 = [1]*7 + [2] + [1]*10
    x2 = [1, 1, 2] + [1]*15
    U1, U2, X1, X2 = map(interval, (u1, u2, x1, x2))
    assert (U1, U2, X1, X2) == (
        (Q(2584, 6765), Q(4181, 10946)),
        (Q(4181, 9959), Q(6765, 16114)),
        (Q(3741, 6050), Q(6053, 9789)),
        (Q(3571, 6155), Q(5778, 9959)),
    )
    D = lambda u, x: (11+u)*(11+x)/(20+u+x)
    L = lambda u, x: 20+u+x
    lm = L(U1[0], X1[0])-L(U2[1], X2[1])
    dm = D(U2[0], X2[0])-D(U1[1], X1[1])
    assert lm == Q(9347734702, 29855172610725) > Q(1, 4000)
    assert dm == Q(101914382698233, 362070081676262986) > Q(1, 4000)

    pairs = []
    for j in range(17):
        for k in range(17):
            t, z = Q(j, 16), Q(k, 16)
            p1, p2 = prepend(u1, t), prepend(u2, z)
            a1, a2 = prepend(x1, z), prepend(x2, t)
            assert L(p1, a1)-L(p2, a2) >= lm
            assert dscore(p2, 20+a2, 20)-dscore(p1, 20+a1, 20) >= dm
            assert dscore(p1, 20+a1, 20) == D(p1, a1)
            assert dscore(p2, 20+a2, 20) == D(p2, a2)
            pairs.append((t, z))
    for t, z in pairs:
        for prefix, known in ((x1, t), (x2, z)):
            y = prepend(prefix, known)
            for a in prefix:
                y = 1 / y - a
            assert y == known
    return 4, len(pairs), 2*len(pairs)


if __name__ == "__main__":
    print("full circular blocks / exact finite depths:", *geometric_blocks())
    print("marker and ordinary grid / strict score steps:", *marker_grid())
    print("actual concatenated markers / digit count:", *actual_blocks())
    print("independent mode intervals / positive-margin pairs / tail inversions:", *independent_markers())
