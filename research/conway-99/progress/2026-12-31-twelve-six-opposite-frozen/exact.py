import numpy as np
from functools import lru_cache
from sympy import Matrix
SAFE=2**61
def ma(A):return max(abs(int(A.max())),abs(int(A.min()))) if A.size else 0
def dot(A,B):
 if A.dtype==object or B.dtype==object or A.shape[-1]*ma(A)*ma(B)>SAFE:return A.astype(object)@B.astype(object)
 return A@B
@lru_cache(maxsize=8192)
def setup(key,dim):
 H=np.array(key,dtype=object).reshape(dim,dim);left=list(range(dim));J=[];last=1
 while left:
  dg=H.diagonal()
  if any(x<0 for x in dg):return None
  k=next((i for i,x in enumerate(dg)if x),None)
  if k is None:
   if H.any():return None
   break
  p=int(dg[k]);idx=[a for a in range(len(left))if a!=k];g=H[idx,k];H=(p*H[np.ix_(idx,idx)]-g[:,None]*g[None,:])//last;J.append(left[k]);left=[left[a]for a in idx];last=p
 if not J:return (J,left,0,1)
 A=Matrix(np.array(key,dtype=object).reshape(dim,dim)[np.ix_(J,J)]).to_DM();C,d=A.inv_den();C,d=C.cancel_denom(d);M=C.to_list();d=int(d);M=np.array([[int(x)if d>0 else-int(x)for x in r]for r in M],dtype=object);d=abs(d)
 if ma(M)<SAFE:M=M.astype(np.int64)
 return J,left,M,d
def witness(H,Z,d):
 r=setup(tuple(map(int,H.ravel())),len(H))
 if r is None:return np.zeros(len(Z),bool)
 J,R,M,D=r
 if not J:return(np.all(Z==0,axis=1)&(d>=0))
 A=Z[:,J].copy();S=dot(A,M);useobj=(S.dtype==object or (len(J)*ma(S)*ma(A)>SAFE))
 val=(A.astype(object)*S).sum(1)if useobj else(A*S).sum(1)
 sel=val<=int(d)*D
 if R:
  L=dot(S,H[np.ix_(J,R)]);z2=Z[:,R]
  if D*ma(z2)>SAFE:z2=z2.astype(object)
  sel&=(L==D*z2).all(1)
 return sel
