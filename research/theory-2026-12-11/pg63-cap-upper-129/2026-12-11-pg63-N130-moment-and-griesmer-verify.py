#!/usr/bin/env python3
from itertools import product
from math import comb
N=130
M=[comb(N,j)*(3**(7-j)-1)//2 for j in range(4)]
c=(36540,-3276,198,-6)
def f(h):return (45-h)*(h-28)*(h-29)
assert all(f(h)==sum(x*comb(h,j) for j,x in enumerate(c)) for h in range(131))
assert all(f(h)>=0 for h in range(46))
assert sum(x*y for x,y in zip(c,M))==-56670
ceil=lambda n,d:(n+d-1)//d
gb=lambda d,k:sum(ceil(d,3**i) for i in range(k))
assert gb(84,7)==130 and gb(29,6)==47 and gb(11,5)==19
print('N130 exact hmax<=45 moment contradiction',M,-56670)
