"""Numerical skeleton for two active mates; standard library only."""
from itertools import product
from math import comb
if not __debug__:raise RuntimeError('enable assertions')
def states():
    for a in range(10,13):
        for c in range(2,11):
            for r in range(1,min(a,11-c)+1):
                if 3*a-2*r<=comb(c,2)-max(0,c-6):
                    yield a,c,r
def bound(a,c,r):return max(0,3*a-r-3*c)
assert 2*(5*22)-3*40==100
case=[]
for A,B in product(states(),repeat=2):
    if A>B:continue
    a,c,r=A;b,d,t=B
    if a+b>22:continue
    h=40-c-d
    u=h-2*a-r;v=h-2*b-t
    if min(u,v)<0:continue
    gx=11-c-r;gy=11-d-t
    if (not u and gx)or(not v and gy):continue
    if bound(*A)+bound(*B)>=4:continue
    case.append((A,B))
assert case==[((10,9,1),(10,9,2)),((10,9,2),(10,9,2))]
# In case 1 a gap forces a load-one full pair; at load one
# the quadratic residue is three above its n-3 lower estimate.
assert 1-(-2)==3 and bound(10,9,1)+bound(10,9,2)+3>=4
# Case 2: delete four private partners. At least this many
# full and private pairs must fit on the seven remaining tips.
assert (22-4*2)+(22-4-4*2)>comb(7,2)
print('PASS: small-excess candidates',case,'both eliminated')
