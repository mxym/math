from itertools import product
from collections import Counter
# Each repeated true column is s; j=(Delta_x.s-2)/7. Norms and minima.
for d in [29,31]:
 good=[j for j in range(-5,6) if (d+23-2*(2+7*j)==0 or d+23-2*(2+7*j)>=22) and d+23+2*(2+7*j)>=28]
 assert good==([-2,-1,0,1] if d==29 else [-2,-1,0,1,2])
# Enumerate all bounded R multisets; only one row can have j=2.
def pools(r,total):
 from itertools import combinations_with_replacement
 for a in combinations_with_replacement(range(-2,3),r):
  if sum(a)!=total or a.count(2)>1:continue
  if 2 in a and sum(x for x in a if x<0)>-2:continue
  yield a
for c in range(-2,3):
 P=list(pools(10,10+c))
 if c>=0:assert P==([] if c>0 else [(1,)*10])
 if c==-1:assert P==[(0,)+(1,)*9]
 if c==-2:assert P==[(-2,)+(1,)*8+(2,),(-1,)+(1,)*9,(0,0)+(1,)*8]
print('one outer common: c>=1 has no distribution; c=0 forces R all 1; c=-1 forces 9 ones and one zero')
# For c=-1 each incidence with a common site costs three against four exclusive slots.
native_ET={(114,12),(115,12),(115,13),(116,13),(116,14),(117,14),(117,15),(118,14),(118,15),(118,16)}
survive=[]
for e,t in native_ET:
 for ji,jo,d0 in product(range(11),range(11),range(7)):
  v=e-100+ji+2*jo
  if v-d0>9 or 2*v-d0>24-3*(ji+jo):continue
  # The aggregate inequality forces both common-incidence totals to zero.
  assert ji==jo==0 and (e,t) in {(114,12),(115,12),(115,13)} and d0>=5
  if t>=12+max(0,d0+4-7):survive.append((e,t,ji,jo,d0))
assert not survive
print('one outer common: c=-1 ruled out by actual triangles through unique zero; only c=-2 remains')
assert list(pools(11,9))==[(-2,)+(1,)*9+(2,),(-1,)+(1,)*10,(0,0)+(1,)*9]
print('one/two outer common: only R-defects [0,0],[-1],[-2,2] from all unit values; in last case the +2 touches only the -2 inside R and has four separate outward -2 neighbors on the exclusive shores')
