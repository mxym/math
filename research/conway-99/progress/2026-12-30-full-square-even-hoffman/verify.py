"""Exact elementary parts of the four-direction parity argument."""
from itertools import combinations
from collections import Counter
from math import comb
pat=Counter()
for pair in combinations(range(10),5):
    signs=set(pair)
    # Fix the first five-subset by relabeling just this abstract ten-set.
    j=[int(i<5)+int(i in signs) for i in range(10)]
    for X in combinations(range(10),4):
        w=[1-m-(i in X) for i,m in enumerate(j)]
        assert max(w)<=1
        if all(z%2==0 for z in w):
            I={i for i,z in enumerate(w) if z<0}
            assert len(I)==2 and I<=signs and I<=set(range(5)) and I<=set(X)
            assert sum(i<5 and i in signs for i in range(10))==2
            assert sorted(w)==[-2]*2+[0]*8
            pat[len(I)]+=1
assert pat=={2:100}
assert sum([4,4*2,4*5//2])==22 and 4+2*2+2+5==15
assert 22+26-2*15==18 and 22-15==7
caps=[]
for a in range(10):
  for b in range(10):
    z=86-6*a-8*b
    k=14-3*a-4*b
    assert 2*k==-7*(a+b)+4*18-44-(b-a)
    assert z==22+36+2*k
    if z<22+2*(9-b): continue
    assert a+b<=7
    if a and b and max(a,b)>5:continue
    if min(a,b)>=2 and max(a,b)>3:continue
    if a+b==7: assert min(a,b)==0
    if min(a,b): assert abs(b-a)<=4
    caps.append((a,b))
assert [x for x in caps if sum(x)==7]==[(0,7),(7,0)]
assert [22+18-2*t for t in (5,6,7)]==[30,28,26]
assert 86-8*7==30 and 22+14-4*7==8
assert 30+23-2*(14+4)==17 and 30+23+2*(-14+4)==33
assert 2079-(8316-7944)==1707
print('wing masks',comb(10,5)*comb(10,4),'even',pat[2],'; shell occupancy',len(caps),'; 4 distinct 230 receipts; dense full-square minimum',1707)
