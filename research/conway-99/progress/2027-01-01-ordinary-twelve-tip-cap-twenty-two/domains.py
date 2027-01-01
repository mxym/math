from itertools import combinations as C,permutations as pm
from functools import lru_cache
from collections import Counter
N=tuple(range(12));Z=(2,3,4,5);edge=lambda i,j:(i,j)if i<j else(j,i)
priv=dict(zip(C(Z,2),range(6,12)));anchor={tuple(sorted((0,p,i,j))):(0,p) for (i,j),p in priv.items()}
def colset(blocks):
 H={};bad=False
 for B,p in blocks.items():
  for e in C(B,2):
   t=int(e==p)
   if e in H and H[e]!=t:bad=True
   H[e]=t
 return H,bad
preH,bad=colset(anchor);assert not bad
@lru_cache(None)
def grp():
 out=[]
 for p in pm(Z):
  w=(0,1,*p,*(priv[edge(p[i-2],p[j-2])]for i,j in C(Z,2)))
  out.append(w)
 return out
def match(t):
 if not t:yield ();return
 for n in range(1,len(t)):
  e=t[0],t[n]
  if e in preH:continue
  for a in match(t[1:n]+t[n+1:]):yield tuple(sorted((e,)+a))
@lru_cache(None)
def domains():
 out=[];seen=set()
 for uv in C(range(2,12),2):
  for m in match(tuple(i for i in range(2,12)if i not in uv)):
   if m in seen:continue
   M={tuple(sorted(edge(w[i],w[j])for i,j in m))for w in grp()};seen.update(M)
   ma=min(M);act=tuple(q for q in range(2,12)if all(q not in e for e in ma))
   out.append((act,tuple(sorted(((0,1),)+ma))))
 return sorted(out)
if __name__=='__main__':O=domains();print(len(O),Counter(sum(w in Z for w in u)for u,m in O));print(O[:3])
