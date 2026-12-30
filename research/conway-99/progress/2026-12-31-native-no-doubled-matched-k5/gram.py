from fractions import Fraction as F
from math import lcm
def inv(H):
 n=len(H);A=[[F(v)for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(H)]
 for i in range(n):
  v=A[i][i];assert v>0;A[i]=[a/v for a in A[i]]
  for j in range(n):
   if i!=j and A[j][i]:
    v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
 Q=[r[n:]for r in A];d=lcm(*(a.denominator for r in Q for a in r));return [[int(a*d)for a in r]for r in Q],d
def pivot(H):
 n=len(H);A=[[F(a)for a in r]for r in H];ix=[]
 for i in range(n):
  t=A[i][i]
  if not t:assert not any(A[i][i:]);continue
  assert t>0;ix.append(i)
  for j in range(i+1,n):
   v=A[j][i]/t
   if v:
    for k in range(i+1,n):A[j][k]-=v*A[i][k]
 return ix
def sch(H):
 I=pivot(H);Q,d=inv([[H[i][j]for j in I]for i in I]);other=[j for j in range(len(H))if j not in I]
 kr=[[sum(H[j][ii]*Q[i][k]for i,ii in enumerate(I))for k in range(len(I))]for j in other]
 def z(b):
  y=[9*(b>>i&1)-2 for i in I]
  if any(sum(c*v for c,v in zip(row,y))!=d*(9*(b>>j&1)-2)for j,row in zip(other,kr)):return None
  v=sum(h*a*c for a,row in zip(y,Q)for h,c in zip(row,y));return v if v<=28*d else None
 return z,d,len(I)

