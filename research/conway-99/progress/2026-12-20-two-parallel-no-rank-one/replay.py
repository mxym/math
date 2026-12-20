"""Exact rank-one two-high-group edge test, including all unsigned completions."""
from itertools import product,permutations
from collections import Counter
from math import gcd
def positive_semi(T):
 a=[list(z) for z in T]
 while a:
  if any(a[i][i]<0 for i in range(len(a))):return False
  i=next((i for i in range(len(a)) if a[i][i]),None)
  if i is None:return not any(any(z) for z in a)
  z=a[i][i];inds=[k for k in range(len(a)) if k!=i]
  a=[[z*a[k][m]-a[k][i]*a[m][i] for m in inds] for k in inds]
  d=gcd(*(v for row in a for v in row))
  if d>1:a=[[v//d for v in x] for x in a]
 return True
def spectra(N):
 # source per-prism contrast generators e0-e2,e1-e2; columns of N^T on those generators.
 D=[[N[a,b][h][t]-N[a,b][2][t] for b,t in product(range(5),range(3))] for a,h in product(range(5),range(2))]
 K=[[36*(i//2==j//2)*(1+int(i==j))-sum(x*y for x,y in zip(D[i],D[j])) for j in range(10)] for i in range(10)]
 return positive_semi(K)
def fillings(A,B):
 P=list(permutations(range(3)));W=[[2 if h==t else 4 for t in range(3)] for h in range(3)];N={};unknown=[]
 for a,b in product(range(5),repeat=2):
  if A[a]==-1 or B[b]==-1:unknown.append((a,b));continue
  N[a,b]=[[2 if h==A[a] and t==B[b] else int(h!=A[a] and t!=B[b]) for t in range(3)] for h in range(3)]
 def caps(side,v):
  R=[[W[h][t]-sum(M[h][t] for ix,M in N.items() if ix[side]==v) for t in range(3)] for h in range(3)]
  assert all(x>=0 and x%2==0 for rr in R for x in rr)
  return [[x//2 for x in rr] for rr in R]
 rr=[caps(0,k) for k in range(5)];cc=[caps(1,k) for k in range(5)]
 def rec(S):
  if not S:yield N;return
  choices=[]
  for a,b in S:
   allow=[p for p in P if all(rr[a][h][p[h]] and cc[b][h][p[h]] for h in range(3))]
   if not allow:return
   choices.append((len(allow),a,b,allow))
  _,a,b,opts=min(choices);S1=[ab for ab in S if ab!=(a,b)]
  for p in opts:
   for h,t in enumerate(p):rr[a][h][t]-=1;cc[b][h][t]-=1
   N[a,b]=[[2*int(p[h]==t) for t in range(3)] for h in range(3)]
   yield from rec(S1)
   for h,t in enumerate(p):rr[a][h][t]+=1;cc[b][h][t]+=1
   del N[a,b]
 yield from rec(unknown)
if __name__=='__main__':
 A=(0,0,-1,-1,-1);B=(1,1,-1,-1,-1);D=(0,1,2,-1,-1)
 for name,x,y in [('AA',A,B),('AD',(2,2,-1,-1,-1),(0,0,1,1,-1)),('BB',D,D)]:
  out=Counter(spectra(n) for n in fillings(x,y));assert not out[True]
  print(name,sum(out.values()),out[True])
