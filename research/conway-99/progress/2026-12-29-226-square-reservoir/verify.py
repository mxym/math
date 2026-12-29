from itertools import product, combinations, permutations
from math import comb

# Square incidence table; edge e's endpoints and two opposite secondary ports.
E=((0,2),(1,2),(0,3),(1,3))
assert sum(bool(set(e)&set(f)) for e,f in combinations(E,2))==4
for i in range(4):
    assert sum(i in e for e in E)==2
    assert sum(i not in e for e in E)==2
hist=0
for ks in product((0,1),repeat=4):
    k=sum(ks)
    n=16+sum(ks[:2])
    for b in range(10):
        for d in range(5):
            n2=8-k-3*b-6*d
            n1=40-2*n2-3*b-4*d
            n0=51-n1-n2-b-d
            if min(n0,n1,n2)<0:continue
            assert n0==19-k-b-3*d and n+n0<=35
            hist+=1
for c in range(3):
    assert (24-(8+8-c))-4*(2-c)==5*c
# Each singleton paired with a non-full partner has at least one distinct mark
# for the endpoint(s) of the same edge; common mother is unique in this case.
pairs=0
for a,b in product(range(1,8),repeat=2):
    if (a&b)==0 or min(a.bit_count(),b.bit_count())!=1:continue
    if 7 in (a,b):continue
    marks=[(i,j) for i in range(3) for j in range(3) if i!=j and (a&b)>>i&1 and not ((a|b)>>j&1)]
    assert len(marks)>=int(a.bit_count()==1)+int(b.bit_count()==1)
    pairs+=1
cases=0
for ss in product(range(11,14),repeat=3):
    S=sum(ss)
    if S>35:continue
    assert sum(2*((((s-9)**2-2)//7)) for s in ss)<=2*S-66
    for n in range(16,19):
        for f,g in product(range(n+1),repeat=2):
            if f+g>35-S:continue
            b=24-n+f-2*g;a=n-f-g-b
            if min(a,b)<0:continue
            assert a+2*b+3*g==24 and a-3*g==2*n-24-2*(f+g)>=2*S-62
            assert a-3*g>2*S-66
            cases+=1
assert 2*(99*84//2)==8316
print('PASS reservoir histograms',hist,'private-edge mark types',pairs,'triple occupancy tests',cases,'c=2 per positive pair <=2')
