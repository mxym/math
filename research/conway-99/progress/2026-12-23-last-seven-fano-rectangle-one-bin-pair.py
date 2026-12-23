from itertools import combinations
from collections import Counter
X=range(7)
def aff(i,j):return(j-i)%7 not in (0,1,3)
def bm(a):return sum(1<<i for i in a)
F=(1<<14)-1
V={bm(x)|(bm(y)<<7)for x in combinations(X,4)for y in combinations(X,4)if sum(aff(i,j)for i in x for j in y)==7}
assert len(V)==28
S=V|{F^t for t in V};Z=Counter()
for t in V:
 rows=0
 for m in S:
  for n in S:
   a,b=m^t,n^t;c=F^a^b
   if not(0<a<b<c) or a&b or t^a^b not in S:continue
   masks=[a,b,c];assert sorted(x.bit_count()for x in masks)==[2,6,6]
   k=next(x for x in masks if x.bit_count()==2)
   assert(k&127).bit_count()==(k>>7).bit_count()==1 and (k&t in(0,k))
   Z[(2,6,6)]+=1;rows+=1
 assert rows==3
assert Z=={(2,6,6):84}
print('PASS 28 red splits; 84 nonempty three-axis decompositions, all 2+6+6; the 2-cell has equal signs on opposite shores.')
