import numpy as np,itertools as it,collections,math,sys
from pathlib import Path
p=101
T=[(h,j,i)for i in range(25)for j in range(i)for h in range(j)]; ix={t:i for i,t in enumerate(T)}
Z=np.fromfile('C25-null3.bin',np.uint8).reshape(-1,199).astype(np.int64)
def null(A):
 A=A.copy()%p;n=A.shape[1];j=0;ss=[]
 for i in range(n):
  at=np.flatnonzero(A[j:,i])
  if not len(at):continue
  at=int(at[0])+j; A[[j,at]]=A[[at,j]];row=A[j].copy()*pow(int(A[j,i]),-1,p)%p;f=A[:,i].copy();A=(A-f[:,None]*row)%p;A[j]=row;ss.append(i);j+=1
  if j==len(A):break
 w=sorted(set(range(n))-set(ss));v=np.zeros((n,len(w)),dtype=np.int64);v[w]=np.eye(len(w),dtype=np.int64);v[ss]=(-A[:len(ss),w])%p;return v
def key(a,b,c):return ix[tuple(sorted((a,b,c)))]
def rel(a,b):
 L=list(it.combinations((i for i in range(25)if i!=a and i!=b),2))
 return np.array([key(a,*k)for k in L]),np.array([key(b,*k)for k in L])
def lin(M,a,b,k):
 l,r=rel(a,b);return M@null(M[r]-k*M[l])%p
def coeff(i,w):return ((2-w)*pow(w+2,-1,p) if i!=24 else (1-w)*pow(2*(w+1),-1,p))%p
def ratios(a,b):
 return sorted({coeff(b,w)*pow(coeff(a,v),-1,p)%p for v in ([0,1]if a!=24 else[0])for w in range(3 if b!=24 else 2,32)})
if __name__=='__main__':
 for a,b in [(0,1),(0,2),(0,4),(0,7),(0,18)]:
  for r in ratios(a,b):
   B=lin(Z,a,b,r);live=[c for c in range(25)if c not in(a,b)and B[key(a,b,c)].any()]
   if r!=100:assert len(set(live)-{24})<=8
   print(a,b,r,B.shape[1],len(live),' '.join(map(str,live)),flush=True)
