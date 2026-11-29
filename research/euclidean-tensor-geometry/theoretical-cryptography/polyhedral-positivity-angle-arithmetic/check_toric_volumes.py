from fractions import Fraction as Q
from itertools import product
from random import Random


def clip(poly, level, sign):
    out = []
    if not poly:
        return out
    for p, q in zip(poly[-1:] + poly[:-1], poly):
        fp = sign * (sum(p) - level)
        fq = sign * (sum(q) - level)
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp / (fp - fq)
            out.append(tuple(a + t * (b - a) for a, b in zip(p, q)))
        if fq >= 0:
            out.append(q)
    return out


def area(poly):
    if len(poly) < 3:
        return Q(0)
    return abs(sum((x * v - y * u)
                   for (x, y), (u, v) in zip(poly, poly[1:] + poly[:1]))) / 2


def pieces(a, b, c):
    answer = Q(0)
    total = Q(0)
    count = 0
    for (i, (x, u)), (j, (y, v)) in product(
        enumerate([(Q(0), a), (a, Q(1))]),
        enumerate([(Q(0), b), (b, Q(1))])
    ):
        rectangle = [(x, y), (u, y), (u, v), (x, v)]
        for k, (p, q) in enumerate(
            [(Q(0), c), (c, Q(1)), (Q(1), 1 + c), (1 + c, Q(2))]
        ):
            measure = area(clip(clip(rectangle, p, 1), q, -1))
            count += measure > 0
            total += measure
            if (i + j + k) % 2 == 0:
                answer += measure
    assert total == 1
    return answer, count


def formula(a, b, c):
    def h(s):
        return (max(s, 0) ** 2 - max(s-a, 0) ** 2
                - max(s-b, 0) ** 2 + max(s-a-b, 0) ** 2) / 2
    return a + b + c - 2 * (a*b + a*c + b*c) + 4 * (h(c) + h(1+c) - h(Q(1)))


panels = cells = checks = 0
for m in range(3, 13):
    for ia, ib, ic in product(range(1, m), repeat=3):
        a, b, c = Q(ia, m), Q(ib, m), Q(ic, m)
        measured, count = pieces(a, b, c)
        assert measured == formula(a, b, c)
        panels += 1
        cells += count
        if a == b == c < Q(1, 2):
            assert measured == 3*a - 4*a*a
            checks += 1

rng = Random(620226)
families = even = odd = signed_frequencies = translations = 0
directions = [(1, 0), (0, 1), (1, 1), (2, 1), (1, -2), (2, 3)]
for _ in range(180):
    h = rng.randrange(1, 8)
    cut = [(rng.choice(directions), Q(j + 1, h + 2)) for j in range(h)]
    total = [sum(v[j] for v, _ in cut) for j in range(2)]
    integral = all(x % 2 == 0 for x in total)
    even += integral
    odd += not integral
    for signs in product([-1, 1], repeat=h):
        q = [sum(s*v[j] for s, (v, _) in zip(signs, cut)) for j in range(2)]
        assert all(c % 2 == 0 for c in q) == integral
        signed_frequencies += 1
    # Integer-lift sign of sin(pi * linear form), off its zero set.
    def label(x):
        ys = [sum(a*b for a, b in zip(v, x)) - theta for v, theta in cut]
        if any(y.denominator == 1 for y in ys):
            return None
        return sum(y.numerator // y.denominator for y in ys) % 2
    for _ in range(23):
        x = [Q(rng.randrange(199), 199), Q(rng.randrange(199), 199)]
        base = label(x)
        for j in range(2):
            translated = [x[k] + (j == k) for k in range(2)]
            b = label(translated)
            if base is not None:
                assert b == (base + total[j]) % 2
                translations += 1
            else:
                assert b is None
    families += 1

print("Independent clipping panels / open cells / equal small offsets:", panels, cells, checks)
print("Orientation families / periodic / antiperiodic / formal frequencies / shifts:",
      families, even, odd, signed_frequencies, translations)
