import numpy as np,collections
from transfer import gram
def build(t,F,L,G,mask,Pi,profilefixed=None):
 W=F[:,4:].sum(1)-F[:,:4].sum(1);O=abs(W)%2;P=1*(W==1);I=1*(W==-2);m=len(F);L=np.array(L);fv=np.c_[np.ones(m,int),F,O,P,I]; V=fv.shape[1];cols=[];limits=[];rhs=[];desc=[]
 def rows(b,label=''):
  q=len(rhs);rhs.extend(map(int,b));desc.extend([(label,v)for v in range(len(b))]);return np.arange(q,len(rhs))
 def col(seq,lo,hi):
  ls=collections.Counter()
  for keys,v in seq:
   if isinstance(keys,(int,np.integer)):ls[int(keys)]+=int(v)
   else:
    for a,b in zip(keys,v):ls[int(a)]+=int(b)
  cols.append(ls);limits.append((int(lo),int(hi)))
 Q=np.r_[np.ones(4,int),np.full(4,2)];di=[]
 for i,(f,n)in enumerate(zip(F,L)):di.append(rows([14*n,*(-4*f-2*Q)*n,0,0,0],('field',i)))
 nb=rows(L,'mass');mom=rows([0]*9,'moms');A,q=gram(t,F,L,G);xm=rows(A[:8,8],'X');ym=rows(A[:8,9],'Y')
 pairE=np.zeros((m,m),int);pairE[np.tril_indices(m)]=[int(x)for x in mask];pairE=np.maximum(pairE,pairE.T);neg=F[:,4:]<0;sees=(F[:,:4]<0).astype(int)@(F[:4,4:]>0).astype(int)
 for i in range(m):
  for j in range(i+1):
   hi=int(L[i]*L[j])if i!=j else int(L[i]*(L[i]-1)//2)
   if not hi:continue
   mm=int(pairE[i,j])
   if (4<=i<8 and W[j])or(4<=j<8 and W[i])or(I[i]and I[j]and t==2)or any(neg[i]&neg[j]&((sees[i]==0)|(sees[j]==0))):mm&=1
   if not mm:return None
   if mm&2:col([(di[i],fv[j]),(di[j],fv[i])],0 if mm&1 else hi,hi)
 for i in range(m):
  w=int(W[i]);fixed=None
  if i<4:fixed=(sum(L*(F[:,i]==-1)*P),sum(L*(F[:,i]==-1)*O)//2)
  if 4<=i<8:fixed=(0,0)
  for tau in range(4):
   for h in range(min(t-int(w==1),2*tau)+1):
    if fixed is not None and fixed!=(h,tau):continue
    if 2*tau-h>12-t-int(w==-1):continue
    d=4+2*w+h-tau
    if not 0<=d<=min(14,16+t-I[i]):continue
    if I[i] and (2*d>h or (t==2 and d)or(t==3 and d and(h,tau)!=(2,1))):continue
    x=(w-3*O[i]*w+2*h-2*tau)//2;y=(3*O[i]-2*tau-w)//2;u=2*tau
    mv=[h*h,u*u,d*d,h*u,h*d,u*d,P[i]*u,P[i]*d,O[i]*d]
    col([(nb[i],1),(di[i][-3:],[-u,-h,-d]),(mom,mv),(xm,F[i]*x),(ym,F[i]*y)],0,L[i])
 root=rows([1],'convex')[0]
 for ip,(e,ep,a,k)in enumerate(Pi):
  if profilefixed is not None and ip!=profilefixed:continue
  # Sum P*d_I=6t+ep-a/2; Sum O*d_I=4*12+2*(2t-12)+(2ep+a)-e
  pi=6*t+ep-a//2;oi=48+2*(2*t-12)+2*ep+a-e
  nI=16+t;pu=2*ep+a
  # A^2=12I-A+2J
  vv=[12*t-2*ep+2*t*t,144-2*e+288,12*nI-2*k+2*nI*nI,12*t-pu+24*t,2*t*nI-pi,24*nI-oi,pu,pi,oi]
  col([(root,1),(mom,-np.array(vv))],0,1)
 return cols,limits,rhs
