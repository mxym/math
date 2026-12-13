"""Necessary local patterns, then literal six-word controls."""
from collections import Counter
from itertools import product
assert __debug__
hist=Counter()
def pat(y,w):return (y.bit_count()-1,tuple(sorted(t.bit_count()-1 for t in w)))
for y in range(1,8):
 for p in product(range(4),repeat=3):
  w=[7^y^sum(1<<i for i in range(3)if p[i]==j)for j in range(3)]
  if 0 in w:continue
  d,t=pat(y,w)
  assert 1<=d+sum(t)<=2*d+sum(t)<=4
  assert (d==2)+t.count(2)<=1
  hist[d,t]+=1
  if not (d%2 or any(a%2 for a in t)):
   assert (d==2)+t.count(2)==1 and sorted(p)==[0,1,2]
print('valid place patterns',sum(hist.values()),'types',len(hist))
for (d,t),n in sorted(hist.items()):print(d,''.join(map(str,t)),n)

F=(1<<21)-1
C=[0]+[F^(31<<(5*j))for j in range(3)]
def inspect(a,b):
 assert 0<=a<=F and 0<=b<=F and a.bit_count()%2==b.bit_count()%2==0
 assert (a^b).bit_count()==18
 typ=[];mark=contact=0
 for v in C:
  pair=sorted(((a^v).bit_count(),(b^v).bit_count()))
  assert pair in ([10,10],[10,12],[10,14],[12,12])
  typ.append((sum(pair)-20)//2)
  mark+=pair.count(14); contact+=pair.count(12)
 assert mark<=1<=mark+contact
 return (typ[0],tuple(sorted(typ[1:]))),mark
seen=set()
for line in open('examples'):
 a,b=map(int,line.split())
 key,m=inspect(a,b); assert key in hist and (key,m) not in seen
 seen.add((key,m))
assert seen=={(h,m) for h in hist for m in range(1+int(h[0]==2 or 2 in h[1]))}
print('literal controls',len(seen))
print('VERIFIED')
