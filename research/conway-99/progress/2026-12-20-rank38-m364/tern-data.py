
import numpy as np,itertools as I,sys
from collections import Counter
def inv(M):
 T=np.asarray(M,dtype=np.int64)%7;n=len(T);P=[];v=0
 for j in range(n):
  idx=np.flatnonzero(T[v:,j])
  if not len(idx):continue
  s=v+idx[0];T[[s,v]]=T[[v,s]];T[v]=T[v]*pow(int(T[v,j]),-1,7)%7;T[v+1:]=(T[v+1:]-T[v+1:,j,None]*T[v])%7;P.append(j);v+=1
 T=np.hstack((M[np.ix_(P,P)],np.eye(v,dtype=int)))%7;d=1
 for j in range(v):
  i=j+np.flatnonzero(T[j:,j])[0];T[[j,i]]=T[[i,j]];d=(-d if i!=j else d)*int(T[j,j])%7;T[j]=T[j]*pow(int(T[j,j]),-1,7)%7
  for i in range(v):
   if i!=j:T[i]=(T[i]-T[i,j]*T[j])%7
 return np.array(P),T[:,v:],d
def setup(row=(6,12,4,14,17,4),mask=0):
 duo=list(I.combinations_with_replacement(range(6),2));B=[duo[z]for z in row]
 occ=[0]*6;pi=[]
 for k,(a,b)in enumerate(B):
  for h in [a,b]if not(mask>>k&1)else[b,a]:
   pi.append(2*h+occ[h]);occ[h]+=1
 A=np.zeros((39,39),dtype=int)
 def edge(i,j):A[i,j]=A[j,i]=1
 for c in range(3):
  edge(c,(c+1)%3)
  for i in range(12):edge(c,3+12*c+i);edge(3+12*c+i,3+12*c+(i^1))
 for i in range(12):edge(3+i,15+i);edge(15+i,27+i);edge(27+i,3+pi[i])
 G=4-4*np.eye(39,dtype=int)-A;P,N,d=inv(G);Q=(2-A-A@A)[3:,3:];np.fill_diagonal(Q,0);W=A[3:,3:];
 return pi,G,P,N,d,Q,W
def words(Q,W,P,N): 
 si=np.array([[i,j]for i in range(12)for j in range(i+1,12)if j!=(i^1)])
 r=np.indices((len(si),)*3).reshape(3,-1).T
 c=np.hstack((si[r[:,0]],si[r[:,1]]+12,si[r[:,2]]+24)).astype(np.int8)
 ok=np.ones(len(c),bool)
 for i,j in I.combinations(range(6),2):ok&=Q[c[:,i],c[:,j]]>0
 c=c[ok];p=np.zeros((len(c),36),np.int8);p[np.arange(len(c))[:,None],c]=1
 w=p@W.astype(np.int8);ok=(p+w).max(axis=1)<=2;c,p,w=c[ok],p[ok],w[ok]
 pt=4-np.pad(p,((0,0),(3,0)))[:,P];b=(pt.astype(np.int16)@N.astype(np.int16))%7
 norm=(-np.sum(b*pt,axis=1))%7
 return c,p,w,pt,b,norm

import struct,os
from fractions import Fraction
from math import gcd,lcm
from functools import reduce
def lap_inverse(L):
 n=len(L);b=[[Fraction(int(L[i,j]))for j in range(n)]+[Fraction(i==j)for j in range(n)]for i in range(n)]
 tau=Fraction(1)
 for j in range(n):
  z=b[j][j];assert z>0;tau*=z;b[j]=[v/z for v in b[j]]
  for i in range(n):
   if i!=j:
    z=b[i][j]
    if z:b[i]=[u-z*v for u,v in zip(b[i],b[j])]
 R=[v[n:]for v in b];de=lcm(*(v.denominator for r in R for v in r));assert int(tau)%de==0
 T=np.array([[int(z*de)for z in r]for r in R],dtype=np.int64);assert 4*abs(T).max()<2**62 and np.array_equal(L@T,np.eye(n,dtype=np.int64)*de)
 return de,T,int(tau)
def data(mask,fp=None,select=None):
 pi,G,_,_,_,Q,W=setup(mask=mask);ind,N,dt=inv(G[3:,3:]);assert len(ind)==35
 C,B,com,P,co,no=words(Q,W,ind+3,N)
 # Finite old projection uses only the 36 W rows, since this block is already invertible.
 L=3*np.eye(36,dtype=np.int64)-W;den,T,tau=lap_inverse(L[:-1,:-1]);assert not tau%7
 assert 5*35*int(abs(T).max())*35*5<2**63 and 111*den<2**63
 Z=6*B[:,:-1].astype(np.int64)-1;V=Z@T
 ci=np.pad(-6*V,((0,0),(0,1)));base=3*den+V.sum(1);dg=111*den-(Z*V).sum(1);sd=36*den
 assert np.array_equal(dg,base+108*den+np.take_along_axis(ci,C.astype(np.int64),axis=1).sum(1))
 mult=reduce(gcd,dg,sd);mult=reduce(gcd,base,mult);mult=reduce(gcd,ci.ravel(),mult);sd//=mult
 assert sd<2**55 and dg.max()//mult<4*sd
 GG=G[3:,3:]%7;f=next(i for i in range(36)if i not in ind);root=np.zeros(36,dtype=np.int64);root[f]=1;root[ind]=(-N@GG[ind,f])%7;assert not any((GG@root)%7) and sum(root)%7==0
 u=(-B.astype(np.int64)@root)%7
 lift=np.zeros((len(C),36),np.int64);lift[:,ind]=co
 if fp:
  fp.write(struct.pack('<I',len(C))+W.astype('uint8').tobytes()+np.column_stack((C,lift,(4*co.astype(int).sum(1))%7,no)).astype('uint8').tobytes())
  fp.write(struct.pack('<qi',sd,1 if dt in (1,2,4)else 3)+np.column_stack((ci//mult,base//mult,dg//mult)).astype('<i8').tobytes()+u.astype('uint8').tobytes())
 if select:
  i,j=select;sel=(B[:,i]*B[:,j])>0;return(dict(mask=mask,pi=pi,n=len(C),tau=tau,sd=sd,det=dt,Q=int(Q[i,j]),first=int(np.flatnonzero(sel)[0]),last=int(np.flatnonzero(sel)[-1]),count=int(sel.sum()),psd=int((sel&(dg>=0)).sum())))
 return sd,dt,tau,len(C)
if __name__=='__main__':
 args=sys.argv[1:];m=2 if not args else int(args[0])
 if len(args)>1:print(data(m,select=(int(args[1]),int(args[2]))))
 else:data(m,fp=sys.stdout.buffer)
