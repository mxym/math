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

rows=[[[698],[3319],[3982],[3898]],[[702],[3329],[3986],[3904]],[[707],[3343],[3990],[3910]],[[716,717],[3368,3369],[3996,3997],[3917,3918]]]
for n,rr in zip([54,56,58,60],rows):
 for row,(el,m,t) in zip(rr,[(1,edge,[-2,1]),('T2',path,[1,-2,1]),('T3',tri,[-2,1,-1]),('T3',tri,[-2,0,0])]):
  v=canon(m,4,n,t);assert raw[row[0]]==[el,'W',v] and (len(row)==2)==((9*n-176)%7==0)
  if len(row)==2:assert raw[row[1]]==[el,'C',v]
print('PASS: sixteen W and four C labels of physically marked 454-460')
