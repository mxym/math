"""Generate the old-core and 71 exterior-site equality columns, using only exact integer operations."""
import numpy as np,itertools,json,runpy,sys,os
from collections import Counter
from math import comb


orb=runpy.run_path('orbits.py');core=orb['core']
def prep(tw,i,j,src):
 m=core(tw,src[i][1:],src[j][1:]);M=12*np.eye(28,dtype=int)+2-m-m@m
 deg=14-m.sum(axis=1);bits=1<<np.arange(28,dtype=np.int64)
 group=[list(range(8)),list(range(8,16)),list(range(16,22)),list(range(22,28))]
 def masks(w,n):
  return [sum(1<<k for k in S)for S in itertools.combinations(w,n)if all(M[x,y]>0 for x,y in itertools.combinations(S,2))]
 def cross(l,r):
  if not l or not r:return []
  A=np.array(l);B=np.array(r)
  ix=np.arange(28)
  z=((A[:,None]>>ix&1)@(M==0).astype(np.int8))@((B[:,None]>>ix&1).T)
  a,b=np.nonzero(z==0)
  return (A[a]|B[b]).tolist()
 G=[[masks(S,n)for n in range(6)]for S in group];C=[]
 for k in range(5):
  for l in range(5):
   if k+l>5:continue
   X=cross(G[0][k],G[2][l]);Y=cross(G[1][k],G[3][l]);C+=cross(X,Y)
 v=((np.array(C)[:,None]>>np.arange(28))&1).astype(np.int8)
 v=v[(v@m+v<=2).all(axis=1)]
 vv=v.shape[0];z=np.array([1]*8+[-1]*8+[1]*6+[-1]*6);F=[]
 for p in range(0,16,2):
  E=np.zeros(28,int);E[p:p+2]=1
  y=3*E-m@E-z*z[p];P=(y==1).astype(int)
  if P.sum()<7:continue
  g=3*P-m@P-2*y;old=np.flatnonzero(g==1)
  if g.min()<-1 or g.max()>1 or len(old)>3 or m[np.ix_(old,old)].sum()>0:return None
  v=v[(v@P<=2*(v@E)+1)&(v@P>=2*(v@E)-1)]
  t=2*(v@E)-v@P
  # Between actual positive pairs at most one zero common, and only two such pairs in total.
  keep=np.ones(len(v),bool)
  for a,b in itertools.combinations(old,2):
   f=int(sum(m[a]*m[b]*(g==0)))
   if f>1:return None
   if f:keep&=~((t==0)&(v[:,a]==1)&(v[:,b]==1))
  keep&=(t!=1)|((v[:,old].sum(axis=1)==0)&(len(old)<3))
  for a in old:keep&=(t!=1)|((v@(m[a]*(g==0)))<=1)
  v=v[keep]
  F.append((g,2*E-P))
 n=len(v);aa=[np.ones(n,dtype=np.int8)]+[v[:,i]for i in range(28)];b=[71]+list(deg)
 for i in range(28):
  for j in range(i):
   if M[i,j]:
    aa.append(v[:,i]*v[:,j]);b.append(M[i,j])
 for g,w in F:
  t=v@w;aa.append(t==1);b.append(3-np.count_nonzero(g==1))
 return np.array(aa,dtype=np.int64),np.array(b,dtype=np.int64)
