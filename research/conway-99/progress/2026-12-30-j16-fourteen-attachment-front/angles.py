from fractions import Fraction as F
from math import lcm
def detbasis(H):
 n=len(H);I=[];R=[]
 for i,row in enumerate(H):
  a=list(map(F,row))
  for j,t in R:
   v=a[j];a=[x-v*y for x,y in zip(a,t)]
  if not any(a):continue
  j=next(t for t,v in enumerate(a)if v);v=a[j];R.append((j,[x/v for x in a]));I.append(i)
 return I
def admissible(H,n):
 I=detbasis(H);r=len(I);Q=[[F(H[i][k])for k in I]+[F(i==k)for k in I]for i in I]
 for i in range(r):
  z=Q[i][i];assert z>0;Q[i]=[v/z for v in Q[i]]
  for j in range(r):
   if i!=j:
    z=Q[j][i];Q[j]=[v-z*t for v,t in zip(Q[j],Q[i])]
 Q=[q[r:]for q in Q];D=lcm(*(v.denominator for q in Q for v in q));Q=[[int(v*D)for v in q]for q in Q]
 M=[[row[i]for i in I]for row in H];out=[]
 for s in range(1<<r):
  y=[4 if s>>i&1 else -5 for i in range(r)]
  v=[sum(x*t for x,t in zip(y,q))for q in Q];e=sum(t*x for x,t in zip(v,y));r2=r+int(e<22*D)
  if e>22*D or r2>13 or r2+15-n<13:continue
  z=[sum(x*t for x,t in zip(row,v))for row in M]
  if all(x in (-5*D,4*D) for x in z):out.append(sum(1<<j for j,t in enumerate(z)if t<0))
 assert len(out)==len(set(out))
 return r,out
def gnum(s):
 a,b=map(int,s.split());return a<<64|b
