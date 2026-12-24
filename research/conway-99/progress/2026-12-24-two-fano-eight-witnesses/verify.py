"""Exact verifier, Python 3.10+ and NumPy. All mathematical tests are integer or rational."""
from itertools import *
from fractions import Fraction as F
from collections import Counter
from math import lcm
def physical(mask):
 # Physical corner x=2*i+j in sign i of Fano1 and sign j of Fano2.
 # Fano1 P ordered ++,+-, N ordered -+,--; Fano2 P ordered ++,-+, N ordered +-,--.
 f=[([0,1]+list(range(4,9)),[2,3]+list(range(9,14))),
    ([0,2]+list(range(14,19)),[1,3]+list(range(19,24)))]
 # Fano complement: dot(v,l)=1. Choose p1=1,p2=2, lines n1=2, n2=1 => off diagonal edges.
 def dot(x,y):return (x&y).bit_count()%2
 A=[set()for _ in range(24)]
 def edge(u,v):A[u].add(v);A[v].add(u)
 for P,N in f:
  for i,p in enumerate([1,2,3,4,5,6,7]):
   for j,q in enumerate([2,1,3,4,5,6,7]):
    if dot(p,q):edge(P[i],N[j])
 for i,j in product(range(2),repeat=2):
  P=f[0][i];N=f[1][j]
  a=[u for u in P[2:]if not A[u].intersection(N)]
  b=[u for u in N[2:]if not A[u].intersection(P)]
  assert len(a)==len(b)==2
  if mask>>(2*i+j)&1:b=b[::-1]
  for p,q in zip(a,b):edge(p,q)
 return f,A

f,A=physical(15);ws=[]
for x in range(4):
 p=[v for v in f[0][1-x//2][2:]if v not in A[x]];q=[v for v in f[1][1-x%2][2:]if v not in A[x]];ws.extend([(p[0],q[1]),(p[1],q[0])])
S=[set(g[2:])for h in f for g in h]

allsets=[set(t)for t in product(*[sorted(g)for g in S])]
def ok(m):return all(2-int(v in A[u])-len(A[u]&A[v])>0 for u,v in combinations(m,2)) and all(len(A[u]&m)<=2-int(u in m)for u in range(24))
legal=[m for m in allsets if ok(m)]
assert len(legal)==298
for p,q in combinations(ws,2):
 m=set(p)|set(q)
 assert any(2-int(v in A[u])-len(A[u]&A[v])==0 for u,v in combinations(m,2))
counts=[sum(set(w)<=m for m in legal)for w in ws]
assert counts==[8]*8 and len({tuple(sorted(m))for w in ws for m in legal if set(w)<=m})==64
print('PASS: 28 endpoint-pair conflicts, 625 -> 298 profiles, eight disjoint classes of eight.')

