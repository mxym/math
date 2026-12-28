from itertools import combinations as cb, combinations_with_replacement as cwr, product
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path
P=Path(__file__).resolve().parent
dual=json.loads((P/'tariffs.json').read_text())
shapes=list(cwr(range(3),2))
triples=sorted((I,w)for I in cb(range(7),3)for w in product((0,1),repeat=2))
assert len(triples)==140
# Literal integer upper bound on induced edges among four vertices, with individually given degree capacities.
def mx(v):
 return max(sum(E)for E in product((0,1),repeat=6) if all(sum(E[j]for j,e in enumerate(cb(range(4),2))if i in e)<=v[i]for i in range(4)))
from functools import lru_cache
mx=lru_cache(None)(mx)
price=defaultdict(list);n=0;forms=0
for h in cwr(shapes,7):
 if sum(sum(x)for x in h)!=16:continue
 D=dual[''.join(str(z)for x in h for z in x)]
 d={int(i):Fraction(v)for i,v in D.items()}
 assert all(0<=z and 0<=i<=140 for i,z in d.items())
 for I in cb(range(7),4):
  for bits in product((0,1),repeat=3):
   t=(0,)+bits
   pos=tuple(h[i][b]for i,b in zip(I,t));neg=tuple(h[i][1-b]for i,b in zip(I,t));k,l=sum(pos),sum(neg)
   # Enumerate the two actual same-shore edge counts x,y internal to Q,M. One common pair of numbers applies to both possible signs.
   v=max(int(k-x+y==6)+int(l-y+x==6) for x in range(mx(pos)+1)for y in range(mx(neg)+1))
   tr=[(tuple(I[j]for j in J),tuple(t[j]^t[J[0]]for j in J[1:]))for J in cb(range(4),3)]
   assert d.get(140,0)+sum(d.get(triples.index(j),0)for j in tr)>=v
   forms+=1
 val=sum(v*(33 if i==140 else 1)for i,v in d.items())
 price[sum(x.count(2)for x in h)].append(int(val))
 n+=1
assert len(dual)==n==64 and forms==17920
s={k:max(v)for k,v in price.items()}
assert s=={2:33,3:33,4:40,5:40,6:40,7:38,8:38},s
print('PASS 64 link profiles, 17920 signed-pattern dual checks, compatible oriented 020s per epsilon and blind root:',dict(sorted(s.items())))
# For the full eleven-site blind population at ordinary epsilon, at most one link
# can contain a (2,2) edge (global e_H<=1 and lambda=1).
def oscore(d,j):
 vals=[int(sum(z*(33 if int(i)==140 else 1)for i,v in D.items()for z in [Fraction(v)]))for key,D in dual.items()if key.count('2')==d+2 and sum(key[i:i+2]=='22'for i in range(0,14,2))==j]
 return max(vals,default=-1000)
sc={j:[oscore(d,j)for d in range(7)]for j in range(2)}
print('degree-refined',sc)
M=[]
for e in (0,1):
 best=0;num=0
 for deg in cwr(range(7),11):
  if sum(deg)!=10+2*e or sum((3-2*d)**2-1 for d in deg)>80-56*e:continue
  if e==0 and deg.count(0)>5:continue # five edges and no cycles of size <=5
  for b in range(-1,11) if e else (-1,):
   v=[sc[int(i==b)][d]for i,d in enumerate(deg)]
   if min(v)<0:continue
   best=max(best,sum(v));num+=1
 M.append(best)
 print('E_high',e,'admitted degree/tip-cover ledgers',num,'max',best)
assert M==[371,372]
print('PASS at most 372 oriented compatible high-020s in aggregate per actual 016, hence 2232D rectangle events')
