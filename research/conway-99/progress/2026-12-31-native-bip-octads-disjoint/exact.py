from fractions import Fraction as F
from math import lcm
def invert(M):
 n=len(M);A=[list(map(F,r)) for r in M];idx=[]
 for i in range(n):
  a=A[i][i]
  if a<0 or (not a and any(A[i][i+1:])):return None
  if not a:continue
  idx.append(i)
  for j in range(i+1,n):
   f=A[j][i]/a
   for k in range(i+1,n):A[j][k]-=f*A[i][k]
 h=len(idx);A=[[F(M[i][j])for j in idx]+[F(i==j)for j in idx]for i in idx]
 for i in range(h):
  a=A[i][i];assert a
  A[i]=[v/a for v in A[i]]
  for j in range(h):
   if i!=j and (f:=A[j][i]):A[j]=[v-f*u for v,u in zip(A[j],A[i])]
 W=[r[h:]for r in A];D=lcm(*(u.denominator for r in W for u in r))
 I=[[0]*n for i in range(n)]
 for i,p in enumerate(idx):
  for j,q in enumerate(idx):I[p][q]=int(D*W[i][j])
 other=[i for i in range(n) if i not in idx]
 return D,I,[[sum(M[i][j]*I[j][k] for j in idx)-D*(i==k) for k in range(n)]for i in other]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def prep(inv,row):
 d,W,B=inv;x=[dot(r,row) for r in W]
 return dot(x,row),x,[dot(r,row)for r in B]
def compare(pa,a,pb,b,cap):
 v,w,n=pa;z,t,m=pb
 return v+z+2*dot(w,b)<=cap and all(s+u==0 for s,u in zip(n,m))
