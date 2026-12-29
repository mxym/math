from HtMixMom import *
from itertools import product
from collections import Counter
def base(d,tab):
 ix,n,L,H,fs,it=d;f=fs[0]-fs[1];P=np.flatnonzero(f==1);N=np.flatnonzero(f==-1);I=np.unique(np.r_[np.arange(n),np.flatnonzero(np.any(fs[:2]!=0,axis=0))]);V=L[I[:,None],I].copy()
 for i,u in enumerate(P):
  a=np.searchsorted(I,u)
  for j,v in enumerate(N):
   b=np.searchsorted(I,v);V[a,b]=V[b,a]=tab[i]>>j&1
 if np.any(V<L[I[:,None],I]) or np.any(V>H[I[:,None],I]):return ('baseLH',)
 return I,V
def makerows(d,I,V,ret=False):
 ix,n,L,H,fs,it=d;O=np.array([i for i in range(99)if i not in I]);k=len(I);pa,pb=np.triu_indices(k,1);C=np.isin(I,[0,1,2]).astype(int)
 if np.any((V@V)[pa,pb]>2-V[pa,pb]):return ('baseMu',)
 if any(np.any(-2*q-4*u[I]-V@u[I]!=0)for u,(q,_)in zip(fs[:2],it[:2])):return ('baseSign',)
 A,B=fs[:2];N=np.flatnonzero(I>=n)
 G=[N[(A[I[N]]<0)&(B[I[N]]<0)],N[(A[I[N]]<0)&(B[I[N]]==0)],N[(A[I[N]]==0)&(B[I[N]]<0)]]
 assert all(i>=n for s in G for i in I[s]) and sum(map(len,G))==len(N)
 def allowed(w,nm,lo,hi):
  if not (0<=nm<=len(w)):return []
  ok=w[((w.sum(1)==nm)&(w>=lo).all(1)&(w<=hi).all(1))]
  return ok
 seeds=[words(len(u))for u in G];xs=[];sz=[]
 for v in O:
  initial=L[v,I[:n]];lo=L[v,I];hi=H[v,I]
  a=2+int(initial@A[:n]);b=2+int(initial@B[:n]);rows=[]
  for h in range(min(a,b,len(G[0]))+1):
   ws=[allowed(w,t,lo[g],hi[g])for g,w,t in zip(G,seeds,[h,a-h,b-h])]
   if not all(len(w)for w in ws):continue
   nrow=int(np.prod([len(w)for w in ws]));x=np.zeros((nrow,k),np.int8);x[:,:n]=initial
   for j,(g,w)in enumerate(zip(G,ws)):
    x[:,g]=np.tile(np.repeat(w,int(np.prod([len(t)for t in ws[j+1:]])),axis=0),(int(np.prod([len(t)for t in ws[:j]])),1))
   x=x[(x@V<=2-x).all(1)]
   sat=(V@V>=2-V).astype(np.int8);np.fill_diagonal(sat,0)
   x=x[((x@sat)*x).sum(1)==0]
   delta=fs[0]-fs[1]
   if len(np.flatnonzero(delta))==18 and np.max(np.abs(delta))==1:
    h=x@(delta[I]>0).astype(np.int8);h3inside=I[(V@(delta[I]>0).astype(np.int8)==3)&(delta[I]==0)]
    assert len(h3inside)==1
    x=x[(h<=2)&~((x[:,np.searchsorted(I,h3inside[0])]>0)&(h>1))]

   if len(x):rows.append(x)
  if not rows:return ('empty',int(v))
  x=np.vstack(rows);rows=[]
  for c in ([0]if fs[0,v]or fs[1,v]or any(L[v,:3])else [0,1]):
   y=x[x@C<=(0 if c else 4)]
   if c and len(np.flatnonzero(fs[0]-fs[1]))==18 and np.max(np.abs(fs[0]-fs[1]))==1:y=y[(y@((fs[0]-fs[1])[I]>0).astype(np.int8))>=1]
   if len(y):rows.append(np.c_[y,np.full(len(y),c,dtype=np.int8)])
  if not rows:return ('emptyC',int(v))
  x=np.vstack(rows);xs.append(x);sz.append(len(x))
 if ret:return I,V,O,C,pa,pb,xs,sz
 return ('pass',sum(sz),max(sz))
