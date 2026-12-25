from math import comb
from itertools import combinations
def T(n,k):
 q,r=divmod(k,n);return n*comb(q,2)+r*q
def w(K,m):
 h=25-K
 return (K-19)*comb(m,2)-min(T(4,s)+2*T(12,8*m-s)+T(51-2*h,(9-h)*m+s)for s in range(4*m+1))
assert [w(23,i)for i in (2,3,4,5)]==[4,0,-4,-12]
assert [w(24,i)for i in (2,3,4,5)]==[5,3,2,-5]
for t in [26,28,30]:
 assert t==76-2*((76-t)//2)
 if t==28:assert 2*t+2*(t-28+21-7*4)==42
 if t==30:assert 2*t+2*(t-28+21-7*5)==36
pairs=list(map(set,combinations(range(4),2)))
from collections import Counter
h=Counter()
for sz in [3,4]:
 for p in combinations(pairs,sz):
  o=sum(not(a&b)for a,b in combinations(p,2));h[sz,o]+=1
  norm=30*sz+2*(2*o-5*(comb(sz,2)-o))+99-44*sz
  if sz==4:assert norm<=11
  elif o==0:assert norm==27
  else:
   assert o==1 and norm==41
   assert sorted(sum(v in a for a in p)for v in range(4))==[1,1,2,2]
   assert norm-14==27 and (norm-33)//2==4<2+2*2
print("PASS: K23/24 four-block floors and all small positive-pair graphs",dict(sorted(h.items())))
