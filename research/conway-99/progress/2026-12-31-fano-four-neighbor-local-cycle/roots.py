from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
import sys
L=list(range(14));F={0,2,4,6};fps=list(combinations(F,2));H=[{0,2},{2,4},{4,6},{6,0}];ae=lambda a:a^1
R=[(a,b)for a,b in combinations(L,2)if b!=ae(a)];rp={p:i for i,p in enumerate(R)}
def pair(x,y):return rp[tuple(sorted((x,y)))]
def pos(s):return sum(1<<pair(x,y)for x,y in combinations(s,2))
def nopt(s):
 a,b,c=(2*p for p in range(7)if not {2*p,2*p+1}&s)
 return tuple(sorted(sum(1<<pair(x,y)for x,y in [(a^j,b^k),(a^j^1,c^l),(b^k^1,c^l^1)])for j,k,l in product(range(2),repeat=3)))
def sib(s):return {u^1 for u in s}
def m(s):return sum(1<<i for i in s)
S=[[s|set(t)for t in combinations(set(L)-F-sib(s),2)if t[0]^1!=t[1]] for s in H];counts=Counter();keys=set();knums=Counter()
def norm(xs):
 # labels of C4 cyclic, f fixed: test dihedral, then sort the remaining 3 pairs and endpoints
 ls=[F]+xs; v=[sum(1<<i for i in range(5)if u in ls[i])for u in range(14)]
 res=[]
 for rot in range(4):
  for sg in (1,-1):
   cv=lambda a:(a&1)+sum(2<<j for j in range(4)if a&(2<<((rot+sg*j)%4)))
   res.append(tuple(sorted(tuple(sorted((cv(v[2*i]),cv(v[2*i+1]))))for i in range(7))))
 return min(res)
def go(xs):
 i=len(xs)
 if i==4:
  k=norm(xs)
  if k in keys:return
  keys.add(k);counts['canonical']+=1
  P=pos(F)
  for ss in xs:P|=pos(ss)
  opts=[[x for x in nopt(ss)if not(P&x)]for ss in [F]+xs]
  def extend(q,used,N):
   if q==5:
    k=tuple([m(ss)for ss in [F]+xs]);knums[k]+=1
    if '--emit' in sys.argv:
     print([0,0,0,0,[[2*p,2*p+1]for p in range(7)],list(k),[[R[i]for i in range(84)if n>>i&1]for n in N]])
    return
   for x in opts[q]:
    if not x&used:extend(q+1,used|x,N+[x])
  extend(0,0,[]);return
 for t in S[i]:
  if any((t&ss)!=(H[i]&H[j])or (len(t&ss)==1 and not (sib(t-ss)&(ss-t))) for j,ss in enumerate(xs)):continue
  go(xs+[t])
go([]);print('counts',len(keys),len(knums),sum(knums.values()),file=sys.stderr)
