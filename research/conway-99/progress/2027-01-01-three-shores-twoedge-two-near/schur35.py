import numpy as np
from sympy.polys.matrices import DomainMatrix as DM
from sympy import ZZ
from math import gcd
from functools import reduce
def exact_psd(T,cols):
 T=np.asarray(T,dtype=np.int64);n=len(T);Q=T.astype(object).copy();ids=list(range(n));ip=[];d=1
 # Symmetric fraction-free elimination with positive pivots. Every reduced matrix is a positive multiple of its actual Schur complement.
 while len(Q):
  if any(int(Q[i,i])<0 for i in range(len(Q))):return None
  k=next((i for i in range(len(Q)) if int(Q[i,i])>0),None)
  if k is None:
   if any(int(a)!=0 for a in Q.flat):return None
   break
  p=Q[k,k];ip.append(ids[k]);J=[i for i in range(len(Q)) if i!=k]
  H=p*Q[np.ix_(J,J)]-np.outer(Q[J,k],Q[k,J])
  Q=H//d;d=p;ids=[ids[i] for i in J]
 if not ip:return ~(cols!=0).any(axis=1)
 B=T[np.ix_(ip,ip)];N,D=DM.from_list(B.tolist(),ZZ).inv_den();D=int(D);N=np.array([[int(u) for u in row] for row in N.to_list()],dtype=object)
 g=reduce(gcd,[D]+list(N.flat));N=N//g;D=D//g
 if D<0:D=-D;N=-N
 assert np.array_equal(B.astype(object)@N,D*np.eye(len(B),dtype=object))
 W=cols[:,ip].astype(np.int64);m=len(W)
 def chunks(P):
  b=1<<24
  S=np.sign(P);A=np.abs(P);fac=1
  while np.any(A):
   yield fac,np.asarray((A%b)*S,dtype=np.int64)
   fac*=b;A=A//b
 f=np.zeros(m,dtype=object)
 for a,L in chunks(N):f+=a*np.einsum('ij,ij->i',W@L,W).astype(object)
 good=f<=int(T[0,0])*D
 if len(ids):
  K=T[np.ix_(ids,ip)].astype(object)@N
  # primitive null rows; division by gcd has no effect on equality
  for j,row in zip(ids,K):
   g=reduce(gcd,[D]+list(row));d=D//g;row=row//g
   s=np.zeros(m,dtype=object)
   for a,L in chunks(row):s+=a*(W@L).astype(object)
   good&=s==d*cols[:,j].astype(object)
 return np.asarray(good,dtype=bool)
