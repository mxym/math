from itertools import permutations,product
from math import comb
from collections import Counter
def boards():
 out=set()
 u=(0,0,1,1,2,2)
 for v in set(permutations(u)):
  for l,k in permutations(range(6),2):
   if 0 in (u[l],v[l],u[k],v[k]):continue
   variants=[]
   for rev in [0,1]:
    vs,us,la,lb=(u,v,k,l) if rev else (v,u,l,k)
    for per in ((0,1,2),(0,2,1)):
     word=[(per[us[n]],per[vs[n]]) for n in range(6)]
     variants.append(tuple([word[la],word[lb]]+sorted(w for n,w in enumerate(word) if n not in [la,lb])))
   out.add(min(variants))
 return sorted(out)

groups=range(3);u=(0,0,1,1,2,2)
hist=Counter()
for v in set(permutations(u)):
 cuts=0
 for p in groups:
  ll=[l for l in range(6) if u[l]!=p and v[l]!=p];cuts+=len(ll)*(len(ll)-1)
 hist[cuts]+=1
print('labelled hist',dict(sorted(hist.items())),'cut orbits',len(boards()))
for hrow,hcol in product([0,1],repeat=2):
 r=[2,1];c=[2,1]
 # after zA double A, zB double B; remaining =3-1-1_{row=hrow} and 2-1-1_{...}
 r[hrow]-=1;c[hcol]-=1
 cnt=0;ds=[]
 for a,b,c1,d in product(range(3),repeat=4):
  rows=[[a,b],[c1,d]]
  if [sum(x) for x in rows]!=r or [a+c1,b+d]!=c:continue
  caps=[[2-(i==hrow)-(j==hcol) for j in [0,1]] for i in [0,1]]
  if any(rows[i][j]>caps[i][j] for i,j in product(range(2),repeat=2)):continue
  g=1
  for i,j in product(range(2),repeat=2):g*=comb(caps[i][j],rows[i][j])
  cnt+=g;ds.append(rows)
 print(hrow,hcol,cnt,ds)
assert hist=={36:1,24:12,16:3,18:16,14:24,10:24,6:10}
assert max(hist)==36 and sum(hist.values())==90 and len(boards())==26
