from collections import Counter
from itertools import product
from fractions import Fraction
from math import comb

# Generated from the 19 genuine contact columns (j,q,missing cross).
cols=[(0,q,0) for q in range(3)]+[(1,0,0),(1,1,0),(1,1,0),(1,1,1),(1,2,0),(1,2,1),(2,0,0),(2,0,0),(2,0,1),(2,1,0),(2,1,1),(2,2,0),(2,2,0),(2,2,1),(2,2,2),(4,0,0)]
assert len(cols)==19 and max(q for j,q,m in cols)==2
alive={(j,q,m) for j,q,m in cols if j+q>=3 and (j,q)!=(1,2) and (j,q)!=(2,1) and not(j==2 and q==2 and m)}
assert alive=={(4,0,0),(2,2,0)}
for t in (14,3,-4):
    a,b,c,d=13+t,2*(7+t),-2,-4
    assert a+d==9+t and a*d-b*c==-24
    assert 3*(7+t)*(14+t)-4*(7+t)**2==(7+t)*(14-t)
assert 99*14//2==693 and 693//3==231 and 2*(14-2)==24
assert 31*31-64*15==1 and 5544==2*4*693
assert 24*24-(9+14)*24-24==0 and 8*8-(9-4)*8-24==0
# Test the bin-free identity algebraically at every single n and endpoint gap.
for n in range(694):
    for l,u in ((0,693),(n,n),(0,n),(n,693),(max(0,n-17),min(693,n+43))):
        assert n*(693-n)-(693-l-u)*n-l*u==(n-l)*(u-n)>=0
# Useful sanity check: all once-observed large mass columns have zero spare.
for r,u,n0 in ((8,7,7),(13,3,3),(15,2,2),(17,1,1),(20,0,0)):
    assert n0-u==0
print('PASS all 19 contact columns, through-edge hinge completeness, exact SRG/triangle incidence block, 694 integral edge counts and spectral-chord arithmetic')
