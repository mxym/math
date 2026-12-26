"""Exact physical two-primary and seven-primary binary discriminant test. Standard library."""
from itertools import product
ROWS=[(623,2352),(721,2156),(819,1862),(819,1960),(917,1568),(917,1666),(1015,1274),(1015,1372),(1113,980)]
def mul(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,ai in enumerate(a):
  for j,bj in enumerate(b):out[i+j]+=ai*bj
 return out
def hensel(f,p,a,b,expo):
 # ascending coefficients; digitwise monic coprime factor lifting.
 # The 5x5 correction map is constant modulo p. Exhaust the 5 digits once.
 M=p; A=len(a)-1;B=len(b)-1
 corr={}
 for w in product(range(p),repeat=A+B):
  u,v=w[:A],w[A:]; c=tuple((i+j)%p for i,j in zip(mul(u,b),mul(a,v)))
  assert len(c)==A+B and c not in corr;corr[c]=w
 for _ in range(1,expo):
  cur=mul(a,b); assert all((x-y)%M==0 for x,y in zip(f,cur))
  err=tuple(((x-y)//M)%p for x,y in zip(f[:-1],cur[:-1]));w=corr[err]
  a=[x+M*y for x,y in zip(a,w[:A]+(0,))];b=[x+M*y for x,y in zip(b,w[A:]+(0,))]
  M*=p
 assert all((x-y)%M==0 for x,y in zip(f,mul(a,b)))
 return a,b,M
def parts(x,p):
 n=0;assert x
 while not x%p:x//=p;n+=1
 return n,x
ans=[];counts=[0]*3
for c,d in ROWS:
 f=[-5488,d,c,-265,-5,1]
 if d%4:counts[0]+=1;continue
 a,b,M=hensel(f,7,[1,2,1],[0,0,0,1],5)
 v,_=parts(a[1]**2-4*a[0],7);assert M>7**v
 if v%2:counts[1]+=1;continue
 a,b,M=hensel(f,2,[0,0,1],[1,1,1,1],12)
 v,u=parts(a[1]**2-4*a[0],2);assert M%2**(v+2)==0
 if u%4!=1:counts[2]+=1;continue
 ans.append((c,d))
assert counts==[3,2,2] and ans==[(721,2156),(1113,980)]
print('PASS: 9 physical-board spectra; Smith/7-adic/2-adic reject',counts,'; remaining',ans)