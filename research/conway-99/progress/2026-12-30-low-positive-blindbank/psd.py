from itertools import combinations,product
from math import gcd
def psem(M):
 A=[row[:]for row in M]
 while A:
  if any(A[i][i]<0 for i in range(len(A))):return False
  z=next((i for i in range(len(A))if A[i][i]>0),None)
  if z is None:return not any(any(row)for row in A)
  I=[i for i in range(len(A))if i!=z];g=0
  B=[[A[z][z]*A[i][j]-A[z][i]*A[z][j]for j in I]for i in I]
  for row in B:
   for val in row:g=gcd(g,val)
  A=[[v//max(1,g)for v in row]for row in B]
 return True
def possible(t,n,e,pp,M,I,B,singles,k):
 R=range(t);mm=n-t;ii=22+t-n//2;alpha=sum(k)-2*e
 Is={m:j for m,j in I.items()if j}
 for i in R:Is[1<<i]=6+pp[i].bit_count()-k[i]//2-sum(j for m,j in I.items()if m>>i&1)
 Is[0]=ii-sum(Is.values());Is={m:j for m,j in Is.items()if j};ks=sorted(Is);lg=len(ks)+t+1;lm=lg-1
 ed=list(combinations([m for m in ks if m.bit_count()==2],2))if t==3 else []
 for h in product(*(range(min(Is[u],Is[v])+1)for u,v in ed)):
  if any(sum(v for pair,v in zip(ed,h)if u in pair)>Is[u]for u in ks):continue
  # Full parity defect. Each two-positive I has d_O = 4 unless paired, when it is 2; three-positive I has d_O=6.
  EI=sum(h);eO=2*alpha+2*n-8*t+4*EI
  delta=lambda d:d*(d-2)//2
  if eO+sum(map(delta,k))+sum((4 if m.bit_count()==2 else 12)*j for m,j in I.items())-8*EI+sum(4*j for m,j in B.items()if m.bit_count()==3)>n*(n-8):continue
  z=[1]*t+[Is[m]for m in ks]+[mm];E=[[0]*lg for _ in range(lg)]
  for i in R:
   for j in R:E[i][j]=pp[i]>>j&1
   E[i][lm]=E[lm][i]=k[i]-pp[i].bit_count()
   for j,m in enumerate(ks,t):E[i][j]=E[j][i]=Is[m]*int(bool(m&1<<i))
  for (u,v),num in zip(ed,h):
   a=ks.index(u)+t;b=ks.index(v)+t;E[a][b]=E[b][a]=num
  for j,m in enumerate(ks,t):E[j][lm]=E[lm][j]=m.bit_count()*Is[m]-2*sum(E[j][t:lm])
  E[lm][lm]=2*(eO-alpha-e)
  if any(a<0 for row in E for a in row)or any(14*x<sum(row)for x,row in zip(z,E)):continue
  if all(psem([[A*(z[i]if i==j else 0)+B*z[i]*z[j]+C*E[i][j]for j in range(lg)]for i in range(lg)])for A,B,C in [(27,1,-9),(44,-2,11)]):return True
 return False
