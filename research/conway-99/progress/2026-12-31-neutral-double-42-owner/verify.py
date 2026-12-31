from itertools import combinations,product
from collections import Counter
from math import comb,isqrt

def verify():
 p=list(combinations(range(3),2));opened=[];total=0
 for n in range(0,43,2):
  for hi in product(range(2,isqrt(n)+1),repeat=3):
   for g in range(8):
    edges={e for i,e in enumerate(p)if g>>i&1};total+=1
    def ev(J):
     j=len(J);y=[hi[a]-3*(a in J)+sum(tuple(sorted((a,b)))in edges for b in J if b!=a) for a in range(3)]
     norm=n+21*j+2*j*j-14*sum(x in J and z in J for x,z in edges)-14*sum(hi[a]for a in J)
     return norm-11*j-sum(w*w-w for w in y)
    if min(ev(J)for j in (2,3) for J in combinations(range(3),j))>=0:opened.append((n,hi,g))
 assert opened==[(42,(2,2,2),0)]
 k=Counter()
 for m in range(512):
  rows=[(m>>(3*i))&7 for i in range(3)];cols=[sum((rows[j]>>i&1)<<j for j in range(3))for i in range(3)]
  deg=[x.bit_count()for x in rows+cols]
  if min(deg)<2 or any((a&b).bit_count()>2 for ls in (rows,cols)for a,b in combinations(ls,2)):continue
  e=m.bit_count();d2=30-e-sum(comb(a,2)for a in deg);d1=84-2*e-2*d2;key=e,93-d2-d1,d1,d2,60-7*e;k[key]+=1
 assert k=={(6,39,36,18,18):6,(7,36,44,13,11):18}
 assert 38+56-56==38 and 38+42-56==24 and 38+23-42==19 and 81+39-2*39==42
 print('PASS',total,'ordered height/graph checks;',opened,'; bipartite',sorted(k.items()))
if __name__=='__main__':verify()
