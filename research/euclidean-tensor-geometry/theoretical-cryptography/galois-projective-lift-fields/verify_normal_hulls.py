"""Enumerate the finite cyclotomic-radical group and phase stabilizers."""
from itertools import product
from math import gcd, isqrt, lcm, prod


def odd_primes(a):
    return [p for p in range(3, a + 1, 2)
            if a % p == 0 and all(p % k for k in range(2, 1 + isqrt(p)))]


def theta(a, u):
    """Sign on the positive square root of a squarefree positive integer."""
    ps = odd_primes(a)
    e = (a % 2 == 0) * ((u * u - 1) // 8)
    e += sum((p - 1) // 2 for p in ps) * ((u - 1) // 2)
    e += sum(pow(u % p, (p - 1) // 2, p) == p - 1 for p in ps)
    return e % 2


def case(q, pairs):
    ns = tuple(n for n, _ in pairs)
    n = lcm(*ns)
    ms = tuple(j // gcd(j, 2) for j in ns)
    assert all(q % j == 0 for j in ns)
    assert all(q % (a if a % 4 == 1 else 4 * a) == 0
               for j, a in pairs if j % 2 == 0)
    units = [u for u in range(q) if gcd(u, q) == 1]
    bits = {u: tuple(theta(a, u) if j % 2 == 0 else None
                     for j, a in pairs) for u in units}

    def valid(x, u):
        return all(z is None or y % 2 == z for y, z in zip(x, bits[u]))

    group = [(x, u) for x in product(*(range(j) for j in ns))
             for u in units if valid(x, u)]
    assert len(group) == len(units) * prod(ms)

    def mul(g, h):
        x, u = g
        y, v = h
        return tuple((a + u * b) % j for a, b, j in zip(x, y, ns)), u * v % q

    def inverse(g):
        x, u = g
        r = pow(u, -1, q)
        return tuple(-r * a % j for a, j in zip(x, ns)), r

    central = {g for g in group if all(mul(g, h) == mul(h, g) for h in group)}
    assert central == {(x, u) for x, u in group
                       if (u - 1) % n == 0 and all(2 * z % j == 0 for z, j in zip(x, ns))}
    steps = tuple(q // j for j in ns)
    if q ** len(ns) <= 2500:
        phases = range(q)
    else:
        phases = sorted({0, *(q // j for j in range(2, q + 1) if q % j == 0)})
    minima, direct = {}, 0
    for k in product(phases, repeat=len(ns)):
        stabilizer = []
        for u in units:
            v = tuple((1 - u) * t % q for t in k)
            if any(z % step for z, step in zip(v, steps)):
                continue
            x = tuple(z // step for z, step in zip(v, steps))
            if valid(x, u):
                stabilizer.append((x, u))
        hull = frozenset(h for h in stabilizer if h in central)
        assert len({u for _, u in stabilizer}) == len(stabilizer)
        expect = set()
        for u in units:
            if (u - 1) % n or any(2 * (u - 1) * t % q for t in k):
                continue
            if any(((u - 1) * m * t + (bit or 0) * (q // 2)) % q
                   for m, t, bit in zip(ms, k, bits[u])):
                continue
            expect.add(u)
        assert expect == {u for _, u in hull}
        if direct < 20:
            hs = set(stabilizer)
            assert {h for h in hs if all(mul(mul(g, h), inverse(g)) in hs for g in group)} == hull
            direct += 1
        size = len(group) // len(hull)
        minima.setdefault(size, set()).add(hull)
    best = min(minima)
    Mfix = {u for u in units if (u - 1) % n == 0
            and all(bit in (0, None) for bit in bits[u])}
    Ffix = {u for u in units if (u - 1) % n == 0
            and all(not bit or j % 4 != 0 for j, bit in zip(ns, bits[u]))}
    t = gcd(q & -q, *(u - 1 for u in Mfix))
    half = any((u - 1) % t for u in Ffix)
    qbase = t if half else 2 * t
    assert q % qbase == 0
    Tfix = {u for u in Mfix if (u-1)%qbase==0}
    tstar = gcd(q & -q, *(u-1 for u in Tfix))
    Vfix = {(tuple(0 for _ in ns), u) for u in Tfix}
    assert all(Vfix <= H and len(H) == 2 * len(Vfix) for H in minima[best])
    assert (sum((u-1)%tstar!=0 for u in Ffix)//len(Tfix)) << sum(j%4==0 for j in ns) == len(minima[best])
    gens = set().union(*minima[best])
    generated = {((0,) * len(ns), 1)}
    todo = list(generated)
    while todo:
        h = todo.pop()
        for g in gens:
            hg = mul(h, g)
            if hg not in generated:
                generated.add(hg)
                todo.append(hg)
    assert generated == central
    return len(group), len(central), len(phases)**len(ns), direct, tstar, best, len(minima[best])


def main():
    panels = [
        ('trivial', 4, ()),
        ('C2 sqrt2', 8, ((2, 2),)),
        ('C2 sqrt3', 12, ((2, 3),)),
        ('C2 sqrt5', 20, ((2, 5),)),
        ('C3', 12, ((3, 2),)),
        ('C6 sqrt3', 12, ((6, 3),)),
        ('C6 sqrt21', 84, ((6, 21),)),
        ('C10 sqrt5', 20, ((10, 5),)),
        ('C4 sqrt2', 16, ((4, 2),)),
        ('C4 sqrt5', 40, ((4, 5),)),
        ('C8 sqrt2', 16, ((8, 2),)),
        ('C4C2 sqrt5,2', 40, ((4, 5), (2, 2))),
        ('C4C2 sqrt6,3', 24, ((4, 6), (2, 3))),
        ('C6C2 sqrt3,2', 24, ((6, 3), (2, 2))),
        ('C12C2^2 sqrt5,2,3', 120, ((12, 5), (2, 2), (2, 3))),
    ]
    expected = [(1, 1), (2, 3), (2, 2), (2, 2), (6, 1),
                (6, 1), (12, 2), (20, 1), (8, 2), (8, 2), (16, 2),
                (8, 2), (8, 2), (12, 3), (48, 2)]
    for (name, q, pairs), answer in zip(panels, expected):
        result = case(q, pairs)
        assert result[-2:] == answer, (name, result, answer)
        print(name, *result)


if __name__ == '__main__':
    main()
