from pathlib import Path
from hashlib import sha256
if not __debug__:raise RuntimeError('enable assertions')
assert sha256(Path('physical.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='2d7de7e92a63f48dcc833d3e9fada623a968ee4e07809e69a6610f924d64cbfe'
from physical import idx,N,C,rhs,ub,eq,Counter,json
rhs[idx['e']]=0
from priced import keep
NN={}
for n,c in keep:
 if n[0]!='p':continue
 _,d,F0=n
 if 6 in d:continue
 G=[set()for i in d]
 for i,j in F0:G[i].add(j);G[j].add(i)
 if any(G[i]&G[j]for i,j in F0):continue
 S=tuple(sorted((d[i],tuple(sorted(d[j]for j in g)))for i,g in enumerate(G)if d[i]>=2))
 T=tuple(sorted((d[i],tuple(sorted(d[j]for j in g)))for i,g in enumerate(G)if d[i]==3 and any(G[i]<=G[j] for j in range(7)if i!=j)))
 E=tuple(sorted(tuple(sorted((d[i],d[j])))+(0,)for i,j in F0))
 n1=('p',S,E,d.count(0),len(F0),0)
 if n1 not in N:continue
 j=N.index(n1)
 NN.setdefault(j,set()).add(T)
assert set(NN)=={j for j,n in enumerate(N) if n[0]=='p'}
assert all(len(v)==1 for v in NN.values())
cost=[min(map(len,NN[j]))if n[0]=='p' else (-1 if n[:2]==('line',3) else 0)for j,n in enumerate(N)]
print('covered counts',[(j,c)for j,c in enumerate(cost)if c>0])
assert [(j,c)for j,c in enumerate(cost)if c>0]==[(31,1),(53,2),(54,2),(56,2),(57,4),(59,1)]

