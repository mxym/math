"""Exact arithmetic for the local contact cases, signed bounds, and native footprint."""
from itertools import combinations_with_replacement,product
from math import comb
if not __debug__:raise ValueError('run with assertions')
for k in range(1,5):
 assert 16*k*k>(2+k)*(4*k+4*comb(k,2))
twenty=[p for p in combinations_with_replacement(range(5),7) if sum(p)==20 and sum(comb(d,2)for d in p)<=19]
assert twenty==[(2,3,3,3,3,3,3)]
assert 10 not in {sum(d for d,b in zip(twenty[0],mask)if b)for mask in product(range(2),repeat=7)}
assert 24+22-2*10==26
native=[(p,n)for p in range(13)for n in range(13) if p+n<=10 and (p+n!=10 or min(p,n)==0) and not (p-n)%7]
assert max(p+n for p,n in native)==9
assert [(p,n)for p,n in native if p+n==9]==[(1,8),(8,1)]
assert [(p,n)for p,n in native if p+n==8]==[(4,4)]
assert {p-n for p,n in native}=={-7,0,7}
for h in range(-3,4):
 wings=6 if h==3 else 8
 assert 2*h+wings<=12
for p,q,r in product((0,1),repeat=3):
 if p+q+r>1:continue
 wings=(0 if p else 4-q-r)+(0 if q else 4-p-r)
 assert wings%2==p+q
 for u,v in product((-7,0,7),repeat=2):
  if abs(u)+abs(v)<=12 and (u+v-wings)%2==0:assert u*u+v*v==49*(p+q)
print('PASS: 4 small-shore tests; unique seven-slot profile and 128 subsets; 10 pure, 226 shift; native cap nine; two-companion mass <=12 and exact quadratic endpoint trace.')
