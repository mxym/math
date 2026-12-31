from blind2 import *
from scipy.sparse import csr_matrix,vstack,hstack,eye

from collections import Counter
import json
def p3flags():
 fs=[tuple(map(int,l.split())) for l in Path('canon2.txt').read_text().splitlines()]
 return [(i,f) for i,f in enumerate(fs) if len(set(x for k,v in enumerate(pairs) if f[2]>>k&1 for x in v))==3]
def sub(f,prof):
 K=graph(f);b,l=prof;vb=np.array([[(w>>i)&1 for i in range(7)] for w in b],dtype=int)
 M=2+12*np.eye(28,dtype=int)-K-K@K;M[21:,21:]-=vb.T@vb
 sh=[];S=[];categories=sorted(set(l));lc=Counter(l)
 for a,b,c in product(range(7),repeat=3):
  if [a,b,c].count(0)>1:continue
  for km,m in enumerate(categories):
   ix=[a,b+7,c+14]+[i+21 for i in I if m>>i&1]
   if any(M[i,j]<=0 for i,j in combinations(ix,2)):continue
   v=np.zeros(28,dtype=int);v[ix]=1
   if (K@v+v>2).any():continue
   S.append(v);sh.append(km)
 V=np.array(S);i,j=np.triu_indices(28);C=csr_matrix((np.ones(len(sh),dtype=int),(sh,list(range(len(sh))))),shape=(len(categories),len(sh)))
 A=vstack([csr_matrix((V[:,i]*V[:,j]).T),C]);r=np.r_[M[i,j],np.array([lc[k] for k in categories])]
 key=V[:,:21]@np.array([1<<i for i in range(21)]);kk,ii=np.unique(key,return_inverse=True);ids=list(range(len(key)));Z=csr_matrix((np.ones(len(ids),int),(ii,ids)),shape=(len(kk),len(ids)))
 A=vstack([hstack([A,csr_matrix((len(r),len(kk)),dtype=int)]),hstack([Z,eye(len(kk),format='csr',dtype=int)])]).tocsr()
 return A,np.r_[r,np.ones(len(kk),dtype=int)],np.ones(A.shape[1],dtype=int)
