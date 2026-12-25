from itertools import product
from math import comb
near=[v for v in range(-12,13,2)if v%7==0];assert near==[0]
for sign in [-1,1]:
 assert sorted(z+4*sign for z in range(-12,13,2)if (z+4*sign)%7==0)==sorted((0,14*sign))
assert 14**2!=7*14 and 198%7==2 and (9*4-99)%7==0
assert not any((2*a*a+2*b*b)%7==0 for a,b in product(range(7),repeat=2)if a or b)
assert 4*2-7==1
assert [(k,2*k*(14-2*k),12*k)for k in [2,4,6]]==[(2,40,24),(4,48,48),(6,24,72)]
assert 2*comb(6,2)==30 and [e for e in range(7)if e%4==2]==[2,6]
assert 2*6+2*6==24 and 72-24==48
assert -77==-11*7
# Verify recombination as a free symbolic linear identity by coefficient vectors.
# basis: 1,f,s,sigma*s,sigma*D_yz,D_gamma,D_b,b*1
lhs=(27,-2,-1,0,0,0,0,0)
ind=(104,-2,-1,-1,-1,1,-1,-1)
others=(-77,0,0,1,1,-1,1,1)
assert tuple(a+b for a,b in zip(ind,others))==lhs
print('PASS exact sign lift, both bipartite subcase obstructions, remaining six-point shape, and vector recombination')

