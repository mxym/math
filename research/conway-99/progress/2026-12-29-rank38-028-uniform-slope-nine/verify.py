from math import comb
from fractions import Fraction as F
def b(n):
 k,r=divmod(n,7);return 7*comb(k,2)+k*r
def tk(n,j):return j*n-7*comb(j+1,2)
assert all(14*(10*F(n*(n-7),14)-comb(n,2)+21)==3*(n-7)*(n-14)for n in (0,1,2))
assert all(14*(10*F(n*(n-7),14)-comb(n,2)+15)==3*n*n-63*n+210 for n in (0,1,2))
assert 3*17**2-63*17+210>0 and 6*17+3-63>0
assert (b(15),b(16))==(9,11)
for n in range(151):
 assert b(n)==max(tk(n,j)for j in range(151)) and 14*b(n)>=n*(n-7)
 for d in range(b(n),min(comb(n,2),148)+1):
  allpairs=comb(n,2)-d;left=min(allpairs,15+6*d+comb(d,2))
  assert allpairs<=21+9*d and left<=15+9*d
  if 7<=n<=14:assert (n-7)*(n+6)<=20*d
for cap in range(149):
 n=max(n for n in range(156)if b(n)<=cap)
 assert n<=7+cap and b(n+1)>cap
print('PASS: both exact slopes, all small exception ranges, all 149 local D maxima, and global Turan tangents.')
