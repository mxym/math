"""28-site nonedge cross-wing skeleton for simultaneous two opposite-cap fields.
Rows are h-exclusive, columns k-exclusive, entries are the physical transverse edges.
Rows 0,1 and columns 0,1 are the four triangle leaves along p and q.
The ten other vertices in each part have degree two.  No C4 (shared near root).
Width restrictions from sign: leaf-leaf edges forbidden and same-side leaves
have different individual neighbors. The two common cap names can be swapped,
and h,k may be swapped within this subproblem; no actual graph symmetry used.
"""
from collections import Counter
from itertools import permutations
def partitions(n,k=3):
 if n==0:yield ()
 for i in range(k,n+1):
  for rest in partitions(n-i,i):yield (i,)+rest
def build(pair,lens,cycles):
 L=iter(range(2,12)); R=iter(range(14,24))
 adj=[0]*12
 def put(u,v):
  if u>=12:u,v=v,u
  assert 0<=u<12<=v<24 and not(adj[u]>>(v-12)&1)
  adj[u]|=1<<(v-12)
 def run(path,t):
  for v in t:
   put(path[-1],v);path.append(v)
 for (a,b),D in zip(pair,lens):
  z=[a];run(z, ((next(R) if ((a<12)==bool(i%2)) else next(L)) for i in range(1,D)));run(z,[b])
 for n in cycles:
  a=next(L);z=[a];run(z,((next(R) if i%2 else next(L)) for i in range(1,2*n)));run(z,[a])
 assert next(L,None)==next(R,None)==None
 assert [x.bit_count() for x in adj]==[1,1]+[2]*10 and [sum(x>>i&1 for x in adj) for i in range(12)]==[1,1]+[2]*10
 return adj
def alltypes():
 for typ,pairs in enumerate([[(0,12),(1,13)],[(0,13),(1,12)],[(0,1),(12,13)]]):
  for l in range(3+int(typ==2),23,2):
   for k in range(l,23-l+1,2):
    # Two paths have l+k+2 vertices, rest are even cycles >=6.
    for cyc in partitions((22-l-k)//2):
     yield typ,l,k,cyc,build(pairs,(l,k),cyc)
if __name__=="__main__":
 import sys
 N=Counter()
 for i,(t,l,k,c,r) in enumerate(alltypes()):
  N[t]+=1
  print(i,t,l,k,len(c),*c,';',*r)
 print('types',N,file=sys.stderr)
