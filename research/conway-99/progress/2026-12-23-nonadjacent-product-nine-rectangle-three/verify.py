#!/usr/bin/env python3
from collections import Counter

B = (53,77,83,106,154,166,169,212)
def det(a):
    if len(a)==1:
        return a[0][0]
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))
def gram(k,h):
    return [[0 if i==j else (6 if i//2==j//2<h else 3)
             for j in range(k)] for i in range(k)]
assert det(gram(4,1))==-324 and det(gram(4,1))%7==5
assert all(det(gram(5,h))%7!=0 for h in (0,1))
assert 2**2*(-6**2)%7==3
assert {x*x%7 for x in range(7)}=={0,1,2,4}
for M in (B,tuple(sum(((b>>j)&1)<<i for i,b in enumerate(B)) for j in range(8))):
    counts=Counter()
    for z in range(8):
      for w in range(8):
        if M[z]>>w&1: continue
        Z=[j for j in range(8) if M[z]>>j&1]
        W=[i for i in range(8) if M[i]>>w&1]
        assert len(Z)==len(W)==4
        degrees=tuple(sorted(sum((M[i]>>j)&1 for j in Z) for i in W))
        counts[degrees]+=1
    assert counts=={(1,1,2,2):16,(1,2,2,2):16}
    print("all 32 nonedges:",counts)
assert 13*1+2*3==19
print("Gram determinants and 4×4 contact minima verified")
