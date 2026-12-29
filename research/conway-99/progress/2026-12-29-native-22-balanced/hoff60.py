from itertools import product
from math import comb
from collections import defaultdict,Counter
from functools import lru_cache
def rawrows(r,k,idx,V,o,canonical):
 ans={}
 for (q,n),slots in V:
  z=0*o
  for i,j in product(slots,repeat=2):
   ct=tuple(canonical(q,n,{(0,1)},(i,j)))
   for w,c in [('W',344),('C',-343)]:
    if (1,w,ct)in idx:z+=c*r['atom'+str(idx[1,w,ct])]
  ans[q,n]=z
 return ans
def can(q,t,h):
 ans=[]
 for s in range(-16,17):
  for k in range((q+2*s)//9-1,(q+2*s)//9+3):
   a=q+2*s-9*k;n=t+2*s*h+22*s*s-22*k*q-44*k*s+99*k*k;z=h+22*s-22*k
   ans.append((n,abs(a),min(z,-z)if not a else z if a>0 else -z))
 return min(ans)
@lru_cache(None)
def sums(n,slots,b):
 D={(0,0)}
 for _ in range(n):D={(u+y,v+y*y)for u,v in D for y in slots if v+y*y<=b}
 return D
def scheme(V):
 ids={};eq={};allclasses=set();bad=set()
 for (q,n),slots in V:
  S=sums(22,tuple(slots),n);R=sums(77,tuple(slots),n)
  z=Counter()
  for h in range(-56,58):
   if (h-4*q)%7 or not any(u==-h and(-11*q+h,n-v)in R for u,v in S):continue
   if h*h*77+(h-11*q)**2*22>n*22*77:continue
   klass=can(q,n,h)
   z[klass]+=1;ids[q,n,h]=klass;allclasses.add(klass)
  eq[q,n]=z
 # Missing partners in any known raw shell must be removed.
 for (q,n),slots in V:
  for h in range(-66,66):
   if (q,n,h)not in ids:
    c=can(q,n,h)
    if c in allclasses:
     # Avoid accidental negative normal representative in orbit keys? can(q,n,h) identifies when (n,a,h) is congruent via integral exact translations.
     bad.add(c)
 return ids,eq,allclasses-bad
