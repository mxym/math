"""Zhang, Yongxian. Exact support, pair and moment arithmetic only."""
from itertools import combinations
from math import comb
K=set(range(6)); edges=[{i,(i+1)%6} for i in K]
N=lambda x:{(x+1)%6,(x-1)%6}
for k in range(15):
    if k%2: assert k*(k-1)>=3*(k-1)
    else: assert k*(k-1)>=k
for q in (4,8):
    permitted=[e for e in range(q//2,comb(q,2)+1) if 2*q*(q-1)-2*e>=4*e+11*q]
    assert permitted==([] if q==4 else [4])
assert [r for r in range(6) if (42-7*r)%2==0]==[0,2,4]
valid=[]
for x,y in combinations(K,2):
    if all(len(N(z)&{x,y})==1 for z in K-{x,y}):
        valid.append((x,y))
        priv=K-{x,y}
        assert x not in N(y) and N(x)|N(y)==priv
        assert sum(e<=priv for e in edges)==2
assert valid==[(0,3),(1,4),(2,5)]
labels='xxyy'
remaining=sum(2-(u==v) for u in labels for v in labels)
outside=sum(6-a for a in (2,2))
assert (remaining,42-2-8-8,outside)==(24,24,8)
# Two distinct disjoint K choose a two-cycle pair, accounting separately for S and its complement
assert (72-6-(12*2+30))//4==3
assert 5*18-comb(5,2)*3==60>57
allowed=[]
for n4 in range(5):
 for n3 in range(10):
    n2=18-6*n4-3*n3
    n1=72-4*n4-3*n3-2*n2
    n0=57-n1-n2-n3-n4
    ns=n0,n1,n2,n3,n4
    if min(ns)<0:continue
    assert sum(ns)==57 and sum(j*n for j,n in enumerate(ns))==72
    assert n0+n3+3*n4==3
    if all(4*j<=10+n0 for j,n in enumerate(ns) if n):allowed.append(ns)
assert sorted(allowed)==[(2,39,15,1,0),(3,36,18,0,0)]
assert [d for d in range(6,15) if 24-2*d-6>=14-d-2]==[6]
print('PASS parity 4 empty / 8 four matching edges, three opposite pairs, 24+8>24')
print('PASS disjoint intersection three, five require 60>57, four profiles', sorted(allowed))
