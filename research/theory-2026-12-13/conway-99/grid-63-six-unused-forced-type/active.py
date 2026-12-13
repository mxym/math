from pathlib import Path
from hashlib import sha256
if not __debug__:raise RuntimeError('enable assertions')
assert sha256(Path('physical.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='2d7de7e92a63f48dcc833d3e9fada623a968ee4e07809e69a6610f924d64cbfe'
from physical import idx,N,C,rhs,ub,eq,Counter,json
rhs[idx['e']]=0
sizes=[n[2].count((3,3,0))if n[0]=='p' else 0 for n in N]
P=[int(w==4)for w in sizes]
H=[int(w>0)for w in sizes]
F=dict(F=P,H=H,A=sizes)
assert [(j,sizes[j],N[j][3]) for j in range(len(N)) if H[j]]==[(48,1,1),(51,1,1),(56,2,1),(57,4,1),(63,1,1)]
print('active point columns',[(j,sizes[j])for j in range(len(N))if H[j]])
# Degree-four line count (None: unrestricted), statistic, sign, strict signed threshold
tests=[(5,'F',1,15),(5,'H',1,16),(5,'A',-1,-58),(None,'F',-1,-2)]

