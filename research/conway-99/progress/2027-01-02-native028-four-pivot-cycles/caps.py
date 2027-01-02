# common-cap witness at the integral 749 boundary
import numpy as np,json,sys
from itertools import combinations
from pathlib import Path
from collections import Counter
def tests(m,z):
 edges=[(u,v)for u,v in combinations(range(len(m)),2)if m[u,v]]
 rows=[]
 for s in (1,-1):
  zz=s*z
  for e,f in combinations([p for p in edges if all(zz[t]==1 for t in p)],2):
   if len(set(e+f))!=4 or np.any(m[np.ix_(e,f)]):continue
   cap=np.flatnonzero(m[e[0]]*m[e[1]]*m[f[0]]*m[f[1]]*(zz==-1))
   if not len(cap):continue
   c=int(cap[0]);S=list(e+f)+[c];v=-1+(m[:,S].sum(axis=1))+zz;v[S]-=3
   if v.min()<-2 or v.max()>0 or sum(v==-2)!=1:
    rows.append(('cannot',S,s))
   else:rows.append(('pivot',int(np.flatnonzero(v==-2)[0]),S,s))
 return rows
