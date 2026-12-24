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

f,A=physical(15)
for x in range(4):
 g=[f[0][1-x//2][2:],f[1][1-x%2][2:]]
 T=[[u for u in h if u not in A[x]]for h in g]
 assert all(len(t)==2 for t in T)
 def rem(u,v):return 2-int(v in A[u])-len(A[u]&A[v])
 assert [[rem(u,v)for v in T[1]]for u in T[0]]==[[0,1],[1,0]]
 assert all(sum(rem(x,v)for v in h if v in A[x])==3 for h in g)
 assert all(sum(rem(x,v)for v in h if v not in A[x])==3 for h in g)
 print(x,T,"off-diagonal deficits one each")
print('PASS all four physical corners')

