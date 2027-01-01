"""Finite arithmetic checks for the 13-square extension lemma. Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import comb

if not __debug__:
    raise RuntimeError("assertions are required")

# At one weight-two edge ij the other eleven vertices have types (u,v).
# Enumerate all weak compositions of 11, not just the optimal ones.
def profiles(n, cells):
    if cells == 1:
        yield (n,)
    else:
        for first in range(n + 1):
            for rest in profiles(n-first, cells-1):
                yield (first,) + rest

types = list(product(range(3), repeat=2))
count = tight = 0
for a in profiles(11, 9):
    def total(test):
        return sum(k for k,(u,v) in zip(a, types) if test(u,v))
    d = 1 + total(lambda u,v:u==2)
    e = 1 + total(lambda u,v:v==2)
    z = total(lambda u,v:u==0)
    t = total(lambda u,v:v==0)
    x,y = d-z-4,e-t-4
    singles = total(lambda u,v:u+v==3)
    doubles = total(lambda u,v:u+v==4)
    score = singles + 2*doubles
    assert score >= 6 + x + y
    count += 1
    if score >= 6 and singles+doubles >= 4:
        # Minimal simultaneous demands: six singles, or one double and
        # four singles, or at least two doubles in a four-element selection.
        assert singles>=6 or (doubles>=1 and singles>=4) or doubles>=2
        continue
    assert x+y <= 0
    if x+y == 0:
        assert (singles,doubles)==(0,3) and d==4+t and e==4+z
    charge = Q(x,d)+Q(y,e)
    assert charge <= 0
    if not charge:
        assert x==y==0 and singles==0 and doubles==3
        assert not total(lambda u,v:(u==0 and v!=2) or (v==0 and u!=2))
        tight += 1
assert count == comb(19,8)

# Global wedge estimate and equality components.
for d in range(13):
    for z in range(13-d):
        assert d*(d-3-z)-6*(d-z-4) >= 4
sizes = [r*p for r in range(1,14) for p in range(2,14)
         if r*p<=13 and (p-2)*r==3]
assert sorted(sizes)==[5,9]
can = {0}
for j in range(1,14):
    if any(j-s in can for s in sizes):
        can.add(j)
assert 13 not in can

# Separate sharpness examples in the abstract weighted complete graph.
V = range(13)
def test(weight):
    w = [[0]*13 for _ in V]
    for i,j in combinations(V,2):
        w[i][j]=w[j][i]=weight(i,j)
    assert all(sum(row)==16 for row in w)
    scores = Counter()
    for i,j in combinations(V,2):
        if w[i][j]!=2: continue
        scores_here = [max(0,w[i][k]+w[j][k]-2) for k in V if k not in (i,j)]
        scores[sum(s>0 for s in scores_here),sum(scores_here)] += 1
    assert any(n>=4 and s>=6 for n,s in scores)
    return scores

def second(i,j):
    if i<5: return 2 if j<5 else 1
    if (i-5)//2==(j-5)//2: return 0
    return 1 if j-i in (1,7) else 2

a = test(lambda i,j: 2 if min(j-i,13+i-j)<=2 else 1)
b = test(second)
assert max(s for n,s in a)==6 and max(n for n,s in b)==4
print('local profiles',count,'zero charges among failures',tight)
print('component sizes',sorted(sizes),'sharpness',dict(a),dict(b))
print('PASS: 13-square arithmetic; no realization asserted')
