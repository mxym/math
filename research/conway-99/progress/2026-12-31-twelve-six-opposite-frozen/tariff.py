import numpy as np
from scipy.sparse import csr_matrix,hstack,eye
from scipy.optimize import linprog
def check(model,pr):
 if model is None:return True,1
 if not pr:return False,0
 X,b,h=model;y=np.zeros(len(b),np.int64)
 for j,v in pr:
  if not(0<=j<len(b))or y[j]or abs(v)>10**10:return False,0
  y[j]=v
 # sparse dot is safe under explicit data/growth check. Accumulate the final debit in Python integers.
 if X.nnz:
  sz=np.asarray(abs(X).sum(axis=0)).ravel()
  assert int(max(sz))*max(abs(int(a))for a in y)<2**62
 z=X.T@y
 gap=sum(int(t)*int(v)for t,v in zip(y,b))-sum(max(0,int(t))*int(v)for t,v in zip(z,h))
 return gap>0,gap
def get(model,prev=None):
 if model is None:return 'EMPTY',[]
 X,b,h=model
 if prev and check(model,prev)[0]:return 'CUT',prev
 m,n=X.shape
 if not n:return 'RELAX',None
 rr=linprog(np.r_[np.zeros(n),-1],A_eq=hstack((X,csr_matrix(-b[:,None]))),b_eq=np.zeros(m),A_ub=hstack((eye(n),csr_matrix(-h[:,None]))),b_ub=np.zeros(n),bounds=[(0,None)]*n+[(0,1)],method='highs',options={'time_limit':30,'threads':1})
 if not rr.success:return 'TIME',None
 if rr.fun<-.01:return 'RELAX',None
 y=rr.eqlin.marginals
 for z in (1,2,6,12,30,120,840,30000,10**6,10**8):
  if max(abs(y))*z>10**10:continue
  V=np.rint(y*z).astype(np.int64);pr=[[int(k),int(V[k])]for k in np.flatnonzero(V)]
  if check(model,pr)[0]:return'CUT',pr
 return 'ROUND',None
