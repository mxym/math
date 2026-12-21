#!/usr/bin/env python3
"""Two marked cubes cannot carry two real 125 eight-cycles.

Complete local search; no packages, solver, group canonization or graph oracle.
The two cubes' 12 edges are numbered by coordinate axis, then lower endpoint.
"""
from itertools import combinations,product,permutations
from collections import Counter
E=tuple((v,v^(1<<i)) for i in range(3) for v in range(8) if not(v>>i&1))
ei={e:i for i,e in enumerate(E)}
def rungs(i):
 b=[j for j in range(3) if j!=i]
 return tuple(ei[(v,v^1<<i)] for v in (0,1<<b[0],(1<<b[0])+(1<<b[1]),1<<b[1]))
def cross(i,j):
 return tuple(ei[tuple(sorted((v,w)))] for v in E[i] for w in E[j] if (v^w) in (1,2,4))
words={}
for a in product((-1,0,1),repeat=8):
 d=tuple(-a[i]-a[(i+1)%8] for i in range(8))
 if min(d)<0:continue
 m=sum(d[::2]);t=sum(d[i]*(d[(i+3)%8]+d[(i+5)%8]) for i in range(0,8,2))
 if t-a.count(1)==m*(m-1):
  assert d not in words;words[d]=a
assert len(words)==45
def partial(U,V):
 # The physical cap of U[i] is also the cap of one of the V edges
 # between quotient rungs V[i+1],V[i+2]; likewise in reverse.
 L=[[(U[i],e) for e in cross(V[(i+1)%4],V[(i+2)%4])] for i in range(4)]
 L +=[[(e,V[i]) for e in cross(U[(i+2)%4],U[(i+3)%4])] for i in range(4)]
 assert all(len(q)==2 for q in L)
 for z in product(*L):
  v=dict(z);assert len(v)==len(set(v.values()))==8
  yield v
def words_ok(U,V):
 # Edge i in U and edge j in V are both capped by one outside station.
 out=set()
 for i,j in product(range(12),repeat=2):
  d=tuple(len(set(E[e]) & set(E[h])) for u,v in zip(U,V) for e,h in ((i,u),(j,v)))
  if d in words:out.add((i,j))
 return out
def completes(A,B):
 out=set()
 for a,b in product(A,B):
  if any(k in a and a[k]!=v for k,v in b.items()):continue
  c={**a,**b}
  if len(c)!=len(set(c.values())):continue
  missing=sorted(set(range(12))-c.keys())
  for v in permutations(set(range(12))-set(c.values())):
   cc={**c,**dict(zip(missing,v))}
   out.add(tuple(cc[i] for i in range(12)))
 return out
U=V=rungs(0);p0=list(partial(U,V));w0=words_ok(U,V)
counts=Counter();hits=Counter()
for ua,va in product((1,2),repeat=2):
 by=[]
 for sign,offset in product((1,-1),range(4)):
  u=rungs(ua);vv=rungs(va);v=tuple(vv[(sign*i+offset)%4] for i in range(4))
  p1=list(partial(u,v));w1=words_ok(u,v);pp=completes(p0,p1);by.append(len(pp))
  for pi in pp:
   a=sum(ij in w0 for ij in enumerate(pi));b=sum(ij in w1 for ij in enumerate(pi))
   hits[a,b]+=1
   assert (a,b)!=(12,12)
 assert sum(by)==16
 counts[ua,va]=sum(by)
print('maps per axis pair:',dict(counts),'eligible shared caps (cycle1,cycle2):',dict(hits))
assert hits==Counter({(8,12):16,(10,10):32,(12,8):16})
print('PASS: 4 axis pairs x 8 interleavings; all 64 shared-cap bijections violate an actual phase equality.')
