"""Rebuild the fixed-extension certificate. No optimization required."""

from collections import Counter, defaultdict
from pathlib import Path
import sys

from flint import fmpq_mat

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "unpublished-neighbor-sieve" / "shared-norm-18"))
from site_degree_ten import orbit, admissible, values, harmonic
from higher_moments import rows, projections, SHIFTS, GRAM, dot, times

CHANGES = [
    ((1, 25), (0, 16), 8),
    ((1, 27), (0, 18), 9),
    ((1, 27), (2, 26), 2),
    ((0, 26), (1, 21), 8),
]


class V(list):
    def __add__(self, b):
        return V(i + j for i, j in zip(self, b, strict=True))

    def __sub__(self, b):
        return V(i - j for i, j in zip(self, b, strict=True))

    def __rmul__(self, c):
        return V(c * i for i in self)


def chart():
    base = rows()
    shifts = [None, *SHIFTS]
    tabs = {(s, n): projections(s, n) for s in shifts for n in (1, 2, 3)}
    keys = sorted(set().union(*base, *tabs.values()))
    by = defaultdict(list)
    atoms = set()
    for a, t in keys:
        for i in values(a, t):
            z = orbit((a, t, i))
            if admissible(z):
                by[a, t].append((i, z))
                atoms.add(z)
    ix = {z: j for j, z in enumerate(sorted(atoms))}
    assert (len(keys), len(ix)) == (60, 172)

    def zero():
        return V([0] * len(ix))

    def site(z):
        r = zero()
        r[ix[z]] = 1
        return r

    def raw(k, e=0):
        r = zero()
        for i, z in by[k]:
            r[ix[z]] += i**e
        return r

    # Subtract nonunit contributions in the scalar equations.
    v = {k: raw(k) for k in keys}
    for k, source, m in CHANGES:
        v[k] = v[k] - m * raw(source)
    eq = [sum((x * v[k] for k, x in row.items()), zero()) for row in base]
    for a, t in keys:
        eq.extend(
            (
                9 * raw((a, t), 1) + a * raw((a, t)),
                99 * raw((a, t), 2) - t * raw((a, t)),
            )
        )

    # All single-site harmonic rows, with no support deleted.
    def moment(s, n, h, d):
        axis = 252 + 9 * dot(h, times(GRAM, h))
        r = zero()
        for (a, t), ws in tabs[s, n].items():
            weights = Counter((3 if s is None else 1) * dot(w, h) for w in ws)
            for i, z in by[a, t]:
                r[ix[z]] += (1 + int(a != 0)) * sum(
                    m * harmonic(d, 9 * i + a + q, axis * 2 * n)
                    for q, m in weights.items()
                )
        return r

    for d in (2, 4, 6, 8, 10):
        for s in shifts:
            for h in ((0, 0, 0, 0), (1, 2, 3, 1), (1, -1, 1, -2)):
                a, b, c = (moment(s, n, h, d) for n in (1, 2, 3))
                if d == 2:
                    eq.extend((b + 48 * a, c + 195804 * a))
                else:
                    u, w = {
                        4: (151740, 192),
                        6: (-99180, -552),
                        8: (50220, 432),
                        10: (-22140, -312),
                    }[d]
                    eq.append(c - u * a - w * b)
    assert fmpq_mat(eq).rank() == 155
    D = 99 * (site((-4, 44, 2)) + site((-2, 34, -1)))
    return eq, {100 * a + t: w for (a, t), w in v.items()}, D


