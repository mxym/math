from itertools import combinations
from math import comb
R=[53,77,83,106,154,166,169,212]
assert sorted(a.bit_count() for a in R)==[4]*8
assert sorted(sum(v>>i&1 for v in R)for i in range(8))==[4]*8
pairs=[]
for i,j in combinations(range(8),2):
    m=R[i]&R[j]
    assert m.bit_count() in(1,2)
    if m.bit_count()==2:pairs.append((i,j,m))
assert len(pairs)==20
good=[]
for (i,j,a),(k,l,b) in combinations(pairs,2):
    if len({i,j,k,l})==4 and not(a&b) and not(a&(R[k]|R[l]))and not(b&(R[i]|R[j])):good.append((i,j,k,l,a,b))
assert not good
for m in range(25):
    price=comb(m,2)-m*m//4
    assert price>=max(0,m-2)
    assert (price==0)==(m<=2)
print('PASS physical 016: 20 actual candidate squares, all 190 unordered pairs, no induced 2C4')
print('PASS missing-018 implies two roots at most; per-signature 018 lower arithmetic m=0..24')
