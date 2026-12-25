"""Exact finite ledgers; the two physical mother tables are the previously certified survivors."""
from itertools import combinations,product
from fractions import Fraction as F
from math import comb
from collections import Counter
pairs=list(combinations(range(6),2))
A=[5,4,11,3,10,11,11,3,3,3,11,4,4,4,12]
B=[5,4,11,3,10,18,4,3,3,3,4,4,11,4,12]
lab=[0,0,3,4,7,7]
def check(n,Btype):
    nv=dict(zip(pairs,n))
    at=lambda x,y: 33 if x==y else nv[tuple(sorted((x,y)))]
    circle=[(x,y)for x,y in product(range(7),repeat=2)if (x*x+y*y)%7==5]
    proj=lambda c:min(c,tuple(-x%7 for x in c))
    rs=[proj(circle[i])for i in lab]
    assert len(set(rs))==2
    c,d=set(rs);assert sum(x*y for x,y in zip(c,d))%7==0
    j3=[p for p,k in nv.items()if k==3]
    match=[z for z in combinations(j3,3)if len(set().union(*map(set,z)))==6]
    assert match==[((0,4),(1,5),(2,3))]
    p=match[0]
    states=[]
    for j,(r,s)in enumerate(p):
        assert rs[r]==rs[s]
        a,b=p[(j+1)%3]
        # v_j=-(r_a+r_b) on the other (j+1)-th 339
        h=22-at(a,r)-at(b,r);k=22-at(a,s)-at(b,s)
        assert h+k==14 and sorted((h,k))in ([0,14],[7,7])
        states.append(int(h!=k))
    assert sum(states)==1+Btype and 0 in states
    cuts=[]
    for C in combinations(range(6),3):
        if 0 not in C:continue
        D=tuple(i for i in range(6)if i not in C)
        triple=lambda s:tuple(sorted(at(*z)for z in combinations(s,2)))
        a,b=sorted([triple(C),triple(D)]);assert sum(a)==sum(b)
        if sum(a)==11:cuts.append((a,b))
    assert Counter(cuts)==Counter({((3,3,5),(3,4,4)):1})+Counter({((3,4,4),(3,4,4)):Btype})
    print('table','AB'[Btype], 'unique pure 339 matching',p,'unbalanced flags',states,'022 partitions',cuts)
check(A,0);check(B,1)
# Every choice of three splittings contains a balanced and an unbalanced one.
for X in product(({0},{1},{0,1}),repeat=3):
    if all(0<sum(bits)<3 for bits in product(*X)):
        assert {0} in X and {1} in X
# Six eight-subsets on each 30 and two cross-overlaps per pair: impossible.
assert 6*16-60>2*comb(6,2)
assert 5*16-60==2*comb(5,2)
for d in range(4):assert comb(d,2)>=2*d-3
# Exact check of all 512 bipartite graphs between three positive sites per field.
for mask in range(1<<9):
    e=mask.bit_count()
    deg=[sum((mask>>(3*j+i))&1 for i in range(3))for j in range(3)]
    for ev in range(4):
        demand=36+6*ev-3*e
        cap=10+6-ev-sum(comb(d,2)for d in deg)
        assert demand>cap
print('PASS all 512 three-by-three cross graphs: five unbalanced splittings impossible; max 4, weighted cap',4*13**2)
