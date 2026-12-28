from pathlib import Path
from itertools import permutations,product
from collections import Counter
import json,runpy
g=runpy.run_path('rect26.py');f=g['f'];A=g['A'];mp=g['mp'];ids=g['ids']
def glues(cases,cond):
 for ia,u in enumerate(cases):
  if not cond(ia):continue
  b,c,Y,T,F,*_=u;I=[i for i,z in enumerate(F)if z]
  for ib,v in enumerate(cases):
   if not cond(ib)or ib<ia:continue
   bb,cc,V,W,G,*_=v;J=[j for j,z in enumerate(G)if z]
   if len(I)!=len(J):continue
   for ep in (1,-1):
    phi=mp if ep==1 else tuple(range(10))
    dom={i:[j for j in J if (f[i],F[i],b[i],c[i],Y[i],T[i])==(ep*G[j],ep*f[j],phi[cc[j]],phi[bb[j]],ep*V[j],ep*W[j])]for i in I}
    if any(not v for v in dom.values()):continue
    order=sorted(I,key=lambda i:len(dom[i]));m={}
    def rec(k,used):
     if k==len(I):yield ia,ib,ep,sorted(m.items());return
     i=order[k]
     for j in dom[i]:
      if used>>j&1 or any((A[i]>>k&1)!=(A[j]>>l&1)for k,l in m.items()):continue
      m[i]=j;yield from rec(k+1,used|1<<j);del m[i]
    yield from rec(0,0)
def some(cases,cond):
 out=[];can=set()
 for ia,ib,ep,q in glues(cases,cond):
  key=(ia,ib,ep,tuple(map(tuple,q)))
  if key in can:continue
  out.append([ia,ib,ep,q]);can.add(key)
 return out