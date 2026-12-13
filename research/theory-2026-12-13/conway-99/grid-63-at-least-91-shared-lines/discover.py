from priced import model
from pathlib import Path
import json
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np
idx,names,C,rhs,ub,eq=model()
ii,jj,vv=zip(*((i,j,v)for j,c in enumerate(C)for i,v in c.items() if v))
M=coo_matrix((vv,(ii,jj)),shape=(len(idx),len(C))).tocsr()
b=np.array([rhs[i]for i in range(len(idx))])

k0=['g','e','Z3','m','tri',('n',3),('n',4)]

f=3*M[idx['e']]+M[idx['Z3']]
R=linprog(-f.toarray().ravel()-1.e-7,A_eq=M[eq],b_eq=b[eq],A_ub=M[ub],b_ub=b[ub],method='highs-ipm',options={'time_limit':50})
print(R.status,R.fun,np.round((M[[idx[z]for z in k0]]@R.x),4)if R.success else '',flush=True)
assert R.success
y=np.zeros(len(idx));y[eq]=-R.eqlin.marginals;y[ub]=-R.ineqlin.marginals
scale=10**9
Y=np.rint(y*scale).astype(np.int64)
Z=Y@M-scale*f.toarray().ravel()
print('minimum high cost bounds slack n0 nz',Z.min(),Y[ub],b@Y,b@Y-scale*45,(Z<=b@Y-scale*45).sum(),(R.x>1.e-7).sum())
Path('cost.json').write_text(json.dumps(Y.tolist())+'\n')
Path('primal.raw').write_text(json.dumps({i:v for i,v in enumerate(R.x)if v>1.e-8}))

