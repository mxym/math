from itertools import product, combinations
from math import comb
from collections import Counter

def beta(n,k):
    q,s=divmod(n,k)
    return k*comb(q,2)+s*q

S=[p for p in product(range(7),repeat=6) if sum(x*x for x in p)%7==5]
assert len(S)==16856
assert len({min(u,tuple((-x)%7 for x in u)) for u in S})==8428
r=[i for i in range(7,52,7) if i>=14 and 104-2*i>=14]
assert r==[14,21,28,35,42]
fartri=[ds for ds in product([35,42],repeat=3) if 234-2*sum(ds)>=14]
assert fartri==[(35,35,35)]
for n in range(1,10):
    assert 26*n*n-70*comb(n,2)>=0 if n<=3 else 26*n*n-70*comb(n,2)<0
a=[(n,comb(n,2),comb(n,4),2*n*(7-n)) for n in range(1,7)]
assert [x[3] for x in a]==[12,20,24,24,20,12]
assert [z[1:3] for z in a[:5]]==[(0,0),(1,0),(3,0),(6,1),(10,5)]
for n in range(1,5):
    for D in product(r,repeat=comb(n,2)):
        s=26*n*n-2*sum(D)
        cnt=Counter(D)
        assert 14*(3*cnt[14]+2*cnt[21]+cnt[28]-cnt[42])==9*n*n-35*n+s
for n in (0,1,8428,100000):
    print(n, beta(n,8428), beta(n,16856), beta(n,25284))
print("PASS projective pools, long triples, all inverse Gram costs, global first moment")
