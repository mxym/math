from check import *
from scipy.sparse import coo_matrix,hstack,vstack
from scipy.optimize import linprog
import numpy as np
from functools import reduce
from math import gcd
def separate(eq,ub,bds):
 c=eq+ub;I=[];J=[];V=[]
 for i,(terms,z)in enumerate(c):
  for j,h in terms:I.append(i);J.append(j);V.append(h)
 A=coo_matrix((V,(I,J)),shape=(len(c),len(bds))).tocsr()
 m=len(eq);n=len(bds);rhs=np.array([b for _,b in c])
 C=vstack([A,-A[:m]]);R=hstack([C,-np.ones((C.shape[0],1))]);r=linprog(np.r_[np.zeros(n),1],A_ub=R,b_ub=np.r_[rhs,-rhs[:m]],bounds=[(0,z)for z in bds]+[(0,None)],method='highs-ds')
 assert r.status==0 and r.fun>1e-9
 a=r.ineqlin.marginals;v=np.r_[a[:m]-a[len(c):],a[m:len(c)]]
 for scale in [100,1000,10000,100000,1000000,10000000,100000000,1000000000]:
  y=list(map(int,np.rint(v*scale)));dy=reduce(gcd,y,0)or 1;y=[k//dy for k in y]
  row=[[(i,k)for i,k in enumerate(d)if k]for d in [y[:m],y[m:]]]
  gap=proof(row,eq,ub,bds)
  if gap>0:return row,gap
 assert False
if __name__=="__main__":
 ds,jj=inputs();prices=[]
 for la in jj:
  ix,h,S,T,*b=la;eq,ub,bds=rows(ds[ix],S,T,b);pf,gap=separate(eq,ub,bds);prices.append(pf);print(ix,gap,flush=True)
 (p/"dual.json").write_text(json.dumps(prices,separators=(",",":"))+"\n")
