#!/usr/bin/env python3
"""Independent convex-geometry and finite inverse-weight checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]


def minus(a,b):
    return (a[0]-b[0],a[1]-b[1])


def canonical(v):
    assert any(v)
    h = next(x for x in v if x)
    return tuple(Q(a)/h for a in v)


def hull(points):
    v = sorted(points)
    def chain(source):
        out = []
        for p in source:
            while len(out)>=2 and cross(minus(out[-1],out[-2]),minus(p,out[-1]))<=0:
                out.pop()
            out.append(p)
        return out
    if len(v) <= 1:
        return v
    return chain(v)[:-1]+chain(reversed(v))[:-1]


rng=Random(970219)
wide = line = origin = no_pole = 0
for _ in range(420):
    pp = (rng.randrange(-4,5),rng.randrange(-4,5))
    n = rng.randrange(1,10)
    if rng.randrange(3)==0:
        v = (rng.randrange(1,4),rng.randrange(-2,3))
        increments = [tuple(a*b for b in v) for a in
                      (rng.choice((-3,-2,-1,1,2,3)) for _ in range(n))]
    else:
        increments = [(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(n)]
        increments = [v for v in increments if v!=(0,0)]
    n = len(increments)
    directions = Counter(canonical(v) for v in increments)
    points = {tuple(pp[i]+sum(x*v[i] for x,v in zip(word,increments)) for i in range(2))
              for word in product((0,1),repeat=n)}
    poly = hull(points)
    D = len({Q(a,b) for a,b in points if b})
    projective = len({canonical(p) for p in points if any(p)})
    assert projective == D+int(any(a and not b for a,b in points))
    if len(directions)>=2:
        wide += 1
        assert len(poly)==2*len(directions)
        edges = list(zip(poly,poly[1:]+poly[:1]))
        selected = set(poly)
        for d,count in directions.items():
            candidates = [(u,v) for u,v in edges if canonical(minus(v,u))==d and cross(u,v)]
            assert candidates
            u,v = candidates[0]
            interior = [a for a in points if a not in (u,v)
                        and cross(minus(a,u),minus(v,u))==0
                        and all(min(i,j)<=k<=max(i,j) for i,j,k in zip(u,v,a))]
            assert len(interior)>=count-1
            for a in interior[:count-1]:
                assert a not in selected
                selected.add(a)
        assert len(selected)==n+len(directions)
        assert max(Counter(canonical(p) for p in selected if any(p)).values())<=2
        assert len(selected)<=2*(D+1)+1
        if all(b for a,b in points):
            no_pole+=1
            assert len(selected)<=2*D
        if (0,0) in points:
            origin+=1
    elif len(poly)==2 and cross(*poly):
        line+=1
        assert len(points)>=n+1 and len(points)==projective
        assert n<=D


def mul(a,b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def inverse_weight(E,d):
    # Lagrange on the squared denominator values, independently of the
    # proposed Euclidean-algorithm construction.
    C=[Q(0)]*len(E)
    for u in E:
        p=[Q(1)]
        for v in E:
            if v!=u:
                p=mul(p,[-v/(u-v),1/(u-v)])
        for j,a in enumerate(p):
            C[j]+=a/u**(d+1)
    assert all(sum(a*u**i for i,a in enumerate(C))*u**(d+1)==1 for u in E)
    return C


# Rows store (ratio, squared denominator, total multiplicity).
# A row with a positive squared denominator is realized by a pair of
# conjugate signs for sqrt(U); the even total power uses only rational U.
# Zero rows also include arbitrary chart numerators, which are irrelevant.
inverse_panels = no_denominator = 0
for t in range(75):
    ratios = [Q(2,3),Q(-5,4),Q(0),Q(1,2)][:1+rng.randrange(4)]
    squares = [Q(2),Q(3,2),Q(5),Q(16,9)][:1+rng.randrange(4)]
    rows = [(r,u,2*rng.randrange(1,6)) for r in ratios for u in squares if rng.randrange(3)]
    rows += [(Q(7),Q(0),2)]
    ratio_support = sorted({r for r,u,c in rows if u})
    E = sorted({u for r,u,c in rows if u})
    if not E:
        no_denominator+=1
        continue
    inverse_panels+=1
    d = len(ratio_support)
    G=inverse_weight(E,d)
    # True unweighted moments by independent grouping at ratio.
    expected = Counter()
    for r,u,c in rows:
        if u:
            expected[r]+=c
    for j in range(2*d+1):
        powers = [sum(c*r**j*u**(d+1+k) for r,u,c in rows) for k in range(len(G))]
        assert sum(g*p for g,p in zip(G,powers))==sum(c*r**j for r,c in expected.items())
print(f"PASS: {wide} convex-hull and {line} non-origin collinear fixtures, including {origin} origins and {no_pole} no-pole hulls; {inverse_panels} inverse-weight and {no_denominator} zero-denominator panels")
