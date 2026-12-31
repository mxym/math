import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[2]).resolve()))
from gframes import *
from bbtype import getsig
import sys,collections
e=int(sys.argv[1]);count=0;stats=collections.Counter();live=0
T0=3-e
frames=canon(e)
for i,f in enumerate(frames):
 K=graph(f); deg=K[21:,21:].sum(1); o=list(range(21))+[21+k for k in range(7) if deg[k]]+[21+k for k in range(7) if not deg[k]];K=K[np.ix_(o,o)];h,_=getsig(f)
 M=2+12*np.eye(28,dtype=int)-K-K@K;P=[((1<<a)|(1<<b),M[21+a,21+b]) for a,b in pairs]; assert sum(v for m,v in P)==12-e
 A=[sum(1<<k for k in a) for a in combinations(range(7),3) if all(M[21+b,21+c]>0 and not K[21+b,21+c] for b,c in combinations(a,2))]
 seen=0
 for L in combinations(A,T0):
  d=[v-sum((t&m)==m for t in L) for m,v in P]
  if min(d)<0:continue
  B=[m for (m,_),n in zip(P,d) for _ in range(n)]
  nb=[2+int(K[21+j,21:].sum())-sum(m>>j&1 for m in B) for j in range(7)]
  if min(nb)<0:continue
  for j,n in enumerate(nb):B.extend([1<<j]*n)
  assert len(B)==11 and max(m.bit_count() for m in B)==2
  G=np.zeros((39,39),dtype=int);G[:28,:28]=K
  F=sorted(B)
  for j,m in enumerate(F):
   for k in range(7):G[28+j,21+k]=G[21+k,28+j]=m>>k&1
  if (2+12*np.eye(39,dtype=int)-G-G@G).min()<0:continue
  ban=[sum(1<<j for j in range(11) if j!=v and (F[v]&F[j]).bit_count()>=2) for v in range(11)]
  print(seen,i,*h,*(G@(1<<np.arange(39))),*ban,len(L),*L)
  seen+=1;count+=1
 live+=bool(seen)
print('e,frames,active,tables',e,len(frames),live,count,file=sys.stderr)
