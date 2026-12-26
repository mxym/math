from itertools import product
from math import comb
assert 12+23-2*7*2<11
assert all(6*m>2*comb(m,2) for m in range(1,7))
assert 19+23-2*(7*2+2)<14 and 19+23+2*(-7*2+2)<22
assert all(p+11>2*comb(p,2) for p in range(5))
assert 30+23-2*(7*2+4)<21 and 30+23+2*(-7*3+4)<33
assert 30+23+2*(-7*2+4)==33 and -2+3==1
ss=(21,25,27);tab=[[(30-s-t)//2 for t in ss] for s in ss]
assert tab==[[-6,-8,-9],[-8,-10,-11],[-9,-11,-12]]
print('PASS: neutral floor 14, charge-one floor 21, charge-two cost ≤30 unit, forbidden 3 × 3 ordinary products.')
