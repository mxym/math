"""Exact rational projection and station-inventory verifier (Python standard library)."""
from fractions import Fraction as F
from itertools import product
from math import lcm
import base64,zlib,json
WRDS=["000000000010001010010110000000101001101000100","000000000010001010010110000000101001000110010","000000000010001010010110000000101001100100101","000000000010001010010001010000011000111100000"]
def inv(m):
 n=len(m); a=[[F(v) for v in row]+[F(j==i) for j in range(n)]for i,row in enumerate(m)]
 for i in range(n):
  k=next(j for j in range(i,n)if a[j][i]);a[i],a[k]=a[k],a[i]
  t=a[i][i];a[i]=[z/t for z in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[n:] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,x):return [dot(r,x)for r in M]
def vectors(w):
 n=10;I=range(n);E=[(i,j)for i in I for j in range(i)]
 h=[[7 if i==j else 0 for j in I]for i in I]
 for k,(i,j)in enumerate(E):h[i][j]=h[j][i]=1+int(w[k])
 B=inv([[2*z for z in r]for r in h]);C=inv([[35 if i==j else -1 if h[i][j]==1 else -10 for j in I]for i in I])
 d=lcm(9,*(v.denominator for r in B for v in r),*(126*v.denominator for r in C for v in r))
 B=[[int(z*d)for z in r]for r in B];C=[[int(z*d/126) for z in r]for r in C]
 # All inverses and scaled matrices are computed with Fraction before converting to int.
 one=[1]*n;b1=mv(B,one);base=[99]+[14]*n+[15]*n+sum(([2*h[i][j]]+[2 if h[i][j]==1 else 0]*3 for i,j in E),[])
 labels=[];q=0
 for u in product(range(3),repeat=n): # 0 wing, 1 support, 2 blind
  S=[int(z==1)for z in u];Z=[int(z==2)for z in u];
  if any(h[i][j]==2 and ((Z[i] and u[j]) or (Z[j] and u[i])) for i,j in E):continue
  t=[-4+9*s+18*g for s,g in zip(S,Z)]; ct=mv(C,t);rx=4*d//9-dot(S,mv(B,S))-dot(t,ct)
  if rx<0:continue
  sm=sum(s<<i for i,s in enumerate(S));wm=sum(z<<i for i,z in enumerate(Z))
  data=[0]+[1+i for i in I if S[i]]+[11+i for i in I if Z[i]]
  for k,(i,j)in enumerate(E):
   ops=(S[i]*S[j],Z[i]*S[j],S[i]*Z[j],Z[i]*Z[j])
   data += [21+4*k+j for j,v in enumerate(ops) if v]
  labels.append((S,Z,sm,wm,rx,ct,7*dot(b1,S),data))
 return h,E,d,B,C,base,labels
M13=[[0,6],[1,-3],[2,-3],[5,-3],[6,-3],[7,-3],[8,-3],[9,-3],[10,-3],[11,-5],[12,-3],[13,-3],[14,-3],[15,-5],[16,-3],[17,-5],[18,-5],[19,-5],[20,-5],[21,1],[22,1],[23,2],[24,2],[26,1],[28,2],[30,1],[32,1],[34,1],[36,2],[38,1],[40,1],[44,1],[45,1],[46,2],[47,2],[48,4],[49,1],[50,2],[51,1],[52,2],[55,1],[56,2],[59,1],[60,2],[61,1],[65,1],[66,1],[67,1],[68,1],[71,1],[72,1],[75,1],[76,1],[77,1],[81,1],[82,2],[83,2],[84,4],[85,1],[91,1],[92,2],[95,1],[96,2],[97,1],[101,1],[102,2],[103,1],[104,2],[105,1],[109,1],[115,1],[116,2],[119,1],[120,2],[121,1],[122,2],[123,2],[124,4],[125,1],[126,2],[127,1],[128,2],[129,1],[130,2],[131,2],[132,4],[133,1],[134,2],[135,2],[136,4],[137,1],[138,2],[139,1],[140,2],[147,1],[148,2],[149,1],[153,1],[154,2],[155,1],[156,2],[157,1],[158,2],[159,2],[160,4],[161,1],[165,1],[169,1],[170,2],[171,1],[172,2],[175,1],[176,2],[181,1],[182,2],[183,2],[184,4],[185,1],[186,2],[187,1],[188,2],[189,1],[193,1],[194,2],[195,2],[196,4],[197,1]]
def m13():
 h,E,d,B,C,rhs,L=vectors(WRDS[2]);p=[0]*len(rhs)
 for i,v in M13:p[i]=v
 assert len(L)==1126 and dot(rhs,p)==-2
 assert min(sum(p[i] for i in col[-1])for col in L)>=0
 print('PASS 13-heavy board has no positive physical counts: 1126 allowed station columns, global price -2')

m13()
