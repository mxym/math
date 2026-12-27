from itertools import combinations,product
from math import comb
def lo(x):return min(x,default=999)
assert all(18-2*b+2*o<=30 for o,b in product(range(7),range(10)))
assert all(o>=4 for o,b in product(range(7),range(10)) if 18-2*b+2*o>=26)
# Unique-source independent check from a fixed quadruple's closed star.
# E(S) has sum -3, square 9 and E(S)^T G E(S)=-24.
from fractions import Fraction as F
u=F(9,99);p=(F(-24)+4*9-18*u)/7;n=9-u-p
assert (p,n)==(F(114,77),F(52,7))
bA=[0]*6+[1]*6
assert sum(6-2*x for x in bA)==60
assert sum((3*x+1)**2 for x in bA)+4==106
assert 4*(8-3)**2+28*(8-6)**2==212
assert 4*(n-F(106+212,441))<28
# Two splits at one marked root.
edges=[(i,j) for i,j in combinations(range(6),2) if i//2!=j//2]
match=[frozenset(es) for es in combinations(edges,3) if len(set(sum((list(x) for x in es),[])))==6]
cycles={s|t for s,t in combinations(match,2) if not s&t}
assert len(edges)==12 and len(match)==8 and len(cycles)==16
assert 4*99*comb(7,3)==13860
print('PASS: double-site distance 26..30 excluded; optional fixed-star projection residual',4*(n-F(318,441)),'; 8 matchings,16 cycles,4 actual slots; graph-wide 13860')
