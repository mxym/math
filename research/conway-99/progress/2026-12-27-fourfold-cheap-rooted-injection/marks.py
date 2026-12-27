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

rows=[[0,14,[[767,768],[2681,2682],[4022,4023],[3716,3717]]],[0,16,[[771],[2694],[4028],[3722]]],[0,18,[[773],[2706],[4031],[3729]]],[0,20,[[775],[2718],[4034],[3736]]],[0,22,[[777],[2730],[4037],[3743]]],[0,24,[[779],[2742],[4040],[3750]]],[0,26,[[781],[2750],[4043],[3757]]],[0,28,[[783,784],[2765,2766],[4046,4047],[3770,3771]]],[0,30,[[787],[2773],[4052],[3775]]],[0,32,[[789],[2780],[4055],[3779]]],[0,34,[[791],[2787],[4058],[3783]]],[0,36,[[793],[2789],[4061],[3786]]],[0,38,[[794],[2791],[4062],[3789]]],[0,40,[[795],[2793],[4063],[3790]]],[0,42,[[796,797],[2796,2797],[4064,4065],[3791,3792]]],[0,44,[[],[],[],[]]],[0,46,[[],[],[],[]]],[0,48,[[],[],[],[]]],[0,50,[[],[],[],[]]],[0,52,[[],[],[],[]]],[0,54,[[],[],[],[]]],[0,56,[[],[],[],[]]],[0,58,[[],[],[],[]]],[0,60,[[],[],[],[]]],[4,44,[[679],[3270],[3871],[3911]]],[4,46,[[683,684],[3280,3281],[3876,3877],[3919,3920]]],[4,48,[[688],[3293],[3885],[3931]]],[4,50,[[691],[3300],[3889],[3934]]],[4,52,[[694],[3308],[3894],[3937]]],[4,54,[[697],[3317],[3899],[3940]]],[4,56,[[701],[3327],[3905],[3943]]],[4,58,[[706],[3340],[3912],[3946]]],[4,60,[[714,715],[3362,3363],[3921,3922],[3948,3949]]]]
for a,n,rr in rows:
 k0=1 if a==0 else -1
 for row,(el,m,t) in zip(rr,[(1,edge,[k0,-1]),('T2',path,[-1,k0,-1]),('T3',tri,[k0,-1,0]),('T3',tri,[k0,0,0])]):
  v=canon(m,a,n,t)
  assert [i for i,x in enumerate(raw) if isinstance(x,list) and x[0]==el and x[2]==v]==row
  if row:
   assert raw[row[0]][1]=='W' and (len(row)==2)==((9*n-11*a*a)%7==0)
   if len(row)==2: assert raw[row[1]][1]=='C'
  elif a!=0 or n<=42: raise ValueError('unexpected missing row')
print('PASS: original pointed stock windows neutral 14..42, charge four 44..60; missing neutral 44..60 explicitly not set to zero')
