#!/usr/bin/env python3
"""Usage: python verify.py path/to/2026-12-22-337-girth-seven-55-balanced/verify.py."""
import sys,runpy
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def bad(V):
 N,p,q=V;out=[]
 for s,root in enumerate((p,q)):
  z=[2-(root>>i&1)-(N[i]&root).bit_count() for i in range(len(N))]
  assert min(z)>=0
  for i,a in enumerate(N):
   lhs=z[i]+sum(z[j] for j in range(len(N)) if a>>j&1)
   rhs=4*(2-(root>>i&1))
   if lhs>rhs:out.append((s,i,lhs,rhs))
 return tuple(out)
SMALL=((34816,18432,10240,17408,9216,33024,32896,4160,544,20736,32792,7,8832,4116,522,1121),36352,61440)
assert bad(SMALL)==((1,15,5,4),)
assert bad((SMALL[0],SMALL[2],SMALL[1]))==((0,15,5,4),)
def one(rows,want):
 num=tot=0;badlarge=0;tags=Counter();partners=set();pp=set()
 for i,f,j,g,_,L,R in rows:
  L=(tuple(L[0]),*L[1:]);R=(tuple(R[0]),*R[1:]);tot+=1
  # Simultaneous root swap and either relative phase cannot remove a local violation.
  a=bad(L);b=bad(R);badlarge+=bool(b)
  if a or b:
   assert a and not b and L==SMALL and i==4
   num+=1;partners.add(j);pp.add((j,f,g));tags[i]+=1
 assert (tot,num,tot-num)==want and not badlarge
 if num:assert len(partners)==27 and len(pp)==54
 print('PSD-compatible37, rejected by root-near codegree, surviving:',tot,num,tot-num,'distinct opposite labels',len(partners),'phase records',len(pp),flush=True)
def full(base):
 for par,w in zip(((17,5,0,5),(16,4,1,4),(16,4,0,4)),((48,0,48),(132,54,78),(144,0,144))):
  K,T,P=base['joint'](*par);rows=[]
  for (i,f),(j,g) in P:
   if base['stable_psd'](base['gram_pairs'](K[i],T[j],f,g)):rows.append((i,f,j,g,None,K[i],T[j]))
  one(rows,w)
if __name__=='__main__':full(runpy.run_path(sys.argv[1]))
