"""Optional original station-atlas.tar.gz argument for marked costs."""
import math,json,tarfile,gzip,sys,itertools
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


rows=(53,77,83,106,154,166,169,212)
for s,ex in ((3,2),(4,4),(5,10)):
 result=[];nmin=0
 for I in itertools.combinations(range(8),s):
  for J in itertools.combinations(range(8),s):
   ed=[(a,b)for a in I for b in J if rows[a]>>b&1];result.append(len(ed))
   if s==3 and len(ed)==2:
    nmin+=1;assert len({a for a,b in ed})==len({b for a,b in ed})==2
 assert min(result)==ex
 if s==3:assert nmin==64
for i in (20,22,24,26):
 m=(i-18)//2;assert 8*(m-1)*(4*m+math.comb(m,2))=={20:0,22:72,24:240,26:528}[i]
 for k in range(-5,6):
  if min(i+19-14*k,i+19+14*k)>=21:assert -1<=k<=1
assert 693*72==49896 and 8316*2==16632 and 231*3==693
print('PASS: actual C8 board cuts 3/4/5, 64 matching minima, all source and station multiplicities')
if len(sys.argv)==2:
 ar=tarfile.open(sys.argv[1]);raw=json.loads(gzip.decompress(ar.extractfile('atom-index.json.gz').read()))['raw']
 E=[[0,1],[1,0]];A=[[0,1,0],[1,0,0],[0,0,0]];B=[[0,1,0],[1,0,1],[0,1,0]];C=[[0,1,1],[1,0,1],[1,1,0]]
 shape=[(E,[-1,-1],1),(A,[-1,-1,2],'T1'),(B,[2,-1,-1],'T2'),(C,[2,-1,-1],'T3'),(A,[-1,-1,-2],'T1')]
 data=[(20,0,[None,1927,2970,3775,2113]),(22,0,[None,1938,2984,3779,2124]),(24,0,[None,1949,2998,3783,2137]),(26,0,[None,1958,3011,3786,2150]),(20,1,[553,None,2848,3722,None]),(22,1,[558,1842,2862,3729,2028]),(24,1,[563,1853,2876,3736,2034]),(26,1,[568,1864,2890,3743,2046])]
 nrows=0
 for i,k,arr in data:
  n=i+19-14*k;assert (9*n-11)%7
  for idx,(m,v,t) in zip(arr,shape):
   if idx is None:continue
   assert raw[idx]==[t,'W',canon(m,1,n,v)];nrows+=1
 assert nrows==34;print('PASS 34 actual marked atom labels; the two other cheap remote terms are excluded geometrically')