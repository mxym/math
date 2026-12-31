import numpy as np,sys
from gramwire import gram
from allarc import prune
def pairbudget(v,ca,cb,H):
 n=len(H);m=len(v);cE=np.ones((m,m),dtype=bool);cN=np.ones((m,m),dtype=bool)
 for I,J,K in [(27,-9,1),(44,11,-2)]:
  T=I*np.eye(n,dtype=int)+J*H+K; X=gram(T)
  if X is None:return 0,'core'
  P,R,N,D=X;q=K+J*v[:,P].astype(np.int64);d=int(T[0,0]);bn=max(abs(int(x)) for x in N.ravel());gap=n*n*bn*121
  if gap+d*D>=2**60:continue
  co=q@N.astype(np.int64);p=co@q.T
  dr=d*D-np.diag(p)
  vgood=dr>=0
  if len(R):
   if n*n*bn*11*int(abs(T).max())<2**61:
    Z=co@T[np.ix_(P,R)];vgood&=(Z==D*(K+J*v[:,R].astype(np.int64))).all(axis=1)
  dr=np.maximum(dr,0)
  for mode,M in [(0,cN),(1,cE)]:
   cross=np.abs((K+J*mode)*D-p)
   peak=max(int(dr.max()),int(cross.max()))
   step=1<<max(0,peak.bit_length()-29)
   hi=(dr+step-1)//step;lo=cross//step
   M&=(lo*lo<=hi[:,None]*hi[None,:])&vgood[:,None]&vgood[None,:]
 def asints(arr):return [int.from_bytes(p.tobytes(),'little') for p in np.packbits(arr,axis=1,bitorder='little')]
 return prune(v,ca,cb,H,extra=(asints(cE|cN),asints(cE)))
