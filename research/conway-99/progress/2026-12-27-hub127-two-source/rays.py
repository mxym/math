"""A common-integer real Gram test for additional 127 rays. No floating point."""
from common import *
from frames import frames as make_frames, W
import numpy as np, json,zlib,base64,sys
from pathlib import Path
frames=list(make_frames());ws=np.array([[0]+sum((list(r)for r in W(f)),[])for f in frames],dtype=np.int8);assert len(frames)==1600 and np.all((ws.astype(int)**2).sum(axis=1)==72)

def ei(A):
 n=len(A);L=1024;reg=16;aa=[[int(reg*A[i,j])+(i==j)for j in range(n)]+[reg*L*(i==j) for j in range(n)]for i in range(n)];d=1
 for k in range(n):
  piv=aa[k][k];row=aa[k]
  for i in range(n):
   if i==k:continue
   t=aa[i][k];g=aa[i]
   if t:aa[i]=[(piv*x-t*y)//d for x,y in zip(g,row)]
   elif piv!=d:aa[i]=[(piv*x)//d for x in g]
  d=piv
 R0=np.array([[(2*x+d)//(2*d)for x in g[n:]]for g in aa],dtype=np.int64)
 assert np.all(np.abs(2*((reg*A+np.eye(n,dtype=np.int64))@R0-reg*L*np.eye(n,dtype=np.int64))) <= np.abs(reg*A+np.eye(n,dtype=np.int64)).sum(axis=1)[:,None]+1)
 M=L*(R0+R0.T)-R0.T@A@R0
 return L,M
def exactone(state,qi):
 C,G,pool,color=state;p,n,y,z,r,V=color;C=list(C);cc=len(C);Q=np.array([[27*(i==j)+1-9*(G[i]>>j&1)for j in range(cc)]for i in range(cc)],dtype=np.int64)
 L,M=ei(Q);ls=L*L
 dh=[-2]+[2 if k in(12,13)else 0 for k in range(14)]+[-int(12 in ij or 13 in ij)for ij in R];w0=2*np.array(V)-np.array(dh)
 base=next(k for k,f in enumerate(frames)if np.all(ws[k]==w0)or np.all(ws[k]==-w0))
 ii=np.flatnonzero((ws@(np.array(r)+4*np.array(p)))==0);ii=np.array([j for j in ii if j!=base and frames[j][0]!=frames[base][0]],dtype=int)
 ok=[False]*len(ii)
 for k,i in enumerate(ii):
  ok[k]=all( (d@d)>=14 and not ((d@d)in(18,26)and abs(d).max()<=1)for d in ((w0+ws[i])//2,(w0-ws[i])//2))
 ii=ii[ok];o=ws[ii,:][:,C].astype(np.int64);R_=o@M;b=72*ls-63*(R_*o).sum(axis=1);ok=b>=0
 # All Q and integer multiplier entries below are well under 2^63; check the potentially squared residual explicitly.
 assert abs(M).max()<100000000 and abs(R_).max()<1000000000 and abs(b).max()<1000000000
 md=[]
 for e,ol in pool.items():
  inc=np.array(ol,dtype=np.uint64);qc=1-9*np.array([inc>>np.uint64(j)&np.uint64(1) for j in range(cc)],dtype=np.int64).T
  be=28*ls-(qc*(qc@M)).sum(axis=1);cross=ls*ws[ii,e].astype(np.int64)[:,None]-R_@qc.T
  assert abs(cross).max(initial=0)<300000000 and abs(be).max(initial=0)<2000000000
  ok&=((b[:,None]*be[None,:]>=63*cross**2)&(be[None,:]>=0)).any(axis=1)
 return base,list(map(int,ii[ok]))
if __name__=='__main__':
 data=json.loads(zlib.decompress(base64.b85decode((Path(__file__).resolve().parent/'rays.b85').read_text().strip())))
 todo={i:(b,li)for i,b,li in data}
 lo,hi=map(int,sys.argv[1:3])if len(sys.argv)>=3 else(0,702)
 for i,(ti,di,q)in enumerate(diagrams()):
  if lo<=i<hi:assert exactone(seed(q),i)==todo[i]
 print('PASS',hi-lo,'rays-cache rows',sum(len(todo[i][1])for i in range(lo,hi)),flush=True)
