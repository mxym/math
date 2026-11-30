#!/usr/bin/env python3
"""Exact finite checks of the cut-slack and parity identities.

Only generated combinatorial fixtures; this is not a forward evaluator.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random


def cuts(v, es):
    for bits in product((0, 1), repeat=v):
        yield tuple(bits[i] ^ bits[j] for i, j in es)


def cycle_slacks(v, es):
    idx = {edge: i for i, edge in enumerate(es)}
    adj = [set() for _ in range(v)]
    for a, b in es:
        adj[a].add(b)
        adj[b].add(a)
    result = set()
    for root in range(v):
        stack = [(root,)]
        while stack:
            path = stack.pop()
            if len(path) >= 3 and root in adj[path[-1]] and path[1] < path[-1]:
                ids = [idx[tuple(sorted((a, b)))] for a, b in zip(path, path[1:] + path[:1])]
                for marks in product((0, 1), repeat=len(ids)):
                    if sum(marks) % 2:
                        c = [0] * len(es)
                        for i, b in zip(ids, marks):
                            c[i] = 1 - 2 * b
                        result.add((sum(marks) - 1, tuple(c)))
            for nxt in adj[path[-1]]:
                if nxt > root and nxt not in path:
                    stack.append(path + (nxt,))
    return sorted(result)


def evaluate(h, x):
    return h[0] + sum(a*b for a, b in zip(h[1], x))


def add_affine(h, k):
    return h[0]+k[0], tuple(a+b for a, b in zip(h[1], k[1]))


def literal(m, e, mark):
    return mark, tuple((1-2*mark) if i == e else 0 for i in range(m))


def make_grid(w, h):
    a = [(i-1, i) for i in range(w*h) if i % w]
    a += [(i-w, i) for i in range(w, w*h)]
    return sorted(a)


def graphs():
    yield 2, [(0, 1)]
    yield 3, [(0, 1), (0, 2), (1, 2)]
    yield 4, [(i, j) for i in range(4) for j in range(i+1, 4)]
    yield 4, make_grid(2, 2)
    yield 6, make_grid(3, 2)
    yield 7, [(0, 1),(0, 2),(1,2),(3,4),(4,5),(5,6)]


def verify_clipping():
    rr = Random(418062)
    configs = exact_partitions = huge_gaps = 0
    for v, es in graphs():
        m = len(es)
        xs = list(cuts(v, es))
        cycle = cycle_slacks(v, es)
        slacks = cycle + [literal(m, i, b) for i in range(m) for b in (0, 1)]
        assert all(evaluate(s, x) >= 0 for s in slacks for x in xs)
        for _ in range(25):
            x0 = rr.choice(xs)
            active = [s for s in slacks if evaluate(s, x0) == 0]
            assert active
            lam = [rr.choice((0, 1, 2, 4, 7, 10, 1 << 80)) for _ in active]
            L = 8
            lamb = [min(x, L) for x in lam]
            a, ab = (0, (0,)*m), (0, (0,)*m)
            for s, w, wb in zip(active, lam, lamb):
                a = add_affine(a, (w*s[0], tuple(w*x for x in s[1])))
                ab = add_affine(ab, (wb*s[0], tuple(wb*x for x in s[1])))
            assert evaluate(a, x0) == evaluate(ab, x0) == 0
            assert max(map(abs, ab[1])) <= len(active)*L
            gp, gpb = [], []
            for x in xs:
                p, pb = evaluate(a, x), evaluate(ab, x)
                assert p >= pb >= 0 and (p == pb or pb >= L)
                assert p == sum(w*evaluate(s, x) for w, s in zip(lam, active))
                gp.append(p)
                gpb.append(pb)
                configs += 1
                huge_gaps += p >= (1 << 80)
            # For base 1/2 compare exact rational enclosures. No huge shifts.
            k = 32
            a0 = sum((Q(1, 1<<x) for x in gp if x <= k), Q())
            b0 = sum((Q(1, 1<<x) for x in gpb if x <= k), Q())
            tail = len(xs)*Q(1, 1<<(k+1))
            assert a0 >= 1 and b0 >= 1
            assert 0 <= b0-a0 <= len(xs)*Q(1, 1<<L)
            assert b0 <= a0+tail+len(xs)*Q(1, 1<<L)
            exact_partitions += 1
    assert huge_gaps > 0
    return configs, exact_partitions, huge_gaps


def decompose(walk):
    """Project to simple cycles/backtracks with marks preserved."""
    vertices = [walk[0][0]]
    ss = []
    rs = []
    for a, b, r in walk:
        assert vertices[-1] == a
        if b not in vertices:
            vertices.append(b)
            ss.append((a, b, r))
        else:
            at = vertices.index(b)
            rs.append(ss[at:] + [(a, b, r)])
            ss = ss[:at]
            vertices = vertices[:at+1]
    assert len(vertices) == 1 and not ss
    return rs


def verify_projected_paths():
    v = 4
    es = [(i, j) for i in range(v) for j in range(i+1, v)]
    m = len(es)
    idx = {e:i for i, e in enumerate(es)}
    polys = set(cycle_slacks(v, es))
    allpaths, selected_backtracks = 0, 0
    stack = [((0, 0),)]
    while stack:
        p = stack.pop()
        if p[-1] != (0, 1):
            if len(p) <= 7:
                stack.extend(p+((i,t),) for i in range(v) for t in (0,1)
                             if i != p[-1][0] and (i,t) not in p)
            continue
        w = [(a, b, s^t) for (a,s),(b,t) in zip(p, p[1:])]
        esplit = decompose(w)
        assert sorted(sum(esplit, [])) == sorted(w)
        part = next(i for i,r in enumerate(esplit) if sum(x[2] for x in r)%2)
        s = (-1, (0,)*m)
        for a,b,r in w:
            s = add_affine(s, literal(m, idx[tuple(sorted((a,b)))], r))
        rhs = (0, (0,)*m)
        for j, block in enumerate(esplit):
            bit = j==part
            q = (-bit, (0,)*m)
            for a,b,r in block:
                q = add_affine(q, literal(m, idx[tuple(sorted((a,b)))], r))
            if bit:
                if len(block)==2:
                    assert q == (0, (0,)*m)
                    selected_backtracks += 1
                else:
                    assert q in polys
            rhs = add_affine(rhs,q)
        assert s == rhs
        allpaths += 1
    assert selected_backtracks
    return allpaths, selected_backtracks


def verify_signed_and_gadget():
    rr = Random(138609)
    graph_tests = parity_tests = 0
    for v, es in graphs():
        for _ in range(30):
            bets = [rr.choice((Q(1,5),Q(3,7),Q(1),Q(7,3),Q(21,5))) for _ in es]
            d = [(1-b)/(1+b) for b in bets]
            ans = sum((prod(b for b, y in zip(bets, x) if y) for x in cuts(v, es)), Q())
            polys = Q()
            for mask in product((0,1), repeat=len(es)):
                deg = [0]*v
                for rise,(i,j) in zip(mask, es):
                    if rise:
                        deg[i] ^= 1
                        deg[j] ^= 1
                if not any(deg):
                    polys += prod(b for b, y in zip(d, mask) if y)
            assert ans == (1<<v)*prod((1+b)/2 for b in bets)*polys
            graph_tests += 1
    for d in range(1, 11):
        for bits in product((0, 1), repeat=d):
            n = 0
            for start in (0,1):
                y = start
                for x in bits:
                    y = 1 ^ x ^ y
                n += start==y
            assert n == 2*(sum(1-x for x in bits)%2==0)
            parity_tests += 1
    return graph_tests, parity_tests


def prod(xs):
    z = Q(1)
    for x in xs:
        z *= x
    return z


def verify_ring_fixture():
    cases = []
    for m in (1, 2, 4, 8, 16):
        n = m*m
        e = set()
        for j in range(n):
            if j % m:
                e.add(tuple(sorted((j, (j-1) % n))))
            if j >= m:
                e.add(tuple(sorted((j, (j-m) % n))))
        grid = set(make_grid(m, m))
        assert e == grid and len(e) == 2*m*(m-1)
        for a,b in e:
            assert abs(a//m-b//m)+abs(a%m-b%m)==1
        cases.append(len(e))
    return cases


if __name__ == "__main__":
    print("integer-slack clipping", verify_clipping())
    print("two-layer projected paths", verify_projected_paths())
    print("rational signed expansion and Fisher local parity", verify_signed_and_gadget())
    print("ring-to-grid fixtures", verify_ring_fixture())
