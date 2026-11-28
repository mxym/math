"""Independent digit-sum, valuation-pivot and signed-semigroup checks."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from random import Random


def encoded(n, nx, clauses):
    c = len(clauses)
    r = n + c
    b = 3*r + 4
    p = [b**j for j in range(r+c+nx+1)]
    top = p[-1]
    zero_target = r*top + sum(p[:r]) + 3*sum(p[r:r+c])
    items = []
    for j in range(1, n+1):
        for chosen in (False, True):
            lit = j if chosen else -j
            check = p[r+c+j-1] if j <= nx and chosen else 0
            items.append(top + p[j-1] + check +
                         sum(cl.count(lit)*p[r+i] for i, cl in enumerate(clauses)))
    for i in range(c):
        items.extend(top + p[n+i] + t*p[r+i] for t in range(3))
    return items, r, zero_target, p[r+c:r+c+nx]


def test_digits():
    rng = Random(381)
    scenarios = [(2, 1, ()), (2, 1, ((),)), (2, 1, ((1,), (-1,))),
                 (2, 1, ((1, -1, 1),)), (2, 1, ((1, 2), (-1, 2)))]
    for _ in range(158):
        n = rng.choice((1, 2, 3, 4))
        nx = rng.randint(1, n)
        ls = [i for i in range(-n, n+1) if i]
        cl = tuple(tuple(rng.choice(ls) for _ in range(rng.randint(0, 3)))
                   for _ in range(rng.randint(0, 3)))
        scenarios.append((n, nx, cl))
    tested = qtrue = qfalse = 0
    for n, nx, cnf in scenarios:
        items, r, t0, powers = encoded(n, nx, cnf)
        # Every choice of r items, with repetition: no category or truth
        # constraints are built into this direct integer-sum test.
        sums = {sum(xs) for xs in combinations_with_replacement(items, r)}
        any_good_x = False
        for x in product((False, True), repeat=nx):
            def satisfied(y):
                bits = x + y
                return all(any(bits[abs(lit)-1] == (lit > 0) for lit in c) for c in cnf)
            direct = any(satisfied(y) for y in product((False, True), repeat=n-nx))
            target = t0 + sum(bit*pd for bit, pd in zip(x, powers))
            assert (target in sums) == direct
            any_good_x |= not direct
            tested += 1
        qtrue += any_good_x
        qfalse += not any_good_x
    return len(scenarios), tested, qtrue, qfalse


def val(a, p):
    if a == 0:
        return 1000
    a = abs(a)
    j = 0
    while a % p == 0:
        a //= p
        j += 1
    return j


def valfrac(q, p):
    return val(q.numerator, p) - val(q.denominator, p) if q else 1000


def res(q, p):
    return q.numerator*pow(q.denominator, -1, p) % p


def pivot_units(M, vv, p):
    r = len(M[0])
    N = [tuple(F(x, p**v) for x in row) for row, v in zip(M, vv)]
    pos = [([u], N[u][0]) for u in range(len(N))] if r == 1 else [
        ([u, v], N[u][0]*N[v][1]-N[u][1]*N[v][0])
        for u, v in combinations(range(len(N)), 2)]
    pivot, det = min((entry for entry in pos if entry[1]), key=lambda z: valfrac(z[1], p))
    if r == 1:
        E = [(row[0]/det,) for row in N]
    else:
        (a, b), (c, d) = (N[j] for j in pivot)
        E = [((x*d-y*c)/det, (-x*b+y*a)/det) for x, y in N]
    assert all(valfrac(x, p) >= 0 for row in E for x in row)
    R = [tuple(res(x, p) for x in row) for row in E]
    return any(all(sum(a*x for a, x in zip(row, t)) % p for row in R)
               for t in product(range(p), repeat=r))


def test_valuations():
    rng = Random(909)
    cases = direct = 0
    for p in (2, 3, 5):
        for _ in range(43):
            r = rng.choice((1, 2))
            s = rng.choice((1, 2))
            M = [tuple(int(i == j) for j in range(r)) for i in range(r)]
            M += [tuple(rng.randrange(-4, 5) for _ in range(r)) for _ in range(s)]
            rng.shuffle(M)
            # A unit rational M-minor means that integral outputs force
            # integral inputs. Exhaustion modulo p^2 now gives exactly
            # the valuation vectors supported in {0,1}.
            seen = set()
            for x in product(range(p**2), repeat=r):
                vv = tuple(val(sum(a*b for a, b in zip(row, x)), p) for row in M)
                if max(vv) < 2:
                    seen.add(vv)
            for vv in product(range(2), repeat=len(M)):
                got = pivot_units(M, vv, p)
                assert got == (vv in seen), (p, M, vv)
                cases += 1
                direct += got
    triangle = [(1, 0), (0, 1), (1, 1)]
    assert not pivot_units(triangle, (0, 0, 0), 2)
    assert pivot_units(triangle, (0, 0, 0), 3)
    return cases, direct


def test_scalar():
    guards = mixed = crt = 0
    for w0 in range(-5, 6):
        if not w0:
            continue
        for wi in range(-7, 8):
            bad = any(a != 0 and a+b != 0 and w0*a+wi*b == 0
                      for a, b in product(range(-9, 10), repeat=2))
            assert bad == (wi not in (0, w0))
            guards += 1
    for bs in product(range(-3, 4), repeat=3):
        if not min(bs) < 0 < max(bs):
            continue
        hits = {sum(b*x for b, x in zip(bs, xs)) for xs in product(range(27), repeat=3)}
        g = gcd(*bs)
        for base in range(-11, 12):
            divide = base % g == 0
            assert (-base in hits) == divide
            goodp = any(val(base, p) < min(val(b, p) for b in bs) for p in (2, 3, 5))
            assert goodp == (not divide)
            mixed += 1
    # Simultaneous local witnesses at primes 2 and 3, with an open real
    # patch excluding a one-sided component whose periods are positive.
    for lam in range(120, 160):
        x = 1 + 6*round(F(lam-1, 6))
        y = 6*round(F(3*lam, 12))
        assert F(7, 5) < F(y, x) < F(8, 5)
        assert (x+y) % 2 and (x+2*y) % 3
        assert y % x
        crt += 1
    return guards, mixed, crt


if __name__ == "__main__":
    print("quantified digit-sum scenarios/assignments/yes/no:", *test_digits())
    print("finite valuation patterns/realized:", *test_valuations())
    print("Boolean guards/mixed scalar memberships/CRT directions:", *test_scalar())
