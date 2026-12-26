"""Exact projector/fixed-zero frame for every physical two-double 026. No off-board classification."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
from subprocess import run
from math import comb
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(x*y for x,y in zip(u,v))for v in tr(B)]for u in A]
def inverse(A):
 n=len(A);U=[r[:]+[F(i==j)for j in range(n)]for i,r in enumerate(A)];det=F(1)
 for i in range(n):
  h=next(j for j in range(i,n)if U[j][i])
  if h!=i:U[h],U[i]=U[i],U[h];det=-det
  p=U[i][i];det*=p;U[i]=[v/p for v in U[i]]
  for j in range(n):
   if i!=j and U[j][i]:q=U[j][i];U[j]=[x-q*y for x,y in zip(U[j],U[i])]
 assert all(U[i][j]==(i==j)for i in range(n)for j in range(n))
 return [r[n:]for r in U],det
def gram(part):
 A=[[0]*15 for _ in range(15)]
 def e(i,j):A[i][j]=A[j][i]=1
 for i,j in [(0,1),(0,2),(1,2)]+[(0,3+i)for i in range(6)]+[(1,9+i)for i in range(6)]+[(3+i,9+i)for i in range(6)]:e(i,j)
 K=[[0]*15 for _ in range(18)]
 for i in range(6):
  K[i//2][3+i]=K[3+part[i]][9+i]=1
  K[6+i][0]=K[6+i][3+i]=K[12+i][1]=K[12+i][9+i]=1
 z=[2,-2]+[0]*13;s=[-1]*3+[1]*3+[-1]*6+[1]*6
 Z=[[F(27*(i==j)+1-9*A[i][j],63)-F(z[i]*z[j],26)for j in range(15)]for i in range(15)]
 IV,det=inverse(Z);assert det>0
 X=[[F(1-9*K[i][j],63)-F(s[i]*z[j],26)for j in range(15)]for i in range(18)]
 C=mm(mm(X,IV),tr(X))
 L=[[112*(F(27*(i==j)+1,63)-F(s[i]*s[j],26)-C[i][j])for j in range(18)]for i in range(18)]
 assert all(x.denominator==1 for row in L for x in row)
 return [list(map(int,row))for row in L]
def rep(s):
 # O's three pairs may be permuted and flipped. A's three pair-names may be permuted.
 labels=[];groups=list(range(3))
 for p in permutations(groups):
  for f in product(range(2),repeat=3):
   v=[s[2*p[j//2]+((j%2)^f[j//2])]for j in range(6)]
   d={};v=tuple(d.setdefault(x,len(d))for x in v);labels.append(v)
 return min(labels)
