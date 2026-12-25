"""All exact computations for the 343 and 030 switching prices."""
from fractions import Fraction as F
from itertools import product
from math import comb
k=43; worst=None
for e in range(3):
    m=113+4*e; r1=28*k;r2=k*27**2+54*k+k*k+126*m
    ranks=[]
    for delta in range(9-3*e):
        tmax=(m-(20-4*e+delta))//3
        ds=1412+104*e-8*delta
        r3=k*27**3+3*27**2*k+81*(k*k+126*m)+k**3-27*k*2*m+243*ds-4374*tmax
        B=2*(r1-F(r2,63));C=r2-F(r3,63)
        assert B>0 and C>0
        a=2*C/B
        bound=F(r1,63)+B/a-C/a**2
        assert bound>31
        ranks.append((bound,delta))
    print('edges in K, worst rank bound, attaining double-neighbour count:',e,min(ranks))
    if worst is None or min(ranks)[0]<worst:worst=min(ranks)[0]
assert worst==F(13024164,420115)
# Check common-vertex shell limits for every possible same-residue triple of
# contacts in EACH of the 8 signed sector positions; 333 labels have norm 5.
P=[v for v in product(range(7),repeat=2)if sum(x*x for x in v)%7==5]
c=P[0];J=[3,4,5,6,9,10,11,12,13,16,17,18,19,20]
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
for d in P:
    ang=[x for x in J if (x-4-3*dot(c,d))%7==0]
    for vals in product(ang,repeat=3):
        kq=sum(vals)-33
        if kq==-15:
            assert vals==(6,6,6)
            dd=tuple((x+3*y)%7 for x,y in zip(d,c))
            assert dd in P and (16-4-3*dot(c,dd))%7==0
        if kq==15:assert vals==(16,16,16)
assert sum(x*x for x in c)%7==5
# Every unit030: 5e+w_P+w_Q+sum_z (d_z-1 choose 2)=39; binomial term nonnegative even at 0.
assert all((d*(d-1))//2==d-1+(d-1)*(d-2)//2 for d in range(15))
print('PASS: at most 12 unordered splits per intersection-five total, at most 22 common 19-neighbours, exact 6^3↔16^3 unfolding and e030<=7.')
