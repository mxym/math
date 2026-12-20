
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

import struct
pi,G,P,N,d,Q,W=setup(mask=2);C,B,de,p,co,norm=words(Q,W,P,N);assert len(P)==36 and d==1
old=np.zeros((len(C),39),np.uint8);old[:,P]=co
sys.stdout.buffer.write(struct.pack('<I',len(C))+W.astype('uint8').tobytes()+np.column_stack((C,old[:,3:],(4*old.astype(int).sum(1))%7,norm)).astype('uint8').tobytes())

from fractions import Fraction
from math import gcd,lcm
from functools import reduce
A=4-4*np.eye(39,dtype=np.int64)-G
H=27*np.eye(39,dtype=np.int64)-9*A+np.ones((39,39),np.int64)
# H=9M on the near set; invert an integral positive principal block exactly.
u=len(P);k=[[Fraction(int(H[P[i],P[j]]))for j in range(u)]+[Fraction(i==j)for j in range(u)]for i in range(u)]
for j in range(u):
 s=next(i for i in range(j,u)if k[i][j]);k[s],k[j]=k[j],k[s];z=k[j][j];k[j]=[v/z for v in k[j]]
 for i in range(u):
  if i!=j:
   t=k[i][j]
   if t:k[i]=[a-t*b for a,b in zip(k[i],k[j])]
Nrat=[r[u:]for r in k];den=lcm(*(v.denominator for r in Nrat for v in r)); E=np.array([[int(den*v)for v in r]for r in Nrat],dtype=np.int64)
Z=1-9*np.pad(B.astype(np.int64),((0,0),(3,0)))[:,P];b=Z@E
off=np.zeros((len(C),39),np.int64);off[:,P]=b
# Off diag residual in units of 1/(9*den): base_i+sum_j coeff_i(j)-9*den*edge.
coef=9*off[:,3:];base=den-b.sum(1);dg=28*den-(b*Z).sum(1);sd=9*den
g=reduce(gcd,base,sd);g=reduce(gcd,coef.ravel(),g);g=reduce(gcd,dg,g)
assert np.all(np.abs(Z).max(1)<=8) and 36*36*64*int(np.abs(E).max())<2**63
assert H[np.ix_(P,P)].tolist() and np.array_equal(H[np.ix_(P,P)]@E,den*np.eye(u,dtype=np.int64))
assert np.array_equal(base+np.take_along_axis(coef,C.astype(np.int64),axis=1).sum(1)+27*den,dg)
assert len(C)==73802 and sd//g==139553678580 and np.max(dg)//g<2*sd//g
sys.stdout.buffer.write(struct.pack('<q',sd//g)+np.column_stack((coef//g,base//g,dg//g)).astype('<i8').tobytes())
