from collections import Counter,defaultdict
from pathlib import Path
import json
deck=[53,77,83,106,154,166,169,212];A=[t<<8 for t in deck]+[sum(((r>>i)&1)<<j for j,r in enumerate(deck))for i in range(8)]
charts=[list(map(int,l.split()))for l in open('charts.txt')];sp=defaultdict(list)
for tt in open('splits.txt'):
 i,a,b=map(int,tt.split());sp[i].append((a,b))
S=Counter();cases=[];orig=0
full_source=json.load(open('full.json'))
for ii,(idx,bag)in enumerate(full_source):
 P,Q,*gg=charts[idx];mc=gg[:16];ext=[0]*11+list(bag);col=[*mc,*[(p&Q).bit_count()-(p&P).bit_count()for p in ext]]
 for xp,xn in sp[idx]:
  orig+=1;x=[0]*99
  for sign,k in [(1,xp),(-1,xn)]:
   h=[i for i,v in enumerate(mc)if v==sign]+sorted([i for i in range(16,99)if col[i]==sign],key=lambda i:ext[i-16])
   for j,i in enumerate(h):
    if k>>j&1:x[i]=sign
  assert sum(v*v for v in x)==14
  z=[]
  for v in range(16):
   ngh=[j for j in range(16)if A[v]>>j&1]+[16+j for j,m in enumerate(ext)if m>>v&1]
   nn=tuple(sum(x[j]==s for j in ngh)for s in (1,-1));z.append(nn)
   if x[v] and nn!=((0,4) if x[v]>0 else (4,0)):break
   if not x[v] and (nn[0]!=nn[1] or nn[0]>1):break
  else:
   cases.append((ii,xp,xn));continue
  S[x[v],nn]+=1
print(orig,'cases',len(cases),'raw',len(set(i for i,_,_ in cases)),'screens',S)
assert orig==311 and len(cases)==217 and len(full_source)==253
open('lives7.json','w').write(json.dumps(cases))
