"""Necessary 14-point side colored by the two other root flags, at s14,e5; label P1,P2 fixed, Q unordered."""
import itertools as it
from collections import Counter
def path(a,t):
 if not a:
  assert t==0
  return [(0,2),(1,3),(4,5),(6,7),(8,9),(10,),(11,),(12,),(13,)]
 if t==0:return [(0,2),(1,3),(4,5,6),(7,8),(9,),(10,),(11,),(12,),(13,)]
 return [(0,2,3),(1,4),(5,6),(7,8),(9,),(10,),(11,),(12,),(13,)]
def preg(a,t):
 cp=path(a,t);N=[set()for _ in range(14)]
 for p in cp:
  for u,v in zip(p,p[1:]):N[u].add(v);N[v].add(u)
 E=[(i,j)for i in range(14)for j in N[i]if j>i]
 pos=sum(1<<i for i in range(14)if len(N[i])==2)
 neg=sum(1<<i for i in range(14)if len(N[i])==0 or i<2)
 return cp,N,E,pos,neg
def bank(a,t):
 cp,N,E,pos,neg=preg(a,t)
 def sm(S):return sum(1<<i for i in S)
 Nm=[sm(x)for x in N];PP=3
 ksets=[]
 for S in it.combinations(range(2,14),5):
  b=sm(S)
  if any((x&b).bit_count()>2-(i in S)for i,x in enumerate(Nm)):continue
  ksets.append(b)
 K=set()
 for j,u in enumerate(ksets):
  for v in ksets[j+1:]:
   if (u&v).bit_count()>1:continue
   if any(len(N[i]-{0,1})> ((u>>i)&1)+((v>>i)&1)for i in range(2,14)):continue
   if any((u&v)>>(i)&1 and any(not((u|v)>>j&1)for j in N[i]-{0,1})for i in range(2,14)):continue
   if any((u&v)>>i&1 and (Nm[i]&v).bit_count()+(Nm[i]&u).bit_count()>2 for i in range(2,14)):continue
   # The two roots have five opposite-shore neighbors each and one known same-shore negative cap or positive role.
   # No Q root may have more than 1 common neighbor with a P root outside the root-star poles if the same wing, but wing alignment is a later orientation choice.
   pat=[(i+1 if i<2 else 0, (u>>i)&1,(v>>i)&1)for i in range(14)]
   def rep(s):
    return tuple(sorted(min(tuple(s[i]for i in p),tuple(s[i]for i in reversed(p)))for p in cp))
   K.add(min(rep(pat),rep([(y,vv,uu)for y,uu,vv in pat])))
 return sorted(K)
if __name__=='__main__':
 for a,t in [(0,0),(1,0),(1,1)]:
  K=bank(a,t);print(a,t,len(K),flush=True)
