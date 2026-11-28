#!/usr/bin/env python3
"""Direct chart/pole enumeration and parsimonious decimal reduction checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def rank_solve(rows, columns):
    rows = [list(map(Q, row)) for row in rows]
    r = 0
    for j in range(columns):
        i = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        v = rows[r][j]
        rows[r] = [a/v for a in rows[r]]
        for i, row in enumerate(rows):
            if i != r and row[j]:
                v = row[j]
                rows[i] = [a-v*b for a,b in zip(row, rows[r])]
        r += 1
    return r, rows


def poly_eval(p, x):
    s = 0
    for a in reversed(p):
        s = s*x+a
    return s


def poly_roots(values):
    p = [Q(1)]
    for a in values:
        left = [-a*v for v in p]+[Q(0)]
        right = [Q(0)]+p
        p = [l+r for l,r in zip(left,right)]
    return p


def exact_catalogue(pairs, D, s):
    m = 2*D+2
    L = {(i,j): sum((s*a)**i*(s*b)**j for a,b in pairs)
         for i in range(m+1) for j in range(m+1-i)}
    P = [L[j,m-j] for j in range(2*D+1)]
    r, _ = rank_solve([[P[i+j] for j in range(D+1)] for i in range(D+1)], D+1)
    if r > D:
        return None
    if r:
        rank, R = rank_solve([[P[i+j] for j in range(r)]+[-P[i+r]]
                              for i in range(r)], r)
        assert rank == r
        C = [row[-1] for row in R]+[Q(1)]
    else:
        assert not P[0]
        C = [Q(1)]

    # Homogenized infinity test from mixed moments only.
    inf = sum(c*d*L[i+j+2,2*r-i-j]
              for i,c in enumerate(C) for j,d in enumerate(C))
    if not r:
        W = [Q(0)]
    else:
        # Trace of T^k in Q[T]/C by repeated companion multiplication,
        # computed without using the enumerated ratios.
        e = [[Q(i == j) for i in range(r)] for j in range(r)]
        tr = []
        for _ in range(2*r-1):
            tr.append(sum(col[j] for j,col in enumerate(e)))
            e = [[(col[j-1] if j else 0)-col[-1]*C[j] for j in range(r)] for col in e]
        rank, R = rank_solve([[tr[i+j] for j in range(r)]+[P[i]]
                              for i in range(r)], r)
        assert rank == r
        W = [row[-1] for row in R]
    return C, inf, P, W


rng = Random(390287)
panels = [[], [(0,0)], [(3,0),(-2,0),(0,0)], [(0,2),(0,-2),(3,0)],
          [(3,2),(-3,-2),(0,0),(2,0),(6,4),(4,4)],
          [(Q(1,2),Q(2,3)), (Q(3,2),2), (Q(-1,2),Q(-2,3)), (1,0)]]
for i in range(48):
    panels.append([(rng.randrange(-7,8), rng.randrange(-7,8))
                   for _ in range(rng.randrange(1,12))])
for pairs in panels:
    pairs = [(Q(a),Q(b)) for a,b in pairs]
    scale = 1
    for a,b in pairs:
        scale *= a.denominator*b.denominator
    wanted = sorted({a/b for a,b in pairs if b})
    expected = poly_roots(wanted)
    D = len(wanted)
    C, inf, P, W = exact_catalogue(pairs, D, scale)
    for z in wanted:
        assert poly_eval(W,z) == sum((scale*b)**(2*D+2) for a,b in pairs if b and a/b == z)
    assert C == expected and all(poly_eval(C,z) == 0 for z in wanted)
    assert inf == sum((scale*a)**(2*D+2) for a,b in pairs if not b)
    assert bool(inf) == any(a and not b for a,b in pairs)
    assert bool(P[0]) == bool(wanted)
    if D:
        assert exact_catalogue(pairs,D-1,scale) is None


def text_to_subset(n, clauses):
    cols = len(clauses)
    out = []
    for i in range(n):
        for v in (False,True):
            out.append(10**i + sum(sum(i == j and v == truth for j,truth in row)*10**(n+k)
                                      for k,row in enumerate(clauses)))
    for k in range(cols):
        out.extend((10**(n+k),2*10**(n+k)))
    return out, sum(10**i for i in range(n)) + 4*sum(10**(n+k) for k in range(cols))


def compare_count(n, clauses):
    weights,t = text_to_subset(n,clauses)
    exact = sum(all(any(bool(x[j]) == truth for j,truth in row) for row in clauses)
                for x in product(range(2),repeat=n))
    subset = Counter([0])
    for a in weights:
        nxt = subset.copy()
        nxt.update({s+a:c for s,c in subset.items()})
        subset = nxt
    assert sum(subset.values()) == 2**len(weights)
    assert subset[t] == exact
    L = t+sum(weights)+1
    defined = sum(c for s,c in subset.items() for y in range(2) if s-t+L*y)
    assert defined == 2**(len(weights)+1)-exact
    assert defined >= 2**len(weights)


compare_count(2, [[], [(0,True)]])
compare_count(2, [[(0,True),(0,True),(0,True)], [(1,True),(1,False)]])
for _ in range(48):
    clauses = [[(rng.randrange(3), bool(rng.randrange(2)))
                for _ in range(rng.randrange(1,4))]
               for _ in range(rng.randrange(1,4))]
    compare_count(3,clauses)
print("PASS: 54 direct real-chart, weighted-value and infinity panels, 50 exact decimal counting reductions and singleton-chart multiplicity checks")
