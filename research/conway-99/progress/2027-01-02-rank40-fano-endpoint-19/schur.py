from pathlib import Path
from fractions import Fraction as F
from math import lcm
import json
def build(key):
 n=20;M=[[14 if j==i else 0 for j in range(n)]for i in range(n)];k=0
 for i in range(n):
  for j in range(i):M[i][j]=M[j][i]=ord(key[k])-69;k+=1
 A=[[F(x)for x in row]+[F(int(j==i))for j in range(n)] for i,row in enumerate(M)]; piv=[];z=0
 for j in range(n):
  r=next((i for i in range(z,n)if A[i][j]),None)
  if r is None:continue
  A[r],A[z]=A[z],A[r];a=A[z][j];A[z]=[x/a for x in A[z]]
  for i in range(n):
   if i!=z:
    a=A[i][j];A[i]=[x-a*y for x,y in zip(A[i],A[z])]
  piv.append(j);z+=1
 ker=[[int(f==i) if i not in piv else -A[piv.index(i)][f]for i in range(n)]for f in range(n)if f not in piv]
 P=[[F(M[i][j])for j in piv]+[F(int(i==j))for j in piv]for i in piv]
 for i in range(z):
  a=P[i][i];assert a>0;P[i]=[x/a for x in P[i]]
  for k in range(z):
   if k!=i:
    a=P[k][i];P[k]=[x-a*y for x,y in zip(P[k],P[i])]
 I=[[P[piv.index(i)][z+piv.index(j)]if i in piv and j in piv else F(0)for j in range(n)]for i in range(n)]
 den=lcm(*(a.denominator for row in I for a in row))
 return '\n'.join([str(den),str(len(ker))]+[' '.join(str(int(x*lcm(*(t.denominator for t in row))))for x in row)for row in ker]+[' '.join(map(str,row))for row in M]+[' '.join(str(int(x*den))for x in row)for row in I])+'\n'
