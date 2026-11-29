#!/usr/bin/env python3
"""Exact wild-tail cancellation and finite coprime orbit checks."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def pfree(n, p):
    while n % p == 0:
        n //= p
    return n


def tails():
    steps = ranks = inseparable = 0
    for p in (2, 3, 5, 7):
        for ell in (1, 2, 3, 4):
            q = p ** ell
            for cut in (1, 2, 3, 7, 17, 43):
                exps = [Fraction(-1, q)]
                for i in range(cut):
                    a = (1 + exps[-1]) / q
                    assert exps[-1] < a < Fraction(1, q - 1)
                    assert pfree(a.denominator, p) == 1
                    exps.append(a)
                got = Counter({q * a: 1 for a in exps})
                got.subtract({1 + a: 1 for a in exps})
                assert {a: c for a, c in got.items() if c} == {
                    Fraction(-1): 1, 1 + exps[-1]: -1}
                eta = Fraction(1, q - 1)
                assert q * eta == 1 + eta
                assert pfree(eta.denominator, p) == q - 1
                steps += len(exps)
        for dim in (1, 2, 4, 8):
            for depth in (1, 3, 12):
                seq = [tuple(-Fraction(1, p ** j) if i == k else Fraction(0)
                             for k in range(dim))
                       for i in range(dim) for j in range(1, depth + 1)]
                assert seq == sorted(set(seq))
                got = Counter({tuple(p * u for u in a): 1 for a in seq})
                got.subtract(seq)
                bdry = {}
                for i in range(dim):
                    unit = tuple(-1 if i == j else 0 for j in range(dim))
                    bdry[unit] = 1
                    bdry[tuple(Fraction(x, p ** depth) for x in unit)] = -1
                assert {a: c for a, c in got.items() if c} == bdry
                ranks += dim * depth
        for k in range(1, 17):
            for j in range(k + 1):
                shift = (p ** j) * Fraction(1, p ** k)
                assert (shift.denominator == 1) == (j == k)
                inseparable += 1
    return steps, ranks, inseparable


def group(p, choice):
    # Heisenberg p-group, with diagonal p'-automorphisms. A group
    # element is (x,y,z,a,b) and a,b act by (a*x,b*y,a*b*z).
    identity = (0, 0, 0, 1, 1)
    primitive = {2: 1, 3: 2, 5: 2}[p]
    if choice == 0:
        dsteps = [(1, 1)]
    elif choice == 1:
        dsteps = [(primitive, primitive)]
    elif choice == 2:
        dsteps = [(primitive, 1)]
    else:
        dsteps = [(primitive, 1), (1, primitive)]
    ds = [(0, 0, 0, a, b) for a, b in dsteps]
    delta = {(1, 1)}
    queue = [(1, 1)]
    for a, b in queue:
        for c, d in dsteps:
            h = (a * c % p, b * d % p)
            if h not in delta:
                delta.add(h)
                queue.append(h)
    pure = [(*z, 1, 1) for z in product(range(p), repeat=3)]
    full = [(*z, *d) for z in product(range(p), repeat=3) for d in sorted(delta)]
    def mul(g, h):
        x, y, z, a, b = g
        w, v, u, c, d = h
        return ((x + a*w) % p, (y + b*v) % p, (z + a*b*u + x*b*v) % p,
                a*c % p, b*d % p)
    return identity, mul, full, pure, ds, sorted(delta)


def orbit_partition(n, actions):
    todo = set(range(n))
    orbs = []
    index = {}
    while todo:
        v = min(todo)
        todo.remove(v)
        queue = [v]
        index[v] = len(orbs)
        for u in queue:
            for f in actions:
                w = f[u]
                if w in todo:
                    todo.remove(w)
                    queue.append(w)
                    index[w] = len(orbs)
        orbs.append(queue)
    return orbs, index


def coset_case(p, data, gen):
    identity, mul, full, pure, dst, delta = data
    sub = [identity]
    H = {identity}
    for u in sub:
        for g in gen:
            x = mul(u, g)
            if x not in H:
                H.add(x)
                sub.append(x)
    maps = {}
    reps = []
    for g in full:
        if g not in maps:
            for h in sub:
                maps[mul(g, h)] = len(reps)
            reps.append(g)
    assert len(maps) == len(full) == len(reps) * len(sub)
    def action(g):
        return [maps[mul(g, h)] for h in reps]
    ps = [action((1, 0, 0, 1, 1)), action((0, 1, 0, 1, 1))]
    ds = [action(g) for g in dst]
    po, pi = orbit_partition(len(reps), ps)
    mixes = pfree(len(reps), p)
    assert len(po) == mixes
    oo, oi = orbit_partition(len(reps), ds)
    lengths = {len(o) for o in oo}
    assert min(lengths) == mixes
    assert all(d % mixes == 0 and len(delta) % d == 0 for d in lengths)

    # Independently check the fixed points of the block stabilizer, not
    # just the global orbit minimum. Stabilizing one block stabilizes all.
    all_delta = [action((0, 0, 0, a, b)) for a, b in delta]
    fix_block = [f for f in all_delta if pi[f[po[0][0]]] == 0]
    assert len(fix_block) * mixes == len(delta)
    for i, y in enumerate(po):
        assert all(pi[f[y[0]]] == i for f in fix_block)
        assert any(all(f[v] == v for f in fix_block) for v in y)
    return len(reps), mixes, len(lengths) > 1


def orbits():
    rng = Random(30713)
    cases = points = blocks = varied = 0
    for p in (2, 3, 5):
        for choice in range(4):
            data = group(p, choice)
            _, _, full, pure, dst, delta = data
            ds = [(0, 0, 0, a, b) for a, b in delta]
            fixtures = [[], dst, pure[:1], [*dst, (1, 0, 0, 1, 1)]]
            for k in range(10):
                fixtures.append([*rng.sample(pure, k % 3), *rng.sample(ds, k % 2),
                                 *rng.sample(full, (k // 2) % 3)])
            for gen in fixtures:
                n, d, v = coset_case(p, data, gen)
                cases += 1
                points += n
                blocks += d
                varied += v
    return cases, points, blocks, varied


def main():
    print("Wild exact cancellation terms / high-rank terms / inseparability checks:", *tails())
    print("Semidirect coset actions / points / wild orbits / unequal tame orbit sizes:",
          *orbits())


if __name__ == "__main__":
    main()
