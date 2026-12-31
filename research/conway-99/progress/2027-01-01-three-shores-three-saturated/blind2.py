from gframes import *
from collections import Counter
import sys
def extpatterns(f):
 K=graph(f);d=tuple(map(int,K[21:,21:].sum(axis=1)));M=(2-K-K@K)[21:,21:];U=tuple(int(M[i,j]) for i,j in pairs);assert min(U)>=0
 e=sum(d)//2;gdd=sum(t*(t-1)//2 for t in d);limit=9-3*e-gdd
 masks=[[i for i in range(7) if s>>i&1] for s in range(128)]
 eids=[[k for k,(i,j) in enumerate(pairs) if s>>i&1 and s>>j&1] for s in range(128)]
 possible=[m for m in range(1,128) if 3<=m.bit_count()<=4 and all(U[i] for i in eids[m])]
 highs=[[]]
 def hi(lo,h,budget,caps):
  for i in range(lo,len(possible)):
   m=possible[i];k=m.bit_count();v=(k-1)*(k-2)//2
   if v>budget or any(caps[p]<1 for p in eids[m]):continue
   u=list(caps)
   for p in eids[m]:u[p]-=1
   h2=h+(m,);highs.append(h2);hi(i+1,h2,budget-v,u)
 hi(0,(),limit,U)
 pairms=tuple((1<<i)|(1<<j) for i,j in pairs)
 for hl in highs:
  w=list(U);nd=[2+t for t in d]
  for m in hl:
   for k in eids[m]:w[k]-=1
   for i in masks[m]:nd[i]-=1
  if min(nd)<0:continue
  non=[k for k,t in enumerate(w) if t]; # residual pair tickets after large blinds
  # at most limit small multi-D singles may be paired. Enumerate this tiny debit first.
  budget=limit-sum((m.bit_count()-1)*(m.bit_count()-2)//2 for m in hl)
  for s in range(budget+1):
   from itertools import combinations_with_replacement
   for picked in combinations_with_replacement(non,s):
    u=list(w)
    for k in picked:u[k]-=1
    if min(u)<0:continue
    b=list(hl);bd=list(nd)
    for k in non:
     i,j=pairs[k];c=u[k];b.extend([pairms[k]]*c);bd[i]-=c;bd[j]-=c
    if min(bd)<0:continue
    for i,t in enumerate(bd):b.extend([1<<i]*t)
    if len(b)>11:continue
    b.extend([0]*(11-len(b)));b=tuple(sorted(b))
    L0=[[pairms[k] for k in picked]]
    if len(picked)==3 and len(set(picked))==3:
     m=0
     for k in picked:m|=pairms[k]
     if m.bit_count()==3:L0.append([m])
    for l in L0:
     deg=[6-2*t for t in d]
     for m in l:
      for j in masks[m]:deg[j]-=1
     if min(deg)<0:continue
     labels=list(l)
     for j,t in enumerate(deg): labels.extend([1<<j]*t)
     labels.extend([0]*(60-len(labels)));assert len(labels)==60
     yield b,tuple(sorted(labels))
if __name__=='__main__':
 fs=[tuple(map(int,l.split())) for l in Path('canon2.txt').read_text().splitlines()]
 for i in map(int,sys.argv[1:]):
  t=list(extpatterns(fs[i]));print(i,len(t),'unique',len(set(t)),Counter(sum(x.bit_count()>=2 for x in l) for b,l in t))

