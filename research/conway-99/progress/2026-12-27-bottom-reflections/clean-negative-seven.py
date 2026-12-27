"""Finite bookkeeping for the argument in clean-negative-seven.md."""
from collections import Counter
from itertools import product
from math import ceil

def G(mask):
    return tuple(sum((mask>>(2*i+j)) & 1 for j in range(2)) for i in range(2))+tuple(sum((mask>>(2*i+j)) & 1 for i in range(2)) for j in range(2))
dist=Counter((sum(x==2 for x in G(mask)),mask.bit_count()) for mask in range(16))
assert dict(dist)=={(0,0):1,(0,1):4,(0,2):2,(1,2):4,(2,3):4,(4,4):1}
for mask in range(16):
    deg=G(mask)
    if deg.count(2)==2:
        assert deg[:2].count(2)==deg[2:].count(2)==1 and deg.count(1)==2
unit={(t,j,18+t-j) for t in (1,2) for j in range(7,20) if 18+t-j>=8}
assert sorted(j for t,j,m in unit if t==1)==list(range(7,12))
assert sorted(j for t,j,m in unit if t==2)==list(range(7,13))
assert [max(e for e in range(7) if j*j-19*j+99-5*e>=8) for j in (10,11,12)]==[0,0,1]
non={(t,o,s,18+t+o-s//2) for t in (1,2) for o in ((1,2) if t==1 else (1,2,4)) for s in range(26,52,2) if 18+t+o-s//2>=8}
assert sorted(non)==[(1,2,26,8),(2,1,26,8),(2,2,26,9),(2,2,28,8),(2,4,26,11),(2,4,28,10),(2,4,30,9),(2,4,32,8)]
for t,o,s,m in non:
    if o==4:
        assert s-6<26 or s==32
    elif t==2:
        cost=s-5
        assert {21:(4,2),23:(5,4)}[cost][0]>{21:(4,2),23:(5,4)}[cost][1]
assert [(n+6)//7 for n in (79492,72500)]==[11356,10358]
print('PASS: 16 two-by-two graphs; 11 unit bins; eight nonunit bins; ceilings 11356/10358')