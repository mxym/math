"""Optional argument: the original 2026-12-21-rank38-five-support-54/station-atlas.tar.gz."""
import sys,math,json,tarfile,gzip,itertools
from fractions import Fraction as F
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


Q=((0,0),(0,1),(1,0),(1,1))
for a,b in itertools.product((14,16),repeat=2):
 for x,y in itertools.product(range(-5,6),repeat=2):
  if a*x*x+b*y*y<=69 and max(abs(x),abs(y))>=2:assert sorted((abs(x),abs(y)))==[0,2]
 for h,k in itertools.product((14,16),repeat=2):assert (a+b+h-k)/2>12
for i in range(16,27,2):
 assert i-14<14 and i-16<14
 for s in range(-13,14):
  if s%2 and max(abs(7*s+7),abs(7*s-7))<=i:assert abs(s)==1
assert [(4*26-5-d) for d in (14,16,30,32)]==[85,83,69,67]
assert [(i,i+8,i+11) for i in (24,26)]==[(24,32,35),(26,34,37)]
print('PASS two heavy lengths: triangles, mixed rectangle comparisons, affine fiber ranges, sign budgets and squared distances')
if len(sys.argv)==2:
 f=tarfile.open(sys.argv[1]);raw=json.loads(gzip.decompress(f.extractfile('atom-index.json.gz').read()))['raw']
 E=[[0,1],[1,0]];T=[[0,1,1],[1,0,1],[1,1,0]];P=[[0,1,0],[1,0,1],[0,1,0]]
 for i,vals in [(20,[559,466,3645,3730,3409]),(22,[564,469,3648,3737,3419]),(24,[569,472,3651,3744,3430]),(26,[574,475,3655,3751,3440])]:
  assert (9*(i+8)-44)%7
  for idx,(mat,k,ty) in zip(vals,[(E,[0,-1],1),(E,[0,0],1),(T,[0,0,0],'T3'),(T,[0,0,-1],'T3'),(P,[-1,0,-1],'T2')]):
   assert raw[idx]==[ty,'W',canon(mat,2,i+8,k)]
 print('PASS all 20 exact ordinary graph-stock labels')