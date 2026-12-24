"""Arithmetic replay of the weighted split-grid cover for actual mixed boxes."""
from fractions import Fraction as F
from math import floor
eta=F(49,3104);A=256*eta;c=F(65,16)
assert A==F(392,97)
# C(2)=49, C(4)=95 are unaveraged orthogonal sector capacities.
assert A*2*(2+c)==49 and A*4*(4+c)>=95
# eta*(28+16d)^2 <= A*d*(d+c) for all d>=6 iff
#  (c-7/2)d >=49/16, already true at d=6.
assert (c-F(7,2))*6>=F(49,16)
# In PG(3,7), a hyperbolic quadric has 64 rank-one 2x2 projective matrices:
# their row or column factor indexes each ruling, with 8 points on each generator.
v=[(1,t)for t in range(7)]+[(0,1)]
def outer(x,y):return tuple(a*b%7 for a in x for b in y)
grid=[{outer(x,y)for y in v}for x in v]+[{outer(x,y)for x in v}for y in v]
assert len(set.union(*grid))==64 and len({frozenset(s)for s in grid})==16
for i,g in enumerate(grid):
 assert len(g)==8 and sum(bool(g&h)for j,h in enumerate(grid)if i!=j)==8
assert all(sum(p in g for g in grid)==2 for p in set.union(*grid))
# X=64m+20D, Y=336m-21D exactly from sums 8D+2X=48D+128m and D+X+Y=400m.
for m,d in [(0,1),(1,0)]:
 X,Y=64*m+20*d,336*m-21*d
 assert d+X+Y==400*m and 8*d+2*X==48*d+128*m
def cap(m):return floor(25*A*m*(m+c))
assert cap(8)<11437<=cap(9) and cap(37)<157806<=cap(38)
print("PASS",[(m,cap(m)) for m in (8,9,37,38)])
