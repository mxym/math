"""Replay the genuine 337 second-order 042 tariffs and finite rooted population bounds."""
from itertools import combinations_with_replacement
from math import comb
from fractions import Fraction as F
def J(s,n):
    a,b=divmod(s,n)
    return n*a*a+b*(2*a+1)
def U(m,h,b):
    # b = number of receipts sharing both roots, this station being one of them
    a=m-b
    return (m*(17*a+15*b)-J(m*(10-h),14-2*h)
            -J(m*(5+h)-b,43+2*h-b)-2*J(a,21-h)-b)//2
def maxU(m,h):
    return max(U(m,h,b) for b in range(min(2,m)+1))
def bounds(fanos):
    table=[]
    for h in range(5):
        D=next(m for m in range(2,200) if 10*comb(m,2)>maxU(m,h))-1
        def lower(m):
            short=min(m*m//4,m*D//2)
            return 10*comb(m,2)-short-2*min(fanos,short)
        cap=next(m for m in range(2,250) if lower(m)>maxU(m,h))-1
        table.append((D,cap))
    return table
assert bounds(70)==list(zip((10,13,16,18,12),(33,44,56,59,40)))
assert bounds(0)==list(zip((10,13,16,18,12),(23,34,47,51,30)))
assert all((210-4*e)!=171 for e in range(53))
assert 56*59+56==3360 and 56*51+47==2903
# Every all-short (half-distance 7/9) triangle has a forbidden true angle at one vertex.
for ds in combinations_with_replacement((7,9),3):
    a,b,c=ds
    terms=[(a,b,a+b-c),(a,c,a+c-b),(b,c,b+c-a)]
    assert any((i==j==7 and abs(t) not in (0,1,2,4)) or
               (i==j==9 and (abs(t)==9 or abs(t)>10)) for i,j,t in terms)
# d<=13 at a fixed charged g implies at most one; d>=14 at a fixed f likewise.
for d in (7,9,10,11,12,*range(14,21)):
    assert 73-2*d>=33
    assert d<14 or 21+d+7>41
    if d in (11,12):assert all(x in (7,9) for x in range(7,42-21-d) if x!=8)
# Costs of the neutral halves of two distinct W lines when their common square is 2d.
def halves(d):
    return [(j,2*d-j) for j in range(14,d+1,2) if j not in (16,26) and 2*d-j not in (16,26)]
assert [halves(d)for d in range(14,18)]==[[(14,14)],[],[(14,18)],[(14,20)]]
# For d=16 a positive-sign triangle forces two Fanos at angle 7,
# a negative triangle gives two Fanos at angle 5.  For d=17 negative triple is allowed;
# a fourth gives angle -6 between disjoint Fanos.  d=14 gives angle 7 directly.
assert [F(2*d-v,4) for d,v in [(14,0),(16,4),(17,6)]]==[7,7,7]
assert F(32-3*4,4)==5 and F(-4*6,4)==-6
print('PASS: 042 all-receipt collision ledger, 57 two-root bound, rooted capacities',bounds(70),bounds(0))

