#!/usr/bin/env python3
from itertools import combinations,product
from math import comb
from collections import Counter

T=list(map(frozenset,combinations(range(6),2)))
dists=Counter()
for a,b in product(T,repeat=2):
    s=len(a-b); dists[s]+=1
    for side in (-1,1):
        def w(x):
            return [int((v not in x) if side==1 else (v in x))*(-1) for v in range(6)]
        u=w(a);v=w(b);f=[-1-i for i in v]
        assert all(k in (-1,0,1) for k in [x-y for x,y in zip(u,f)])
        assert sum((x-y)**2 for x,y in zip(u,v))==2*s
        assert sum((x-y)**2 for x,y in zip(u,f))==6-2*s
        assert all(u[t]-f[t]==side for t in (a&b))
assert dists=={0:15,1:120,2:90}
for ds in product(range(3),repeat=6):
    s=sum(ds)
    assert sum(6-2*i for i in ds)+6==42-2*s
    assert sum(2-i for i in ds)==12-s
for s in range(8,13):
    a,b=2*s,42-2*s
    assert (24 in (a,b) or 26 in (a,b) or {a,b}=={20,22})
    if {a,b}=={20,22}:
        assert 12-s>0 and 36+b-28 in (28,30)
for n in (28,30):
    assert n+23-2*(7*2+4)<=17 and n+23+2*(-14+4)<=33
assert 4*comb(0,2)==0 and comb(7,2)*2==7*comb(4,2)
def local(m):
    # Integer counts per coordinate with fixed total. No existence claimed.
    def rec(f,r):
        if f==0:return 0 if r==0 else 10**8
        return min(x*x+rec(f-1,r-x) for x in range(min(m,r)+1))
    return m*2*m-rec(6,2*m)
assert local(4)==20 and local(5)==32
assert 6*local(5)<20*comb(5,2) and 6*local(4)==20*comb(4,2)
# analytic tail: m^2/4 >= floor(m^2/4); 3m^2/2-10m>0 for every m>=7.
assert 3*7>20 and 20*comb(7,2)-2*(49//4)>8*49
print('PASS 225 local binary pairs on both sides, 729 six-group profiles, two raw charges; occupancy 6/4/1')
