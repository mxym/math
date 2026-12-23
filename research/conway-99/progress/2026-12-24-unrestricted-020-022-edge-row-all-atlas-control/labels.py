"""Verify the two physical edge/wedge labels. Args: station-atlas.tar.gz (contains atom-index.json.gz)."""
import json,tarfile,gzip,sys,math,itertools
from fractions import Fraction as F
ref=tarfile.open(sys.argv[1]);idx=json.loads(gzip.decompress(ref.extractfile('atom-index.json.gz').read()))['raw']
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

for atom,t in [(468,20),(471,22)]:
 E=[[0,1],[1,0]]; c=[-7,63+t,2,2]
 assert canon(E,0,t,[1,1])==c and idx[atom]==[1,'W',c] and (9*t)%7!=0
 assert 99*14//2*344==238392
 print('PASS',atom,idx[atom],238392)
