"""Generate every near-root matching directly, without using a prefiltered pair atlas."""
from itertools import combinations, permutations, product
from collections import Counter
from pathlib import Path
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--all',action='store_true');ap.add_argument('--unit',action='store_true');a=ap.parse_args()
edges=[(i,j)for i,j in combinations(range(14),2) if i//2!=j//2]
labels={p:i+15 for i,p in enumerate(edges)}
def edge(i,j):return labels[tuple(sorted((i,j)))]
def mat(A):
 if not A:yield ();return
 for j,b in enumerate(A[1:],1):
  for r in mat(A[1:j]+A[j+1:]):yield ((A[0],b),)+r
def mask(L):return sum(1<<v for v in set(L))
def words(key):
 out=[]
 for a in product((0,1),repeat=3):
  ns=[1,3,5,7]+[8+2*j+x for j,x in enumerate(a)]
  al=[v^1 for v in ns];p=2*key; plus=[v for v in ns if v!=p^1];zeros=[v for v in al if v!=p]
  wing=[edge(p,t) for t in zeros]
  for pm,nm in product(mat(plus),mat(zeros)):
   P=[edge(*q)for q in pm]; N=[edge(*q)for q in nm];po=mask([0,1+p,*P]);ne=mask([*(1+t for t in ns),*wing,*N]);out.append((po,ne,tuple(sorted(P))))
 assert len(out)==len({(p,n)for p,n,_ in out})==1800
 return out
def orbit(W):
 positions={w[:2]:i for i,w in enumerate(W)};remain=set(range(len(W)));reps=[]
 maps=[]
 for P in permutations(range(3)):
  for F in product((0,1),repeat=3):
   v=list(range(8))+[8+2*P[k//2]+((k%2)^F[k//2])for k in range(6)]
   maps.append([0,*[1+t for t in v],*[edge(v[i],v[j])for i,j in edges]])
 def perm(x,pm):return sum(1<<pm[j] for j in range(99)if (x>>j)&1)
 while remain:
  i=min(remain);p,n,_=W[i];s={positions[perm(p,v),perm(n,v)] for v in maps};assert s<=remain;remain-=s;reps.append(i)
 assert len(reps)==42
 return reps
def fmt(x):return format(x>>64,'x')+':'+format(x%(1<<64),'x')

from sys import stderr
W=[words(i)for i in range(4)];A=orbit(W[0]);base=mask([1,3,5,7]);nocmask=mask([15+l for l,(i,j)in enumerate(edges)if i in(0,2,4,6)or j in(0,2,4,6)])
def rec(k,z,PP,NN,CT):
 if k==3:
  print(z,fmt(base|CT),3,*[item for i,(P,N) in enumerate(zip(PP,NN)) for item in (1,-1,fmt(P),fmt(N),2*i+1)])
  return
 for j in (A if k==0 else range(1800)):
  P,N,Ts=W[k][j]
  if any((P&n)|(N&p) or (P&p).bit_count()+(N&n).bit_count()!=10 for p,n in zip(PP,NN)):continue
  for zz in (Ts if z is None else [z]):
   if zz not in Ts:continue
   T=mask(i for i in Ts if i!=zz)
   if T&(nocmask|CT)or N&(base|CT) or any(n&T for n in NN):continue
   rec(k+1,zz,PP+[P],NN+[N],CT|T)
rec(0,None,[],[],0)
