from itertools import combinations,product
from pathlib import Path
from collections import Counter
import numpy as np
def ker(M):
 M=M.copy()%7;k=0;pi=[]
 for j in range(M.shape[1]):
  ids=np.nonzero(M[k:,j])[0]
  if len(ids):
   i=k+ids[0];M[[i,k]]=M[[k,i]];row=M[k]*pow(int(M[k,j]),-1,7)%7;M=(M-M[:,j,None]*row)%7;M[k]=row;k+=1;pi.append(j)
 return np.array([[(1 if i==j else -int(M[pi.index(i),j])%7 if i in pi else 0)for i in range(M.shape[1])]for j in range(M.shape[1])if j not in pi])
def rows():
 for ln in Path(__file__).with_name('inventory.tsv').read_text().splitlines():
  t=ln.split()
  if t[5]!='3' or t[6]=='0':continue
  G=np.array([[(int(r,16)>>i)&1 for i in range(18)]for r in t[8:]])
  L=3*np.eye(18,dtype=int)-G;W=ker(np.vstack([L,np.ones((1,18),int)]));assert len(W)==int(t[6])
  F=(np.arange(18)//6);P=2-G-(F[:,None]==F[None,:]).astype(int)-G@G
  np.fill_diagonal(P,0);assert min(P.flatten())>=0 and all(P.sum(axis=1)==20)
  yield t[:8],G,W,P
def projective(d):
 for c in product(range(7),repeat=d):
  if any(c) and next(v for v in c if v)==1: yield c

def witness(w,P):
 for i,x in enumerate(w):
  h=[sum(int(P[i,j]) for j,y in enumerate(w) if y==k) for k in range(7)]
  for k in range(7):
   l=(-int(x)-k)%7
   if (k!=l and h[k]!=h[l]) or (k==l and h[k]%2): return i,k,l,h[k],h[l]
 return None

if __name__=='__main__':
 cs=Counter();total=0
 for t,G,W,P in rows():
  d=len(W);cs[d]+=1
  for c in projective(d):
   w=np.array(c)@W%7
   assert all(sum(w[6*i:6*i+6])%7==0 for i in range(3))
   wit=witness(w,P)
   assert wit is not None
   print(*t[:4],d,''.join(map(str,c)), *wit)
   total+=1
 assert cs=={1:86,2:14,3:1} and total==255
 print('component counts', sorted(cs.items()), 'directions',total, 'exports',total)
