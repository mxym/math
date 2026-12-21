#!/usr/bin/env python3
from fractions import Fraction as F
TY=((14,14,0),(0,4,0),(1,1,3),(2,2,2),(4,4,0),(4,4,2))
def pqr(k,t,u):
 p=F(9*t+18*u-56,70);q=F(11,120)*(t-F(196,99)-F(10,9)*p)
 return p,q
def ch(n):return n*(n-1)//2
def matrix(T,I):
 k,t,u=T;w=(3*t+5*u-12)//2
 if I:op=(0,0);sh=(7,7)
 elif k==0:op=(0,0);sh=(2,2)
 elif k in (2,4):op=(u//2,u//2);sh=(k//2,k//2)
 elif k==1:op=(3,0);sh=(1,0)
 else:assert False
 p,q=pqr(*T)
 H=[[0]*4 for i in range(4)];H[0][0]=42 if I else 2*int(k==4);H[1][1]=21*int(I);H[0][1]=2*int(k==0);H[2][2]=ch(w);H[3][3]=t*w+u*u
 H[0][2]=sum(ch(i)for i in op);H[1][2]=op[0]*op[1]
 H[0][3]=sum(a*b for a,b in zip(sh,op));H[1][3]=sum(a*b for a,b in zip(sh,op[::-1]));H[2][3]=w*u
 # ordered B(vertex/edge)*(c,o,w,v)=6s,3s,14W,15s+14W
 sv=(6,3,0,15);wv=(0,0,14,14)
 for i in range(4):
  for j in range(i,4):
   ai,bi=sv[i],wv[i];aj,bj=sv[j],wv[j]
   H[j][i]=H[i][j]=H[i][j]-F((14*ai+15*bi)*(14*aj+15*bj),99*168)-F(10*(ai+3*bi)*(aj+3*bj),9*87)*p-F(120,11*80)*(ai-F(bi,2))*(aj-F(bj,2))*q
 return H

dirs=[(1,6,1,-1),(2,-6,-3,2),(2,-5,-3,2),(3,-3,-3,2),(5,6,-2,1)]
weights=[F(4265971,77485782),F(1253225,77485782),F(84104,12914297),F(10820,3522081),F(63835,25828594)]
def mult(x,H):return sum(x[i]*H[i][j]*x[j] for i in range(4)for j in range(4))
vals=[sum(w*mult(x,matrix(t,i==0))for x,w in zip(dirs,weights))for i,t in enumerate(TY)]
assert min(weights)>0 and vals[1:]==[-1]*5
bound=vals[0]+1;assert bound==F(1664115996,12914297)and 128<bound<129
print('five ordered types:',vals[1:],'bound',bound,'unoriented',128,'oriented',256)
