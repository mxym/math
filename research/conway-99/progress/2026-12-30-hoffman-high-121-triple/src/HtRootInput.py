from HtUpdate import *
from HtTip import matchings
from itertools import combinations
hard=set(map(int,open('front.lst').read().split()))
for q in open('HtMixOut.txt'):
 d=read(q);ix,n,L,H,fs,it=d
 if ix not in hard:continue
 for a in [0,1]:
  for mid,m in enumerate(matchings(d,a)[0]):
   root=[0,1][a];tip=[3,5][a]
   I=np.unique(np.r_[np.arange(n),np.flatnonzero(L[root]),np.flatnonzero(fs[a]!=0)]);W=[ix,n,a,mid,len(it),len(I),*map(int,I)]
   for f,(c,k)in zip(fs,it):W.extend([c,k,hexs(f==1),hexs(f==-1)])
   for v in range(99):W.extend([hexs(L[v]),hexs(H[v])])
   for u,v in m:W.extend([int(u),int(v)])
   print(*W)
