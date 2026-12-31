import numpy as np
from sympy.polys.matrices import DomainMatrix as DM
from sympy import ZZ
from math import gcd
from functools import reduce
def positive(T):
 Q=np.array(T,dtype=object);m=len(Q);ids=list(range(m));ip=[];previous=1
 while len(Q):
  diag=[int(a) for a in Q.diagonal()]
  if min(diag)<0:return None
  k=next((i for i,a in enumerate(diag) if a),-1)
  if k<0:
   if any(Q.flat):return None
   break
  p=Q[k,k];ip.append(ids[k]);J=[i for i in range(len(Q)) if i!=k];H=p*Q[np.ix_(J,J)]-np.outer(Q[J,k],Q[k,J])
  Q=H//previous;previous=p;ids=[ids[j] for j in J]
 return ip,ids
def gram(T):
 assert max(abs(int(z)) for z in np.asarray(T).flat)<2**63
 T=np.asarray(T,dtype=np.int64);p=positive(T)
 if p is None:return None
 J,R=p;B=T[np.ix_(J,J)];N,D=DM.from_list(B.tolist(),ZZ).inv_den();D=int(D);N=np.array([[int(x) for x in inrow] for inrow in N.to_list()],dtype=object)
 g=reduce(gcd,[D]+list(N.flat));N=N//g;D=D//g
 if D<0:D=-D;N=-N
 assert np.array_equal(B.astype(object)@N,D*np.eye(len(J),dtype=object))
 return J,R,N,D
def app(T,G,V):
 J,R,N,D=G;W=V[:,J].astype(np.int64);C=T[np.ix_(R,J)].astype(object)@N
 def chunk(N):
  B=1<<24;s=np.sign(N);q=np.abs(N);p=1
  while np.any(q):
   yield p,np.asarray(s*(q%B),dtype=np.int64);q=q//B;p*=B
 u=np.zeros(len(W),dtype=object)
 for p,f in chunk(N):u+=p*np.einsum('ij,ij->i',W@f,W).astype(object)
 ok=u<=int(T[0,0])*D
 for j,c in zip(R,C):
  t=np.zeros(len(W),dtype=object)
  for p,f in chunk(c):t+=p*(W@f).astype(object)
  ok&=t==D*V[:,j].astype(object)
 return np.asarray(ok,dtype=bool)

