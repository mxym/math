#!/usr/bin/env python3
"""Fixed synthetic checks of Fourier-free interval-band ellipsoid parity."""
from collections import Counter
from itertools import permutations, product
from math import isqrt
from random import Random


def parity_counts(counter):
    return {k for k, n in counter.items() if n & 1}


def members(box):
    return product(*(range(a, b + 1) for a, b in box))


def representatives(box, blocks):
    """Form cells by literal assignments, then compress by binary cycles."""
    bands = [()] * len(box)
    for ids in blocks:
        cuts = sorted({k for i in ids for k in (box[i][0], box[i][1] + 1)})
        pieces = tuple((a, b - 1) for a, b in zip(cuts, cuts[1:]))
        for i in ids:
            bands[i] = tuple(b for b in pieces if box[i][0] <= b[0] <= b[1] <= box[i][1])
    odd = {}
    for choice in product(*bands):
        key = tuple(tuple(sorted(choice[i] for i in ids)) for ids in blocks)
        if key in odd:
            del odd[key]
        else:
            odd[key] = choice
    for choice in odd.values():
        groups, intervals = [], []
        for ids in blocks:
            for b in sorted({choice[i] for i in ids}):
                positions = [i for i in ids if choice[i] == b]
                offset = 0
                for k in range(len(positions).bit_length()):
                    length = 1 << k
                    if len(positions) & length:
                        groups.append(tuple(positions[offset:offset + length]))
                        intervals.append(b)
                        offset += length
                assert offset == len(positions)
        yield tuple(groups), tuple(intervals)


def lift(z, groups, d):
    out = [None] * d
    for value, ids in zip(z, groups):
        for i in ids:
            assert out[i] is None
            out[i] = value
    assert None not in out
    return tuple(out)


