import sys,gzip,json,tarfile,math,itertools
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


raw=json.loads(gzip.decompress(tarfile.open(sys.argv[1]).extractfile('atom-index.json.gz').read()))['raw']
edge=[[0,1],[1,0]];path=[[0,1,0],[1,0,1],[0,1,0]];tri=[[0,1,1],[1,0,1],[1,1,0]]
rows=[[[679,None],[3270,None],[3871,None],[3911,None]],[[683,684],[3280,3281],[3876,3877],[3919,3920]],[[688,None],[3293,None],[3885,None],[3931,None]],[[691,None],[3300,None],[3889,None],[3934,None]],[[694,None],[3308,None],[3894,None],[3937,None]],[[697,None],[3317,None],[3899,None],[3940,None]],[[701,None],[3327,None],[3905,None],[3943,None]],[[706,None],[3340,None],[3912,None],[3946,None]],[[714,715],[3362,3363],[3921,3922],[3948,3949]]]
for n,row in zip(range(44,61,2),rows):
 for (iw,ic),(el,m,t) in zip(row,[(1,edge,[-1,-1]),('T2',path,[-1,-1,-1]),('T3',tri,[-1,-1,0]),('T3',tri,[-1,0,0])]):
  v=canon(m,4,n,t);assert raw[iw]==[el,'W',v]
  assert (ic is not None)==((9*n-176)%7==0)
  if ic is not None:assert raw[ic]==[el,'C',v]
print('PASS 36 W and eight native C flagged physical prices for rooted 444..460')
