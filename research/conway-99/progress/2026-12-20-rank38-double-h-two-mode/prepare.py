from pathlib import Path
import sys,struct
import numpy as np
from itertools import permutations
sys.path.insert(0,sys.argv[1])   # previous 18-site inventory
from export import rows
from det import build,read,split
from itertools import combinations
t,G,W,P=next(r for r in rows()if len(r[2])==3)
X=[]
for x in combinations(range(18),3):
 if len(set(i//6 for i in x))<2 or not all(P[i,j]for i,j in combinations(x,2)):continue
 if any(2-int(i in x)-sum(G[i,j]for j in x)<0 for i in range(18)):continue
 X.append(x)
assert len(X)==612 and sum(G[i,j]*G[j,k]*G[k,i] for i,j,k in combinations(range(18),3))==0
with open('instance.txt','w') as f:
 print(*W.ravel(),file=f);print(*P.ravel(),file=f);print(len(X),file=f)
 for x in X:print(*x,file=f)
A=np.array([np.isin(np.arange(18),x)for x in X],int);np.savetxt('h-graph.txt',G,fmt='%d')
def vc(i):return [i%7,i//7%7,i//49]
Z=np.array([vc(i)for i in range(343)])@W%7;idx={tuple(w):i for i,w in enumerate(Z)}
neg=[next(j for j in range(18)if np.all((W[:,i]+W[:,j])%7==0))for i in range(18)]
assert all(i!=j and i//6==j//6 for i,j in enumerate(neg)) and np.array_equal(G[np.ix_(neg,neg)],G)
def shore(p):
 out=[]
 for u in permutations(range(6)):
  H=[-1]*18;H[:6]=[6*p[0]+i for i in u]
  for j in [1,2]:
   for i in range(6):H[6*j+i]=next(k for k in range(6*p[j],6*p[j]+6)if G[H[6*(j-1)+i],k])
  if np.array_equal(G[np.ix_(H,H)],G):out.append(H)
 assert len(out)==2 and all(neg[i]==j for i,j in zip(out[0],out[1]))
 return out[0]
with open('automorphisms.txt','w')as f:
 for p in permutations(range(3)):
  h=shore(p);print(*(idx[tuple(w[h])]for w in Z),file=f)
d=next(r for r in read()if r[6]=='3');M=build(d[8:],d[8:]);assert split(M)==(29,4,'+')
def inv_basis(m):
 n=len(m);a=m.copy()%7;k=0;ids=[]
 for j in range(n):
  ii=np.flatnonzero(a[k:,j])
  if len(ii)==0:continue
  s=k+ii[0];a[[s,k]]=a[[k,s]];row=a[k]*pow(int(a[k,j]),-1,7)%7;a=(a-a[:,j,None]*row)%7;a[k]=row;k+=1;ids.append(j)
 R=m[np.ix_(ids,ids)]%7;b=np.c_[R,np.eye(k,dtype=int)]
 for j in range(k):
  q=j+np.flatnonzero(b[j:,j])[0];b[[q,j]]=b[[j,q]];row=b[j]*pow(int(b[j,j]),-1,7)%7;b=(b-b[:,j,None]*row)%7;b[j]=row
 c=b[:,k:];assert np.array_equal(R@c%7,np.eye(k,dtype=int));return ids,c
ids,inv=inv_basis(M);assert len(ids)==29
def own(start):
 v=np.zeros((612,39),dtype=int);v[:,start:start+18]=A;return v[:,ids]
L,R=own(3),own(21);p=np.full(29,4)
parts=[np.array([p@inv@p%7]),-L@inv@p%7,-R@inv@p%7,L@inv@L.T%7,R@inv@R.T%7,L@inv@R.T%7]
with open('principal.dat','wb') as f:
 for a in parts:f.write(np.array(a,np.uint8).tobytes())