def leq_on_line(A, B, C, a, b, threshold):
    # Integer polynomial <= integer threshold. Negative divisions are exact.
    disc = B * B - 4 * A * (C - threshold)
    if disc < 0:
        return 0
    s = isqrt(disc)
    lo = max(a, -((s + B) // (2 * A)))
    hi = min(b, (s - B) // (2 * A))
    return max(0, hi - lo + 1)


def fast_shell_on_cell(q, d, groups, box, low, high):
    long_index = max(range(len(box)), key=lambda j: box[j][1] - box[j][0])
    others = [j for j in range(len(box)) if j != long_index]
    a, b = box[long_index]
    answer = 0
    for short in members(tuple(box[j] for j in others)):
        z = [0] * len(box)
        for j, v in zip(others, short):
            z[j] = v
        C = q(lift(z, groups, d))
        z[long_index] = 1
        p = q(lift(z, groups, d))
        z[long_index] = -1
        m = q(lift(z, groups, d))
        assert (p + m - 2 * C) % 2 == 0
        A = (p + m - 2 * C) // 2
        assert A > 0
        B = p - A - C
        answer ^= (leq_on_line(A, B, C, a, b, high)
                   - leq_on_line(A, B, C, a, b, low)) & 1
    return answer


def check_small():
    r = Random(220319)
    energy_cases, thresholds = 0, 0
    for _ in range(900):
        d = r.randrange(1, 7)
        tags = [r.randrange(r.randrange(1, d + 1)) for _ in range(d)]
        blocks = [tuple(i for i in range(d) if tags[i] == j) for j in sorted(set(tags))]
        diag = [r.randrange(1, 8) for ids in blocks]
        weights = [r.randrange(-2, 3) for ids in blocks]
        linear = [r.randrange(-4, 5) for ids in blocks]
        box = tuple((a, a + r.randrange(5)) for a in (r.randrange(-4, 4) for _ in range(d)))

        def q(x):
            sums = [sum(x[i] for i in ids) for ids in blocks]
            return (sum(a * sum(x[i] ** 2 for i in ids) for a, ids in zip(diag, blocks))
                    + sum(c * s for c, s in zip(linear, sums))
                    + sum(c * s for c, s in zip(weights, sums)) ** 2)

        direct = Counter(map(q, members(box)))
        cells = list(representatives(box, blocks))
        folded = Counter()
        for groups, b in cells:
            folded.update(q(lift(z, groups, d)) for z in members(b))
        assert parity_counts(direct) == parity_counts(folded), (box, blocks)
        energy_cases += len(direct)
        support = sorted(direct)
        # Both shell endpoints are sometimes actual attained values.
        for _ in range(4):
            lo, hi = sorted(r.choices(support + [support[0] - 1, support[-1] + 1], k=2))
            fast = 0
            for groups, b in cells:
                fast ^= fast_shell_on_cell(q, d, groups, b, lo, hi)
            assert fast == (sum(n for x, n in direct.items() if lo < x <= hi) & 1)
            thresholds += 1

    def q(w):
        return 4 * sum(x * x for x in w) + sum(w) ** 2

    lines = 0
    # The exponentially wide boxes are never enumerated by the verifier.
    for h in (2, 3, 8, 32, (1 << 160) + 1, 7 ** 80):
        b = ((0, h + 1), (0, h), (1, h + 1), (1, h))
        cells = list(representatives(b, ((0, 1, 2, 3),)))
        assert len(cells) == 6
        assert all(sum(a != b for a, b in new_box) == 1 for _, new_box in cells)
        # One-coordinate thresholds through, below and above the long bands.
        for lo, hi in ((-1, 32), (28, 8 * h * h), (8 * h * h, 35 * h * h),
                       (-1, 36 * (h + 1) ** 2)):
            expected = sum(fast_shell_on_cell(q, 4, g, nb, lo, hi) for g, nb in cells) & 1
            if h <= 8:
                assert expected == sum(lo < q(x) <= hi for x in members(b)) & 1
            if lo < 0 and hi >= 36 * (h + 1)**2:
                assert expected == ((h + 2) * (h + 1) ** 2 * h) & 1
            lines += len(cells)
    return energy_cases, thresholds, lines


def check_symmetry():
    sym_checks = collisions = shell_points = 0
    # The off-diagonal pattern is checked separately from the diagonal
    # shortest-vector proof; constants B are fixed symbolic-shape controls.
    qsigns = {(0, 1): 1, (0, 2): 1, (1, 3): -1}
    expected = {
        ((0, 1, 2, 3), (1, 1, 1, 1)),
        ((0, 1, 2, 3), (-1, -1, -1, -1)),
        ((1, 0, 3, 2), (1, 1, -1, -1)),
        ((1, 0, 3, 2), (-1, -1, 1, 1)),
    }
    for B in (2, 3, 101, 2 ** 200 + 1):
        E = {i: B * v if i != (0, 1) else v for i, v in qsigns.items()}
        ok = set()
        for p in permutations(range(4)):
            for signs in product((-1, 1), repeat=4):
                S = {tuple(sorted((p[i], p[j]))): a * signs[i] * signs[j]
                     for (i, j), a in E.items()}
                if S == E:
                    ok.add((p, signs))
                sym_checks += 1
        assert ok == expected
    for x, y, u, v in product(range(2, 12), range(2, 12), range(12), range(12)):
        image = (y, x, -v, -u)
        F = x * u - y * v
        assert image[0] * image[2] - image[1] * image[3] == F
        w = (x, y, u, v)
        admissible = [tuple(s * w[i] for i, s in zip(p, signs))
                      for p, signs in expected]
        admissible = [w for w in admissible if w[0] >= 2 and w[1] >= 2 and w[2] >= 0 and w[3] >= 0]
        assert ((len(admissible) == 2) == (u == v == 0))
        collisions += u == v == 0
        if F == 1:
            assert admissible == [(x, y, u, v)]
            shell_points += 1
    assert shell_points > 0
    return sym_checks, collisions, shell_points


if __name__ == '__main__':
    print("PASS dependent quadratic spectra / threshold differences / asymmetric lines =", *check_small())
    print("PASS signed permutation tests / bulk reversal / arithmetic shell controls =", *check_symmetry())
