import math
def sqclass(n):
 f=2;a=1
 while f*f<=n:
  z=0
  while n%f==0:n//=f;z^=1
  if z:a*=f
  f=3 if f==2 else f+2
 return a*n
def matrix(P,tri):
 r=len(P);G=[[1723*int(i==j)for j in range(r)]for i in range(r)];jj=0;J=[];d=1;C=[];gc=1
 for i in range(r):
  for j in range(i):G[i][j]=G[j][i]=tri[jj];jj+=1
  a=G[i][:i];v=[sum(t*w for t,w in zip(row,a))for row in C];z=d*1723-sum(j*k for j,k in zip(a,v));assert z>0
  C=[[(z*C[j][k]+v[j]*v[k])//d for k in range(i)]+[-v[j]]for j in range(i)]+[[-t for t in v]+[d]];d=z
  flat=sum(C,[]);gc=math.gcd(d,*flat);q=[d//gc]+[h//gc for h in flat];assert max(map(abs,q))<10**15;J+=q
 sf=sqclass(3*gc)if r==8 else 1
 assert sf < 10**10
 return ([r,sf]+list(P)+J),G
