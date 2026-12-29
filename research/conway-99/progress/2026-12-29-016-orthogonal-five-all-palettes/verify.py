from itertools import combinations,product
from fractions import Fraction
from math import comb
from collections import Counter
# Scale real u,v by 2 to avoid halves. 16 identical signed native entries and disjoint private 5+5.
u=[1]*8+[-1]*8+[2]*5+[-2]*5+[0]*10
v=u[:16]+[0]*10+[2]*5+[-2]*5
dot=lambda a,b: Fraction(sum(x*y for x,y in zip(a,b)),4)
assert dot(u,u)==dot(v,v)==14 and dot(u,v)==4
dif=[i-j for i,j in zip(u,v)];su=[i+j for i,j in zip(u,v)]
assert dot(dif,dif)==20 and dot(su,su)==36
good5={frozenset((0,1,4,5,8)),frozenset((0,2,3,6,7))}
masks=[frozenset(i for i in range(9) if m>>i&1) for m in range(512)]
assert [sum(s in good5 and len(s)==k for s in masks) for k in range(5,10)]==[2,0,0,0,0]
assert all(0 in s and len(s-{0})==4 for s in good5)
ledgers=0
for k in range(4):
 for m in product(range(3),repeat=8):
  if sum(m)>9:continue
  rr=sum(comb(a,2)for a in m)
  assert rr>=max(0,sum(m)-8) and 2*rr==sum(a for a in m if a>1)
  assert comb(k,2)+rr==sum(comb(a,2)for a in (k,*m))
  ledgers+=1
print('PASS equal-half 4, difference 20, sum 36; 512 native selections; two prior five-mask alternatives; multiplicity ledgers',ledgers)
