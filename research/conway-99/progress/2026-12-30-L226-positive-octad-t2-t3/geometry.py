from itertools import combinations
from profiles import P
def first(d):
 t,C,fi,y=d
 fr=dict(zip(P,fi));far=sum(min(fr[m],fr[15^m])for m in (3,5,6))
 wings=sum(min(C[c][0],C[c+2][0],C[c][2],C[c+2][2])for c in (0,1))
 if far+wings<2*t-4:return 'II'
 far_masks=[m for m,z in zip(P,fi)for j in range(z)]
 for c,(tc,occ,ic,ones,_)in enumerate(C):
  V=list(occ)+[15^(1<<((c+2)%4))]*ic+[1<<i for i in range(4) for j in range(ones[i])];assert len(V)==10
  pairs=list(combinations(range(10),2));option=[[j for j,(x,y)in enumerate(pairs) if not m&(V[x]|V[y])] for m in far_masks];matched={}
  def rec(i,seen):
   for v in option[i]:
    if v in seen:continue
    seen.add(v)
    if v not in matched or rec(matched[v],seen):matched[v]=i;return True
   return False
  if any(not rec(i,set())for i in sorted(range(len(option)),key=lambda i:len(option[i]))):return 'wing'
 return 'open'
