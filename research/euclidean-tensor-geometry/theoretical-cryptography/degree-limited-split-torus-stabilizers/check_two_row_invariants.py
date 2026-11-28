#!/usr/bin/env python3
"""Expand all small two-row invariant monomials; compare with the full hull."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def compositions(d,r):
    if r == 1:
        yield (d,)
    else:
        for j in range(d+1):
            for rest in compositions(d-j,r-1):
                yield (j,) + rest


def det(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1)**j*x*det(tuple(tuple(row[k] for k in range(len(M)) if k!=j)
                                  for row in M[1:])) for j,x in enumerate(M[0]) if x)


def make(rng,r,W,J):
    I = tuple(tuple(Q(i==j) for j in range(r)) for i in range(r))
    out = [I]
    for signs in product((-1,1),repeat=r):
        out.append(tuple(tuple(Q(signs[i]*(i==j)) for j in range(r)) for i in range(r)))
    for j in range(r):
        for i in range(r):
            if i != j:
                out.append(tuple(tuple(I[s][t]+Q(2,3)*(s==i and t==j)
                                       for t in range(r)) for s in range(r)))
    for _ in range(12):
        z = tuple(Q(rng.choice((2,3,5)),rng.choice((1,2,3))) for row in W)
        diag = [prod(z[h]**W[h][j] for h in range(len(W))) for j in range(r)]
        out.append(tuple(tuple(diag[i]*(i==j) for j in range(r)) for i in range(r)))
    present = 0
    while present < 24:
        M = tuple(tuple(Q(rng.randrange(-2,3),rng.choice((1,2))) for j in range(r))
                  for i in range(r))
        if det(M):
            out.append(M)
            present += 1
    return list(dict.fromkeys(out))


def prod(values):
    u = 1
    for v in values:
        u *= v
    return u


def transform(e,M):
    r = len(M)
    out = {(0,)*(2*r):Q(1)}
    for j,power in enumerate(e):
        start,col = divmod(j,r)
        for _ in range(power):
            nxt = {}
            for k,v in out.items():
                for i in range(r):
                    if not M[i][col]:
                        continue
                    s = start*r+i
                    key = k[:s]+(k[s]+1,)+k[s+1:]
                    nxt[key] = nxt.get(key,Q(0)) + v*M[i][col]
            out = {k:v for k,v in nxt.items() if v}
    return out


rng = Random(83)
panels = (
     (((1,-1),),1), (((1,-1),),2), (((1,1),),4),
     (((0,1),),3), (((0,0),),1),
     (((1,1,-1),),4), (((1,-1,2),),3),
     (((1,-1,0),(0,0,1)),4), (((1,-2,4),),3),
     (((1,-1,0),(0,1,-1)),4),
)
cases = expansions = suite_hits = inactive_shears = fixed = 0
for W,D in panels:
    r = len(W[0])
    beta = tuple(b for t in range(1,D+1) for b in compositions(t,r)
                 if all(sum(bj*wj for bj,wj in zip(b,row)) == 0 for row in W))
    J = {j for b in beta for j,v in enumerate(b) if v}
    whole = [tuple(a)+tuple(x-y for x,y in zip(b,a)) for b in beta
             for a in product(*(range(v+1) for v in b))]
    suite = [b+(0,)*r for b in beta]
    for j in J:
        b = next(b for b in beta if b[j])
        suite.append(tuple(b[i]*(i==j) for i in range(r))+
                     tuple(b[i]*(i!=j) for i in range(r)))
    for A in make(rng,r,W,J):
        ok = all(A[i][j] == 0 for j in J for i in range(r) if i!=j)
        ok = ok and all(prod(A[j][j]**b[j] for j in J)==1 for b in beta)
        yes = [transform(e,A)=={e:Q(1)} for e in whole]
        check = [transform(e,A)=={e:Q(1)} for e in suite]
        assert ok == all(yes) == all(check)
        cases += 1
        expansions += len(yes)
        suite_hits += len(check)
        fixed += ok
        inactive_shears += ok and any(A[i][j] for i in range(r) for j in range(r) if i!=j)
assert inactive_shears > 0
print("panels / matrices / invariant expansions / suite expansions / fixed matrices / nondiagonal invisibility:",
      len(panels),cases,expansions,suite_hits,fixed,inactive_shears)
