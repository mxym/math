from itertools import product,permutations
from pathlib import Path
import json
"""Integer check of the two-field square ledger and the contact prices."""
from itertools import product,permutations
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
P=range(99); S=range(4); E=(8,9)
L=[list(range(11+10*r,21+10*r)) for r in S]
B=[list(range(51+4*r,55+4*r)) for r in range(2)]
A={r:{(r-1)%4,(r+1)%4,4+r,4+(r-1)%4}|set(L[r]) for r in S}
A.update({8+i:{9-i,10}|set(B[i])|{L[r][2*i+j] for r in S for j in range(2)} for i in (0,1)})
assert all(len(z)==14 for z in A.values())
d={i:[3*(i==j)-int(j in A[i]) for j in P] for i in A}
D=lambda s:[sum(d[i][j]for i in s)for j in P]
de,ds=map(D,(E,S));M=[x-y for x,y in zip(ds,de)]
dot=lambda u,v:sum(x*y for x,y in zip(u,v))
assert dot(M,M)==64
def mother(sec,choice,blind):
 p={0,3} if sec else {0,1};n=set(S)-p
 cp,cn=(7,5) if sec else (4,6)
 Y=p|set(E)|{cn}|{L[r][choice[r]]for r in n}
 Z=n|{10,cp}|{i for r in p for i in L[r][:4]}|{L[r][choice[r]] for r in p}|set(blind[0]+blind[1])
 assert len(Y)==7 and len(Z)==18 and not Y&Z
 return [int(i in Y)-int(i in Z)for i in P]

count=0
for b,l,r in product(range(16),range(3),range(3)):
 a=mother(0,[4]*4,[z[:2]for z in B]);v=mother(1,[4+((b>>i)&1) for i in S],[z[:t]+z[2:4-t]for z,t in zip(B,(l,r))])
 f=[a[i]-v[i]-d[1][i]+d[3][i]for i in P];g=[a[i]+v[i]-de[i]-d[0][i]+d[2][i]for i in P]
 if dot(f,f)!=18 or dot(g,g)!=18:continue
 def shore(es):return all(z[i]*z[j]!=1 for z in (f,g)for i,j in es)
 if not shore([(i,j)for i in A for j in A[i]]):continue
 W=[a,[de[i]-a[i]for i in P],v,[de[i]-v[i]for i in P]]
 for perm in permutations(B[1]):
  es=list(zip(B[0],perm))
  if not shore(es) or any(sum(z[i]==z[j]==-1 for i,j in es)!=1 for z in W):continue
  N=59; yes=[0]*N;no=[1<<i for i in range(N)]
  def add(i,j,one):
   if i==j:assert not one;return
   z=yes if one else no
   z[i]|=1<<j;z[j]|=1<<i
  for i in A:
   for j in range(N):add(i,j,j in A[i])
  for i,j in es:
   for t in A[8]-(set(E)|{10}):add(t,j,i==t)
   for t in A[9]-(set(E)|{10}):add(t,i,j==t)
  for w in (f,g):
   for i in range(N):
    for j in range(i):
     if w[i]*w[j]==1:add(i,j,False)
  # Current 4 positives and outgoing 4 shadows are edges, each full positive shore induces a matching of size 2.
  for w in W:
   pos=[i for i in range(N)if w[i]==1]
   for i,j in __import__('itertools').combinations(pos,2):add(i,j,bool(yes[i]>>j&1))
   # Four deep outers reflect in their E-disjoint positive matching edge. Internal rung fixed by E matching.
  assert all(not(x&y)for x,y in zip(yes,no))
  OUT=[]
  for w in W:
   fr=[i for i in S if w[i]==1];dfr=D(fr);ww=[dfr[i]-w[i]for i in P];assert sum(t==1 for t in ww)==7 and sum(t==-1 for t in ww)==18 and not any(ww[59:])
   rung=next((i,j)for i,j in es if w[i]==w[j]==-1)
   edges={tuple(sorted(fr)),tuple(sorted(rung))}
   for i,j in __import__('itertools').combinations([i for i in range(N)if ww[i]==1],2):add(i,j,(i,j)in edges)
   OUT.append(ww)
  assert all(not(x&y)for x,y in zip(yes,no))
  FIELDS=W+OUT+[f,g]
  with open('board%02d'%count,'w')as h:
   print(*[count,b,l,r,*perm],file=h);print(*yes,file=h);print(*no,file=h)
   for w in FIELDS:print(*w[:N],file=h)
  count+=1
print(count)
