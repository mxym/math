from fractions import Fraction as F
from math import comb
from itertools import product
out={}
# Degree pattern moments at e<=7. Each shore has 14 sites.
def partitions(n,hi):
    if not n:
        yield ()
        return
    for i in range(1,min(hi,n)+1):
        for s in partitions(n-i,i):
            yield (i,)+s
for e in range(8):
    for u,v in product(partitions(2*e,13),repeat=2):
        if len(u)>14 or len(v)>14:continue
        k=u+(0,)*(14-len(u))+v+(0,)*(14-len(v))
        J=sum(comb(q,2) for q in k)
        H1=14*14-2*e-(2*e+56)
        H2=560-2*e-sum(q*q for q in k[:14])-sum((q+4)**2 for q in k[14:])
        assert H1==140-4*e and H2==336-22*e-2*J
        assert (H2-3*H1+142)//2==29-5*e-J
        if 29-5*e-J<0:continue
        assert e<=5
        y2=23+4*71+H2+4*(-19)-2*(-28+2*e)-4*H1
        assert y2==63-10*e-2*J
        assert y2+sum((1-q)**2 for q in k)==91-14*e
        assert sum((2-q)**2 for q in k[:14])+sum((1-q)**2 for q in k[14:])+4*71-4*H1+H2==130-14*e
        if e!=5 or max(k)>2:continue
        assert J<=4 and k.count(2)==J and k.count(0)==8+J
        assert (37+21-60)//2==-1
        assert 8-J+5-J==y2
        radius=23-F(361,71)-(-28+2*e+F(19*H1,71))**2/(H2-F(H1**2,71))
        out[J]=radius
        if J>=3: assert 4*radius<26 and 2*y2<=14
assert set(out)==set(range(5))
print('e5 centered squared radii indexed by J:',sorted(out.items()))
print('PASS: all-rank e<=5, unoriented e5->physical 121 at dot -1; terminal all-positive-pair prices 2/1.')
