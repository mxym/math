from itertools import combinations
from collections import Counter
import json
G=json.load(open('core18.json'));T=[sum(1<<t for t in v)for v in combinations(range(9),3)];VT={x:[i for i in range(9) if x>>i&1]for x in T}
allc=Counter();out=[]
for j,rows in enumerate(G):
 D={};K=Counter();cols=[sum(((rows[u]>>v)&1)<<u for u in range(9))for v in range(9)]
 for p in T:
  for q in T:
   a=sorted((rows[u]&q).bit_count()for u in VT[p]);b=sorted((cols[v]&p).bit_count()for v in VT[q])
   if a==b and a in ([2,2,2],[2,2,3]):D[p,q]=9-sum(a)
 for (p,q),k in D.items():
  for (r,s),l in D.items():
   if r<=p or p&r or q&s:continue
   t=511^p^r;u=511^q^s
   if t<=r or (t,u) not in D:continue
   kind=tuple(sorted((k,l,D[t,u])));K[kind]+=1;out.append((j,p,q,r,s,t,u))
 allc+=K;print(j,sorted(K.items()))
print(allc,len(out));json.dump(out,open('coreparts.json','w'),separators=(',',':'))
