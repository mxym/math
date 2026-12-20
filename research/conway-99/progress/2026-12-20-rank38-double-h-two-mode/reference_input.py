"""Build the full (nonlookup) matrix for the single published reference example."""
import sys
from itertools import combinations
import numpy as np
sys.path.insert(0,sys.argv[1])
from export import rows,ker
from det import read,build
def rref(X):
 a=X.copy()%7;k=0;p=[]
 for j in range(a.shape[1]):
  hit=np.flatnonzero(a[k:,j])
  if not len(hit):continue
  z=k+hit[0];a[[k,z]]=a[[z,k]];line=a[k]*pow(int(a[k,j]),-1,7)%7
  a=(a-a[:,j,None]*line)%7;a[k]=line;p.append(j);k+=1
 return a,p
def vec(x):return [x%7,x//7%7,x//49]
G,W,P=next((G,W,P)for t,G,W,P in rows()if len(W)==3)
X=[s for s in combinations(range(18),3)if len({j//6 for j in s})>=2 and all(P[x,y]for x,y in combinations(s,2))and all((int(j in s)+sum(G[j,i]for i in s))<=2 for j in range(18))]
assert len(X)==612
B=np.array([np.isin(np.arange(18),s)for s in X],int);h=B@W.T%7
sh=B.reshape(612,3,6).sum(axis=2)
l=h@np.array([vec(1+49*(32%7)),vec(7+49*(32//7))]).T%7
r=-h@np.array([vec(141),vec(285)]).T%7
i,j=np.argwhere((B[:,0,None]!=0)&np.all(sh[:,None,:]+sh[None,:,:]==2,axis=2)&np.all(l[:,None,:]==r[None,:,:],axis=2)).T
n=len(i);hh=np.c_[h[i],h[j]];_,col=rref(hh);assert len(col)==4;hh=hh[:,col]
H=next(r for r in read()if r[6]=='3');M=build(H[8:],H[8:]);_,p=rref(M);assert len(p)==29
K=M[np.ix_(p,p)];ga,piv=rref(np.c_[K,np.eye(29,dtype=int)]);assert piv[:29]==list(range(29));inv=ga[:,29:]
x=np.c_[B[i],B[j]];b=np.c_[4*np.ones((n,3),int),4-x][:,p];R=(4-b@inv@b.T-4*np.eye(n,dtype=int))%7
print(n,0,*P[0],*(2-(np.arange(18)//6==0).astype(int)))
for t,z in enumerate(x):
 print(sum(1<<int(v)for v in np.flatnonzero(z)if v),int(not any(G[0,k]for k in X[i[t]])),*hh[t])
for row in R:print(*row)
