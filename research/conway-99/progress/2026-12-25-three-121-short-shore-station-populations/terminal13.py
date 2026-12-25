from itertools import product,combinations,combinations_with_replacement as cr
from math import comb
from fractions import Fraction as F
def sq(n,v):
 if n==0:return 0
 a,r=divmod(v,n);return n*a*a+r*(2*a+1)
def radius(s,u,a,b):
 j=s+u;i=8+j;W=12*i+2*i*i-sq(s,a)-sq(u,b)-sq(10-2*s,4*(4+u)-a)-sq(10-2*u,4*(4+s)-b)
 t=226-2*j-F(120*120,71);v=-18+F(19*120,71);h=20*i-a-b-F(120*10*i,71);L=W-F((10*i)**2,71)-h*h/t
 return 23-F(361,71)-v*v/t-(-2*i+F(19*10*i,71)-v*h/t)**2/L
def params():
 for s,u,K in ((0,0,3),(1,0,3),(1,1,2)):
  j=s+u
  for a,b in product(range((4+u)*s+1),range((4+s)*u+1)):
   V=radius(s,u,a,b)
   for R in cr((10,11,13,14),K*(K-1)//2):
    if max(R)>2*V or sum(R)>K*K*V/2:continue
    for n4 in range(2):
     for n0 in range(4-j-3*n4+1):
      if all(r<=13-2*j-n0 for r in R if r!=13 and r!=14):yield (s,u,K,a,b,R,n0,n4)
def arr(d):
 s,u,K,a,b,R,n0,n4=d;J=s+u;lo=4+s;hi=4+u;P=list(combinations(range(K),2));n3=4-J-n0-3*n4;ns=[n0,22-2*n0+n3+2*n4,0,n3,n4];ns[2]=71-sum(ns);C=[];ut=[]
 for t in range(5):
  if ns[t]==0:continue
  for z in product((-1,0,1),repeat=K):
   x=[h+t-2 for h in z]
   if min(x)<-1 or max(x)>1:continue
   if any(z[i]*z[j]<0 and r<=11 for (i,j),r in zip(P,R)):continue
   for e,f in product(range(min(t,lo)+1),range(min(t,hi)+1)):
    if max(z)==1 and e+f:continue
    if s and f>hi-a+2 or u and e>lo-b+2:continue
    row=[int(t==j)for j in range(5)]+[e,f,t*e,t*f,e*f]
    for c,k in zip(z,x):row+=[int(c==1),int(c==-1),int(k==1),int(k==-1),e*int(c==-1),f*int(c==-1)]
    for i,j in P:row+=[z[i]*z[j],x[i]*x[j]]
    U=[e*e,f*f]
    for r,(i,j)in zip(R,P):
     if r==13:U.append(-int(z[i]*z[j]<0))
    C.append(row);ut.append(U)
 # For different charges the number of stationary source negatives: the total edges from I_S to ext negatives is 2lo−b.
 B=ns+[10*lo,10*hi,20*lo-b,20*hi-a,2*lo*hi]+[8-J,5-J,2,21,2*lo-b,2*hi-a]*K+sum(([13-2*J-r,23-r]for r in R),[])
 # left X charges have total square 12lo+2lo² less opposite shore's 10−2u leaves and u junctions
 V=[12*lo+2*lo*lo-sq(10-2*u,4*lo-b)-sq(u,b),12*hi+2*hi*hi-sq(10-2*s,4*hi-a)-sq(s,a)]+[-1 for r in R if r==13]
 return C,B,ut,V

def strata():
 return [d for d in params()if d[:2]==(0,0)and 13 in d[5]]
def model(d):
 C,B,U,V=arr(d);m=len(B);n=len(V)
 A=[{i:x for i,x in enumerate(val+u)if x}for val,u in zip(C,U)]
 A += [{m+j:1}for j in range(n)]
 # each ordinary site contributes 1 to a population row; slack columns do not.
 return B+V,A,m
