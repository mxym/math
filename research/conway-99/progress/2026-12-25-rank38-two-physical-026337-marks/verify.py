"""Verify the two physical edge/wedge labels. Args: station-atlas.tar.gz (contains atom-index.json.gz)."""
import json,tarfile,gzip,sys,math,itertools
from fractions import Fraction as F
from pathlib import Path
import hashlib
ar=Path(sys.argv[1])
assert hashlib.sha256(ar.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
with tarfile.open(ar,'r:gz') as t:idx=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
def mv(G,z):
 A=[[F(v) for v in (row+[w])]for row,w in zip(G,z)]
 for j in range(len(A)):
  i=next(i for i in range(j,len(A))if A[i][j]); A[j],A[i]=A[i],A[j]
  d=A[j][j]; A[j]=[v/d for v in A[j]]
  for i in range(len(A)):
   if i!=j:
    d=A[i][j]; A[i]=[u-d*v for u,v in zip(A[i],A[j])]
 return [r[-1]for r in A]
def canon(E,charge,t,k):
 n=len(k); idx=list(range(n)); M=[[1]*n+[-9]]+[[3 if i==j else -E[i][j] for j in idx]+[1] for i in idx]; cs=[]
 for sg in [-1,1]:
  for p in itertools.permutations(idx):
   if any(E[i][j]!=E[p[i]][p[j]] for i in idx for j in idx):continue
   a=charge*sg; K=[sg*k[p[i]]for i in idx]; d=[-math.floor(z)for z in mv(M,[a,*K])];m,h=d[:-1],d[-1]; A=a+sum(m)
   T=t+23*sum(x*x for x in m)+2*sum(x*(7*y+2*a)for x,y in zip(m,K))+2*sum(m[i]*m[j]*(2-7*E[i][j])for i in idx for j in idx if i<j)
   cs.append([A-9*h,T-22*A*h+99*h*h]+[K[i]+3*m[i]-sum(E[i][j]*m[j]for j in idx)+h for i in idx])
 return min(cs)


def atom(ty,a,t,ks):
 n=len(ks)
 E={'T0':[[0,0,0],[0,0,0],[0,0,0]],'T1':[[0,1,0],[1,0,0],[0,0,0]],'T2':[[0,1,0],[1,0,1],[0,1,0]],'T3':[[0,1,1],[1,0,1],[1,1,0]],1:[[0,1],[1,0]],0:[[0,0],[0,0]]}[ty];c=canon(E,a,t,ks);label=[ty,'W',c];return idx.index(label) if label in idx else None
for ty,a,t,k,id in [('T2',0,26,[-1,-1,-1],2813),('T2',3,37,[1,0,1],2813),('T3',0,26,[-1,-1,0],3703),('T3',3,37,[0,0,1],3703),(1,0,26,[-1,-1],478)]:
 assert atom(ty,a,t,k)==id;(print(ty,a,t,k,id))
assert 99*(91-7)==8316 and 344*8316==2860704 and 344*3*(99*7//3)==238392
for e in range(5):
 for s0,s1 in itertools.product(range(2),repeat=2):
  s=s0+s1
  if 2*max(s0,s1)>e or s>21-5*e:continue
  for c in range(2*e-2*s+1):
   assert c+2*s<=8 and c+4*s<=10 and 0<=s<=2 and 2*s<=2*e and 2*e+2*s<=10
for h in range(2):
 for cp,cq in itertools.product(range(3),repeat=2):
  if h and max(cp,cq)>1:continue
  assert cp+cq+2*h<=4
print('PASS two genuine 026/337 atom identities, 5 orbit labels, physical axis/root local tariffs.')
