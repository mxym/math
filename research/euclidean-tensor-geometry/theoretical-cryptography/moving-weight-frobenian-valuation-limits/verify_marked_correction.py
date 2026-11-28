#!/usr/bin/env python3
"""Exact marked convolution with collisions and an exceptional local factor."""
rays = ((0, 2), (1, 1), (2, 0))
zero = (0, 0, 0, 0, 0)
m = 5
weight = lambda a: a[0]+a[1]
add = lambda a, b: tuple(x+y for x, y in zip(a, b))
vectors = tuple(b+tuple(int(i == j) for j in range(3)) for i, b in enumerate(rays))
local = {
    2: {(1, 0), (0, 2), (3, 3)},    # fixed exceptional factor, no constant
    3: {(0, 0), *rays, (2, 2), (7, 0)},
    5: {(0, 0), rays[0], rays[2], (0, 3), (1, 3)},
    7: {(0, 0), rays[1], (2, 3), (3, 1)},
}

def mul(f, g, bound):
    z = {}
    for a, c in f.items():
        for b, d in g.items():
            e = add(a, b)
            if weight(e) <= bound:
                z[e] = z.get(e, 0)+c*d
    return {e:c for e, c in z.items() if c}

def residual(e):
    return tuple(e[i]-sum(rays[k][i]*e[2+k] for k in range(3)) for i in range(2))

def to_integer(p, e):
    return tuple(p**i for i in e)

def intmul(f, g, bound):
    z = {}
    for a, c in f.items():
        for b, d in g.items():
            e = tuple(x*y for x, y in zip(a, b))
            if e[0]*e[1] <= bound:
                z[e] = z.get(e, 0)+c*d
    return {e:c for e, c in z.items() if c}

npanels = nglobal = nnegative = 0
for bound in range(6, 12):
    DS = {(1,)*m: 1}
    RS = {(1,)*m: 1}
    HS = {(1,)*m: 1}
    for p, support in local.items():
        special = p == 2
        live = tuple(i for i, b in enumerate(rays) if not special and b in support)
        D = {e+tuple(int(i in live and e == b) for i, b in enumerate(rays)):1
             for e in support if sum(e) <= bound}
        B = {zero: 1}
        H = D
        for i in live:
            u = vectors[i]
            H = mul(H, {zero: 1, u: -1}, bound)
            B = mul(B, {tuple(k*x for x in u):1 for k in range(bound//2+1)}, bound)
        assert mul(B, H, bound) == D
        assert all(min(residual(e)) >= 0 for e in H)
        nnegative += sum(c < 0 for c in H.values())
        if not special:
            assert H[zero] == 1 and all(weight(e) > 2 for e in H if e != zero)
        if p == 3:
            # The same first coordinates arise by two different mark patterns.
            assert B[(2, 2, 0, 2, 0)] == B[(2, 2, 1, 0, 1)] == 1
            assert D[(2, 2, 0, 0, 0)] == 1 and (2, 2, 0, 2, 0) not in D
        cv = lambda f:{to_integer(p, e):c for e, c in f.items()}
        DS = intmul(DS, cv(D), 2**bound)
        RS = intmul(RS, cv(B), 2**bound)
        HS = intmul(HS, cv(H), 2**bound)
        npanels += 1
    G = intmul(RS, HS, 2**bound)
    assert G == DS
    assert len({e[:2] for e in G}) == len(G)
    assert all(c == 1 for c in G.values())
    nglobal += len(G)
print(f"local marked panels={npanels}; distinct global outputs={nglobal}; negative local terms={nnegative}")
print("projection collision retained in the baseline and cancelled; exceptional term included")
