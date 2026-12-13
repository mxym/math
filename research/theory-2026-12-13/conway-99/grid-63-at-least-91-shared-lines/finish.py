from priced import model,Counter,json,Path
idx,N,C,rhs,ub,eq=model()
y=json.loads(Path('cost.json').read_text())
S=10**9
q=[3*c[idx['e']]+c[idx['Z3']] for c in C]
def Z(j):return sum(y[i]*v for i,v in C[j].items())-S*q[j]
def R():return sum(y[i]*v for i,v in rhs.items())
def adjust():
    for j,n in enumerate(N):
        if n[0]=='assign' and Z(j)<0:y[idx['shape',n[1],n[2]]]+=Z(j)
    for j,n in enumerate(N):
        if n[0]=='line' and Z(j)<0:y[idx['point',n[1],n[3][0]]]+=Z(j)
    d=min(0,min(Z(j)for j,n in enumerate(N)if n[0]=='p'))
    y[idx['points']]-=d
adjust()
print('initial',min(map(Z,range(len(C)))),R(),[y[h]for h in ub])
def narrow():
    J=[j for j in range(len(C))if Z(j)<=R()-45*S]
    while True:
        pos=set();neg=set()
        for j in J:
            for i,v in C[j].items():
                if v>0:pos.add(i)
                if v<0:neg.add(i)
        active={i for i in eq if rhs[i]==0 and i not in pos&neg}
        J1=[j for j in J if not any(i in active and v!=0 for i,v in C[j].items())]
        if len(J)==len(J1):return J
        J=J1
J=narrow()
print(len(J),Counter(N[j][0]for j in J))
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import linprog,LinearConstraint,milp
ii,jj,vv=zip(*((i,j,v)for j,a in enumerate(J)for i,v in C[a].items() if v))
M=csr_matrix((vv,(ii,jj)),shape=(len(idx),len(J)))
b=np.array([rhs[i]for i in range(len(idx))])
k0=['g','e','Z3','m','tri',('n',3),('n',4)]
D=vstack([M[eq],3*M[idx['e']]+M[idx['Z3']]],format='csr');d0=np.append(b[eq],45)
from fractions import Fraction as F
import math
vec=[y]
for k,t in [('Z3',1),('m',-1),('m',1)]:
    f=M[idx[k]].toarray().ravel()
    L=linprog(-t*f-1.e-6,A_eq=D,b_eq=d0,A_ub=M[ub],b_ub=b[ub],method='highs-ds')
    assert L.success
    w={i:-v for i,v in zip(eq+[len(idx)],L.eqlin.marginals)}
    w.update({i:-v for i,v in zip(ub,L.ineqlin.marginals)})
    den=10**9
    vec.append([den,[(i,int(round(v*den)))for i,v in sorted(w.items())if v]])
import sympy as sy
x0={int(i):v for i,v in json.loads(Path('primal.raw').read_text()).items()}
D=sy.Matrix([[C[j][i] for j in x0]+[rhs[i]]for i in eq+ub if any(C[j][i]for j in x0)])
r,p=D.rref()
assert p==tuple(range(len(x0)))
den=sy.ilcm(*(r[i,-1].q for i in p))
vec.append([int(den),[(j,int(r[i,-1]*den))for i,j in enumerate(x0)]])
Path('certificates.json').write_text(json.dumps(vec)+'\n')

