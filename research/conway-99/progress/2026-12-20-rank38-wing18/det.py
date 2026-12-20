from pathlib import Path
import numpy as np
from collections import Counter
def split(M):
 M=M.copy()%7; ds=[]; ids=[]
 while len(M):
  sel=np.flatnonzero(np.diag(M));i=int(sel[0]) if sel.size else -1
  if i<0:
   q=list(zip(*np.nonzero(M)))
   if not q:break
   i,j=q[0];M[i]=(M[i]+M[j])%7;M[:,i]=(M[:,i]+M[:,j])%7
  d=int(M[i,i]);ds.append(d);idx=np.arange(len(M))!=i;a=M[idx,i];M=(M[idx,:][:,idx]-pow(d,-1,7)*a[:,None]*a[None,:])%7
 det=1
 for d in ds:det=det*d%7
 return len(ds),det,('+'if det in(1,2,4)else'-')
def build(a,b):
 A=np.zeros((39,39),int);A[:3,:3]=np.ones((3,3),int)-np.eye(3,dtype=int)
 for h,S in enumerate([a,b]):
  B=np.array([[(int(x,16)>>j)&1 for j in range(18)]for x in S])
  start=3+18*h;A[start:start+18,start:start+18]=B
  for i in range(18):A[i//6,start+i]=A[start+i,i//6]=1
 return 3*np.eye(39,dtype=int)-A+4*np.ones((39,39),int)
def read():
 return [tuple(l.split())for l in Path(__file__).with_name('inventory.tsv').read_text().splitlines()if l.split()[5]=='3']
if __name__=='__main__':
 from itertools import permutations
 R=read();assert Counter(int(r[6])for r in R)=={0:385,1:86,2:14,3:1}
 D=next(r for r in R if r[6]=='3')
 co=Counter()
 for r in R:
  if r[6]!='0':continue
  cls=None
  for p in permutations(range(3)):
   M=build(D[8:],r[8:])
   M[:3,21:]=M[list(p),21:];M[21:,:3]=M[:3,21:].T
   rk,d,s=split(M)
   assert rk==32
   if cls is None:cls=s;co[(d,s)]+=1
   assert cls==s
 print('d=3 component',D[:8]); print('rank32 determinants for identity shore order:',sorted(co.items()))
 assert sum(v for (d,s),v in co.items()if s=='+')==226
 assert sum(v for (d,s),v in co.items()if s=='-')==159
 print('excluded 226, not excluded 159; all six shore identifications checked')
