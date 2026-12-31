import json
from itertools import product,combinations
from collections import Counter
D=json.load(open('o22-4.json'))
J=json.load(open('glue22joint.json'))
def join(ii,k,a,s,t,allc):
 h=D[k][3];M=[]
 for i in range(22):
  M.append(s[i]|a[i]<<11 if i<11 else (t[i-11]<<11)|sum((r>>(i-11)&1)<<j for j,r in enumerate(a)))
 cap={(i,j):2-(M[i]>>j&1)-(M[i]&M[j]).bit_count()for i,j in combinations(range(22),2)}
 def pair(i,j,x,y):
  sq=(h>>list(combinations(range(4),2)).index((i,j)))&1
  u=set();v=set();tot=0
  for l,A in enumerate(x):
   for m,B in enumerate(y):
    if (A&B).bit_count()>2:
     if A!=B or (l<3)==(m<3)or l in u or m in v:return False
     u.add(l);v.add(m);tot+=1
  return tot<=2*sq
 hot=[];counts=Counter()
 for arm in product(*allc):
  if not all(pair(i,j,arm[i],arm[j])for i,j in combinations(range(4),2)):continue
  counts['base']+=1
  plus=[h for p in arm for h in p[:3]];minus=[h for p in arm for h in p[3:]]
  if len(set(plus))<len(plus)and any(plus.count(u)>1 and u.bit_count()>2 for u in plus):continue
  if len(set(minus))<len(minus)and any(minus.count(u)>1 and u.bit_count()>2 for u in minus):continue
  p=Counter(plus);m=Counter(minus);c=p|m;deb=Counter()
  for mask,n in c.items():
   for ij in combinations([i for i in range(22)if mask>>i&1],2):deb[ij]+=n
  if any(v>cap[ij]for ij,v in deb.items()):continue
  counts['pair']+=1;hot.append(arm)
 assert counts=={'base':2476} and not hot,counts
 print('whole 22 common neighbor',counts,flush=True)
 json.dump(hot,open('pairs28hot.json','w'),separators=(',',':'))
for j in J:join(*j)
