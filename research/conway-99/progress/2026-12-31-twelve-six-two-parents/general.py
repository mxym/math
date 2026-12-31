"""All symmetric O masks; no assumption that the two shores are independent."""
import numpy as np
def write(tmp,i,ctx,deck):
 f,n,E,B,k0,org,ks=ctx;W=f[:,4:8].sum(1)-f[:,:4].sum(1);O=np.r_[np.repeat(np.where(W==1)[0],n[W==1]),np.repeat(np.where(W==-1)[0],n[W==-1])];rr=np.r_[np.arange(4),np.repeat(np.flatnonzero(W==-2),n[W==-2])];assert np.array_equal(rr[:8],np.arange(8)) and len(rr)==26
 F=f[O];w=W[O];fixed=np.c_[F[:,:4]<0,F[:,8:12]<0].astype(int);Y=f[:8,:4]<0;C=np.zeros((8,8),int);C[:,:4]=Y;C[:4,:]=Y.T
 ar=np.arange(12);b=(np.arange(4096)[:,None]>>ar)&1;pc=b.sum(1);ts=F[:,[0,2,4,6]].sum(1)-F[:,[1,3,5,7]].sum(1);out=[]
 for a,k in enumerate(O):
  dr=fixed[a];cm=2-dr[:4]-dr@Y.astype(int);bo=4+4*f[k,4:8]+dr@f[:8,4:8];go=deck(f,n,E,k0,rr,int(k))[0];ls=[]
  valid=(b[:,a]==0)&(pc%2==0)&(pc<=6)&np.all((E[k,O]&(1<<b))!=0,axis=1)&(np.min(2-dr-(dr@C+b@fixed),axis=1)>=0)
  for m in np.flatnonzero(valid):
   v=b[m];di=2*W[k]+4+(v@w)//2-int(dr[4:].sum());tar=cm-v@fixed[:,:4];bn=bo+v@F[:,4:8]
   if go(di,tuple(tar),tuple(bn),14-int(dr.sum()+v.sum()))is not None:ls.append(m)
  out.append(ls)
 with (tmp/f'general-o-{i}.in').open('w')as z:
  print(i,*O,file=z);print(*ts,file=z);print(*(fixed@(1<<np.arange(8))),file=z)
  for ls in out:print(len(ls),*ls,file=z)
