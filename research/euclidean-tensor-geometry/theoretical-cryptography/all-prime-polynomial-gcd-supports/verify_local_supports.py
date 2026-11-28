#!/usr/bin/env python3
"""Reproduce capped exponent supports of the explicit simultaneous graft."""
from itertools import product

TARGETS = (2, 3, 7)
PRECISION = 4
OFFSET = {2: ((3, 2), (1, 0)), 3: ((2, 1), (0, 3)),
          7: ((1, 2), (0, 3))}
RAYS = (((2, 0), (1, 1)), ((0, 2),))
SELECTORS = (lambda w: 3528*w*w-1,
             lambda w: 72*w*w-1,
             lambda w: 72*w*w-1)

def clipped_v(n, p, k):
    j = 0
    while j < k and n % p == 0:
        n //= p
        j += 1
    return j

def signature(w, p, k):
    return tuple(clipped_v(f(w), p, k) for f in SELECTORS)

def gate_signature(p, t, u, k):
    z = pow(t, p-1, p**k)
    return tuple(clipped_v(a+p*u, p, k) for a in (z, 1-z))

def clipped(e, k):
    return tuple(min(j, k) for j in e)

def tuple_value(p, w, gates, ys, tag, k):
    e = [min(w[0], ys[i], int(tag == (0,0))*k) for i in range(2)]
    for q in TARGETS:
        for j, b in enumerate(OFFSET[q]):
            s = min(int(q == p), gates[j] if q == p else 0)
            for i in range(2):
                e[i] += s*b[i]
    if p == 7:  # at 2 and 3 the two local W-selectors are units
        for j, rays in enumerate(RAYS):
            tag_active = (tag == ((0,1), (1,0))[j])
            for y, v in zip(ys, rays):
                for i in range(2):
                    e[i] += min(w[j+1], gates[j], y, int(tag_active)*k)*v[i]
    return clipped(e, k)

def expected(p, k):
    if p != 7:
        return {clipped(o, k) for o in OFFSET[p]}
    return {clipped((1+2*u+v, 2+v), k)
            for u,v in product(range(k+1), repeat=2)} | {
                clipped((0, 3+2*u), k) for u in range(k+1)}

grid_cases = 0
cells = []
for p in TARGETS:
    for k in range(1, PRECISION+1):
        ws = {signature(w, p, k) for w in range(p**k)}
        gates = {gate_signature(p,t,u,k)
                 for t,u in product((0,1),range(p**(k-1)))}
        assert gates == {(i,0) for i in range(1,k+1)} | {
                         (0,i) for i in range(1,k+1)}
        if k <= 2:
            assert gates == {gate_signature(p,t,u,k) for t,u in
                            product(range(p**k),range(p**(k-1)))}
        if p != 7:
            assert ws == {(0,0,0)}
        else:
            assert all(w[0] == 0 for w in ws)
            assert all(any(w[i] == k for w in ws) for i in (1,2))
        exact = set()
        for w,g,y,tag in product(ws,gates,product(range(k+1),repeat=2),
                               product(range(p),repeat=2)):
            grid_cases += 1
            exact.add(tuple_value(p, w, g, y, tag, k))
        assert exact == expected(p, k), (p, k, exact)
        cells.append((p,k,len(exact)))
print("capped support panels, signature combinations:", len(cells), grid_cases)
print("precision 4 sizes:", [n for p,k,n in cells if k == PRECISION])
