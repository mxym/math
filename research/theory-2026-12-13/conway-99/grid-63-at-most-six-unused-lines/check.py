from priced import model,Counter,json,Path
idx,N,C,rhs,ub,eq=model()
y=json.loads(Path('cost.json').read_text())
S=10**9
q=[c[idx['e']]+c[idx['Z3']] for c in C]
def Z(j):return sum(y[i]*v for i,v in C[j].items())-S*q[j]
def R():return sum(y[i]*v for i,v in rhs.items())
if not __debug__:raise RuntimeError('enable assertions')
assert len(y)==len(idx) and all(type(v)is int for v in y)
assert all(y[i]>=0 for i in ub)
assert all(y[i]==0 for i in set(range(len(idx)))-set(eq)-set(ub))
mn=min(map(Z,range(len(C))))
print('rows/columns/equalities/upper',len(idx),len(C),len(eq),len(ub))
print('scale/upper multipliers/minimum/rhs/threshold',S,*(y[i]for i in ub),mn,R(),20*S)
assert mn>=0 and R()<20*S
print('e+3Z<=19; Z<=6; Z=6 implies e<=1 and no marked corner.')

