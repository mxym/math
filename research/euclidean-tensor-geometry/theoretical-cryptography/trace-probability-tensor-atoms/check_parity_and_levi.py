#!/usr/bin/env python3
"""Direct exact checks of hidden high-order dependence and trace Levi squares."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

def norm(W):
    m=sum(W.values()); return {w:F(x,m) for w,x in W.items()}
def marg(law,S):
    d=Counter()
    for w,c in law.items(): d[tuple(w[i] for i in S)]+=c
    return dict(d)
def ind(law,S,T):
    h=marg(law,S+T); a=marg(law,S); b=marg(law,T)
    return all(h.get(x+y,0)==c*d for x,c in a.items() for y,d in b.items())

# Every even-parity binary d-tuple induces d independent two-letter alphabets
# with internally dependent order. Check every lower-dimensional projection,
# and that no independent partition exists even though each pair is independent.
cube=0
for d in range(3,9):
    P=norm({u:1 for u in product(range(2),repeat=d) if not (sum(u)%2)})
    for k in range(d):
        for S in combinations(range(d),k):
            assert marg(P,S)=={u:F(1,2**k) for u in product(range(2),repeat=k)}
            cube+=1
            if not S: continue
            T=tuple(j for j in range(d) if j not in S)
            assert not ind(P,S,T)

# Four finite slots with arbitrary uneven rational laws. Build two differently
# indexed rank-one flattenings and check every supported four-slot cell; then
# show a correlated perturbation preserves one flattening and loses the other.
squares=components=0
weights=({0:7,1:3},{0:1,1:2,2:3},{0:2,1:9},{0:3,1:1,2:8,3:4})
for ws in product((0,1), repeat=4):
    p=[norm({i:w for i,w in D.items() if z==0 or i%2==0}) for z,D in zip(ws,weights)]
    f={u:p[0][u[0]]*p[1][u[1]]*p[2][u[2]]*p[3][u[3]] for u in product(*p)}
    assert ind(f,(0,1),(2,3)) and ind(f,(0,2),(1,3))
    for k in range(4): assert marg(f,(k,))=={(a,):b for a,b in p[k].items()}
    squares+=1; components+=len(f)
r=norm({(0,0,0,0):1,(0,0,0,1):2,(1,1,0,0):1,(1,1,0,1):2})
assert ind(r,(0,1),(2,3)) and not ind(r,(0,2),(1,3))
print("parity proper marginals / four-slot products / product cells:",cube,squares,components)
print("pairwise independence and one-flattening counterexamples: PASS")