def identities(x, D):
    one = x[0]
    S = x[123] - 99 * one - 7 * x[14]
    E = x[339] - 231 * one - 22 * x[222] - S
    R = 4 * one - x[14]
    L = x[127] - x[16]
    A = x[18] + x[26] + x[337]
    B = x[16] + x[24] + x[125] + x[228]
    tests = {
        "site frequencies": D
        - (
            696 * x[18]
            + 288 * x[20]
            + 42 * x[26]
            + 576 * x[121]
            + 42 * x[127]
            + 174 * x[226]
            + 168 * x[230]
            + 34 * x[337]
            - 8988 * one
            - 1554 * x[16]
            - 78 * x[24]
            - 126 * x[125]
            - 414 * x[228]
            - 252 * x[14]
            - 156 * x[22]
        ),
        "three families": 2759184 * x[18]
        + 142056 * x[26]
        + 309680 * x[337]
        - (
            204390 * one
            + 337368 * x[20]
            + 62664 * x[24]
            + 209904 * x[125]
            + 885906 * x[222]
            + 19776 * x[232]
            + 370536 * x[333]
            + 213048 * x[335]
            + 20511 * x[446]
            + 22611 * E
            + 45024 * L
            + 19980 * R
            + 2432 * D
        ),
        "affine": 16 * x[16]
        + x[24]
        + 2 * x[125]
        + x[228]
        - (98 * one + 7 * x[14] + 2 * x[18] + 2 * x[226] + x[335] + x[444] + S),
        "joint": 33764 * (A + B)
        - (
            691810 * one
            + 22001 * x[14]
            + 7614 * x[20]
            + 32808 * x[24]
            + 32774 * x[26]
            + 31906 * x[125]
            + 19606 * x[226]
            + 27174 * x[228]
            + 6516 * x[333]
            + 5258 * x[335]
            + 28364 * x[337]
            + 5258 * x[444]
            + 261 * E
            + 1892 * S
            + 54 * L
        ),
        "price of 16": 272 * x[18]
        + 13 * x[26]
        + 34 * x[337]
        + 210 * x[16]
        - (
            3313 * one
            + 56 * x[14]
            + 67 * x[20]
            + 18 * x[22]
            + 5 * x[24]
            + 8 * x[127]
            + 40 * x[222]
            + 48 * x[226]
            + 28 * x[333]
            + 26 * x[335]
            + x[446]
            + 2 * E
        ),
        "joint without 16": 3958 * (A + B - x[16])
        + 35876 * x[16]
        - (
            327446 * one
            + 17297 * x[14]
            + 1692 * x[20]
            + 1973 * x[24]
            + 3738 * x[26]
            + 12 * x[127]
            + 7902 * x[226]
            + 721 * x[228]
            + 1448 * x[333]
            + 2941 * x[335]
            + 2758 * x[337]
            + 2941 * x[444]
            + 58 * E
            + 2193 * S
        ),
        "price of 18": 48 * x[26]
        + 88 * x[337]
        + 692 * x[16]
        + 960 * x[18]
        - (
            10332 * one
            + 299 * x[14]
            + 96 * x[20]
            + 20 * x[125]
            + 20 * x[127]
            + 208 * x[222]
            + 36 * x[226]
            + 80 * x[333]
            + 72 * x[335]
            + 9 * x[446]
            + 8 * E
            + 28 * S
        ),
        "joint without 16 or 18": 1584 * (A + B - x[16] - x[18])
        + 28032 * x[16]
        + 16464 * x[18]
        - (
            312642 * one
            + 13904 * x[14]
            + 2680 * x[20]
            + 552 * x[24]
            + 520 * x[26]
            + 480 * x[127]
            + 2934 * x[222]
            + 2968 * x[333]
            + 2904 * x[335]
            + 592 * x[444]
            + 289 * x[446]
            + 1616 * S
            + 97 * E
        ),
        "third group": 18 * x[18]
        + 9 * x[20]
        + 12 * x[121]
        + 2 * x[127]
        + 4 * x[230]
        - (
            63 * one
            + 7 * x[14]
            + 68 * x[16]
            + 4 * x[125]
            + 8 * x[226]
            + 2 * x[228]
            + x[232]
            + 3 * x[444]
            + S
        ),
    }
    return tests


def check():
    eq, x, D = chart()
    tests = identities(x, D)
    assert fmpq_mat(eq + list(tests.values())).rank() == 155
    # Independently verify the scalar step after substituting the site sum.
    base = rows()
    keys = sorted(set().union(*base))
    scalar = [[r.get(k, 0) for k in keys] for r in base]
    u = {100 * a + t: V(int(k == (a, t)) for k in keys) for a, t in keys}
    terms = identities(u, V([0] * len(keys)))
    row = terms["three families"] + 2432 * terms["site frequencies"]
    assert fmpq_mat(scalar).rank() == fmpq_mat(scalar + [row]).rank()
    print("Verified the scalar substitution")
    print("Verified", len(tests), "identities in the 172-column fixed-extension system")
    for numerator, denominator, want in [
        (691810, 33764, 164),
        (3313, 272, 98),
        (327446, 3958, 662),
        (10332, 88, 940),
        (312642, 1584, 1579),
    ]:
        assert (8 * numerator + denominator - 1) // denominator == want
    assert 8 * 204390 > 5 * 309680 and 8 * 98 > 48 * 16 + 2
    print("Integer bounds checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
