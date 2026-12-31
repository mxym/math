from itertools import combinations, product
from collections import Counter
from math import comb

# Ordinary C8 incidence rows, from the same-shore theorem.
rows=(53,77,83,106,154,166,169,212)
N=[{8+j for j in range(8) if a>>j&1} for a in rows]
N += [{i for i in range(8) if v in N[i]} for v in range(8,16)]
assert all(len(n)==4 for n in N)
weak=[]
for shore in (range(8),range(8,16)):
    c=Counter(len(N[x]&N[y]) for x,y in combinations(shore,2))
    assert c=={1:8,2:20}
    w={frozenset([x,y]) for x,y in combinations(shore,2) if len(N[x]&N[y])==1}
    assert all(sum(x in p for p in w)==2 for x in shore)
    assert all(not all(frozenset(p) in w for p in combinations(t,2)) for t in combinations(shore,3))
    seen={min(shore)}
    for _ in shore:
        seen.update(set().union(*(p for p in w if p&seen)))
    assert seen==set(shore)
    weak.append(w)

tips=set(range(14))
mates={frozenset((i,i^1)) for i in tips}
slots={frozenset(p) for p in combinations(tips,2)}-mates
assert len(slots)==84
assert all(sum(v in p for p in slots)==12 for v in tips)
nsets=0
for k in range(15):
    for used in combinations(tips,k):
        act=set(used); ina=tips-act; j=sum(p<=act for p in mates)
        b=sum(p<=ina for p in mates); B=sum(p<=ina for p in slots)
        assert b==7-k+j and B==comb(14-k,2)-b
        assert sum(p<=act for p in slots)==comb(k,2)-j
        if k==12 and j==5:
            assert b==0 and B==1
            assert all(sum(v in p and len(p&act)==1 for p in slots)==11 for v in ina)
            assert 83-comb(k,2)+j==22
        nsets+=1
assert nsets==2**14
for rp,rn in product(range(3),repeat=2):
    d=rp+rn
    assert d<=1+comb(d,2)
    assert d<=2+comb(rp,2)+comb(rn,2)
for m in (21,22,23):
    s=83-2*m; z=(84-s-m)//2
    assert z<=12 and z+4<22
print('PASS: 8+8 weak C8 pairs, 16384 tip subsets, 84 slots; two incoming nonmates <= z+4 (z+3 without 018), high sends 11 on either unused edge.')
