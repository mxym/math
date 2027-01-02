from strips import *
from functools import lru_cache
from collections import defaultdict,Counter
orig=strips
@lru_cache(None)
def ex(e,p):
 E=layout(e,p);n=2*e-p;P=layout(2,1);L=(1,3,4,1,3,1,1,0)
 D={}
 for a,b in permutations(E,2):
  if len(set(a+b))!=4:continue
  m=[-1]*n
  for i in a:m[i]=1
  for i in b:m[i]=4
  rem=[k for k in range(n) if m[k]<0]
  for t in product(range(7),repeat=len(rem)):
   for i,j in zip(rem,t):m[i]=j
   if any(m.count(k)>L[k] for k in range(7)):continue
   edges=[tuple(sorted((m[i],m[j]))) for i,j in E]
   if (0,1) in edges or (0,4) in edges or any(edges.count(x)!=1 for x in [(1,1),(4,4)]):continue
   size=[[(m[i]&edge).bit_count()+(m[j]&edge).bit_count() for i,j in E] for edge in (3,6)]
   if any(max(w)>2 or w.count(0)!=1 for w in size):continue
   if not check(graph(3,n,P,E,m)):continue
   D[tuple(m)]=0
 return D
def partials(e,ls,t):
 n=e*2-len(ls);m=e*2-len(t)
 if min(n,m)<0:return []
 print("strips",e,ls,t,flush=True)
 ds=[(orig if s==0 else ex)(e,len(t))for s in ls]
 en=[(orig if s==0 else ex)(e,len(ls))for s in t]
 lookup=[defaultdict(list)for a in t]
 for arr,d in zip(en,lookup):
  for mstrip in arr:
   d[mstrip[:3*len(ls)]].append(mstrip)
 reps=[s for s in ds[0] if s[3*len(t):]==sum(sorted(tuple(sorted(s[i:i+2])) for i in range(3*len(t),m,2)),())]
 print("pk",*map(len,ds),*map(len,en),len(reps),flush=True)
 out=[]
 for a in reps:
  for b in ds[1]:
   if ls[0]==ls[1] and len(reps)==len(ds[0]) and a>b:continue
   terms=[lookup[j][tr(a[3*j:3*j+3])+tr(b[3*j:3*j+3])]for j in range(len(t))]
   for mm in product(*terms):
    bits=[x|(y<<3)for x,y in zip(a,b)]
    for j,vec in enumerate(mm):
     for v in range(3):
      for pos in range(6,n):bits[3*j+v]|=((vec[pos]>>v)&1)<<pos
    if check(graph(n,m,layout(e,2),layout(e,len(t)),bits)):out.append(tuple(bits))
 print("old",len(out),flush=True)
 return out
