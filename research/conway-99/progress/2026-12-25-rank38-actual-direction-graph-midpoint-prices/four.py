from itertools import product,combinations
from collections import Counter
Z=list(product((-1,1),repeat=4))
def calc(w):
 profiles=set()
 for u in product((-1,1) if w==21 else (0,),repeat=6):
  for h in range(-w,w+1):
   V=[w+sum(a*z[i]*z[j] for (i,j),a in zip(combinations(range(4),2),u))+h*z[0]*z[1]*z[2]*z[3] for z in Z]
   if min(V)<=0 or any(x%8 for x in V):continue
   profiles.add(tuple(x//8 for x in V))
 def canonical(n): # only sign switches and permutations
  from itertools import permutations
  return min(tuple(n[Z.index(tuple(t[i]*z[p[i]] for i in range(4)))] for z in Z) for p in permutations(range(4)) for t in Z)
 profiles=set(map(canonical,profiles));assert len(profiles)=={20:2,21:4,22:0}[w]; loans=0; exact=0
 for n in profiles:
  tot=0;tab=Counter()
  for t in range(1,2*min(n)+1):
   opts=[]
   for ii,m in enumerate(n):
    oo=[]
    for c in range(max(0,t-m),t//2+1):
     a=m-t+c;b=t-2*c
     if a and n[15-ii]<4 or b and n[15-ii]<2:continue
     if c and min(n[(15-ii)^(1<<i)] for i in range(4))<2:continue
     oo.append(c)
    opts.append(oo)
   for c in product(*opts):
    a=[m-t+y for m,y in zip(n,c)];b=[t-2*y for y in c]
    if any(6*a[15-i]+b[15-i]+sum(c[(15-i)^(1<<l)] for l in range(4))>n[i]*(n[i]-1) for i in range(16)):continue
    if any(b[15-i]+b[15-(i^(1<<l))]>n[i]*n[i^(1<<l)] for i in range(16) for l in range(4)):continue
    if any(t+c[(15-i)^(1<<j)]+c[(15-i)^(1<<k)]>n[i]*n[i^(1<<j)^(1<<k)] for i in range(16) for j,k in combinations(range(4),2)):continue
    tab[t]+=1;tot+=1;loans+=1
    if any((b[i] and n[15-i]-c[15-i]<2) or (a[i] and n[15-i]-c[15-i]<4) for i in range(16)):continue
    exact+=1
 assert loans==int(w==21) and exact==0
 return len(profiles),loans,exact
