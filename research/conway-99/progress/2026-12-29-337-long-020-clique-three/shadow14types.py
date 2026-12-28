from collections import Counter
from itertools import permutations
import physical
def custom():
 V0,nn,G0=physical.mother(4,0,0,2); counts=Counter()
 def add(i,h,n):
     if n:counts[i,h]=n
 def Xi(i):
    loc,f=V0[i];return tuple(1 if (loc==1 and f[s]==f[4+s]==0)or (loc==2 and max(f[s],f[4+s])==1)
      else -1 if loc==2 and f[s]==f[4+s]==-1 else 0 for s in range(4))
 for i,((loc,f),n) in enumerate(zip(V0,nn)):
    xx=Xi(i)
    if loc==0:add(i,2,n)
    elif loc==1 and 1 in xx:add(i,0,1);add(i,1,1)
    elif loc==2 and 1 in xx:add(i,1,n)
    elif loc==2 and -1 in xx:add(i,-1,1);add(i,-2,5)
    elif loc==1:add(i,-1 if max(f)==-1 else 0,n)
    elif len(set(f))==2:add(i,-1,2);add(i,0,n-2)
    else:add(i,0,n)
 tags=sorted(counts)
 G=[tuple(tags.index((pi[i],h))for i,h in tags)for pi in G0]
 V=[V0[i] for i,h in tags]; nn=[counts[v] for v in tags]
 fs=[];tg=[];xxs=[]
 for i,h in tags:
    loc,b=V0[i];xx=Xi(i);xxs.append(xx)
    fs.append(b+xx+(h,));tg.append(tuple(-4*x-6 for x in b)+tuple(h-4*x for x in xx)+(3*h-4,))
 assert sum(nn)==99 and len(set(tags))==len(tags) and all(n>0 for n in nn)
 assert sum(nn[k]*fs[k][-1]**2 for k in range(len(V)))==106
 return V,nn,G,fs,tg,xxs
