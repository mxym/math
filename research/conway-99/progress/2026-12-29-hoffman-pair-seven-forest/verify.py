#!/usr/bin/env python3
from random import Random
from itertools import combinations
from math import prod
def tr(A):return [list(c) for c in zip(*A)]
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in tr(B)] for a in A]
def rank(A):
 A=[[x%7 for x in row] for row in A];p=0
 for j in range(len(A[0])):
  i=next((i for i in range(p,len(A)) if A[i][j]),None)
  if i is None: continue
  A[p],A[i]=A[i],A[p];u=pow(A[p][j],-1,7)
  for i in range(p+1,len(A)):
   t=A[i][j]*u
   if t:A[i]=[(x-t*y)%7 for x,y in zip(A[i],A[p])]
  p+=1
 return p
def det(M):
 A=[a[:] for a in M];sign=d=1
 for k in range(len(A)-1):
  i=next((i for i in range(k,len(A)) if A[i][k]),None)
  if i is None:return 0
  if i!=k:A[i],A[k]=A[k],A[i];sign=-sign
  t=A[k][k]
  for i in range(k+1,len(A)):
   for j in range(k+1,len(A)):
    x=t*A[i][j]-A[i][k]*A[k][j];assert x%d==0;A[i][j]=x//d
  d=t
 return sign*A[-1][-1]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def run(R):
 m=len(R);p=22-m
 assert all(sum(a)==4 for a in R+tr(R))
 A=[[0]*(m*2+p) for i in range(m*2+p)]
 for i in range(m):
  for j in range(m):A[i][m+j]=A[m+j][i]=R[i][j]
 n=len(A)
 K=[[27*int(i==j)+1-9*A[i][j] for j in range(n)] for i in range(n)]
 S=[[16*int(i==j)-t for j,t in enumerate(s)] for i,s in enumerate(mul(tr(R),R))]
 H=[[4*int(i==j)-A[i][j] for j in range(2*m)] for i in range(2*m)]
 h=m-rank(S)
 assert h==2*m-rank(H) and rank(K)==43-p-h
 tau=det([a[:-1] for a in H[:-1]])
 tau2=det([a[:-1] for a in S[:-1]])
 assert tau==4*tau2 and (not tau or tau%7**(h-1)==0)
 return h
def main():
 rng=Random(949803);N=0
 for m in range(7,23):
  for it in range(3):
   d=rng.sample(range(m),4);R=[[int((j-i)%m in d) for j in range(m)] for i in range(m)]
   for t in range(10*it):
    i,j=rng.sample(range(m),2);a,b=rng.sample(range(m),2)
    if R[i][a]==R[j][b]!=R[i][b]==R[j][a]:
     for ii in (i,j):
      for jj in (a,b):R[ii][jj]^=1
   run(R);N+=1
 print('PASS',N,'two-shore tests: exact kernel, rank, two integral cofactors, seven-divisibility')
if __name__=='__main__':main()
