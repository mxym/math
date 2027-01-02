from itertools import combinations
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
import runpy,json,hashlib
p=Path(__file__).resolve().parent
up=p.parent/'2027-01-02-rank40-native-028-triples'/'verify.py'
assert hashlib.sha256(up.read_bytes()).hexdigest()=='0b45adcbcd3e612569c1061e9242e16bdd56163b6bc318b9da372ffb5bc0825e'
g=runpy.run_path(str(up));add,row,rr,o,lift,native=[g[k]for k in ('add','row','rr','o','lift','native')]
U=add([(1,rr('c4','i')),(-1,lift(native['C028'])),(-6,lift(native['C123'])),(594,o)])
T=add([(6,U),(-4,lift(native['G018']))])
for k,r,t,n in [('unitthree',U,1330,21),('unitstars',T,770,23)]:
 data=json.loads((p/('p28-'+k+'.json')).read_text());assert data['palette']==sorted(g['pa'])
 assert data['bound']==[k,t] and len(data['i'])==n and len(data['e'])==10
 assert all(F(w)>0 for w in data['i'].values()) and 'capTarget' in data['i']
 def R(key,s):
  if key=='capTarget':
   assert s=='i';return add([(t,o),(-1,r)])
  return row(key,s)
 assert add([(F(w),R(key,s))for s in 'ie' for key,w in data[s].items()])==[-v for v in o]
 print(k,n,10,'exact -1')
V,N,dot=[g[k]for k in ['V','N','dot']]
i=next(i for i,v in enumerate(V)if v==(2,0,0,0))
E=[(a,b)for a,b in combinations(N[i],2) if b in N[a]]
assert len(E)==42
G=[{j for j,f in enumerate(E)if j!=k and all(dot(V[a],V[b])not in (2,5)for a in e for b in f)}for k,e in enumerate(E)]
assert {len(d)for d in G}=={13}
def maximal(R,P,X):
 if not(P or X):yield R;return
 for v in tuple(P-G[max(P|X,key=lambda q:len(P&G[q]))]):
  yield from maximal(R+[v],P&G[v],X&G[v]);P.remove(v);X.add(v)
z=Counter(map(len,maximal([],set(range(42)),set())))
assert z=={3:112,4:84}
print('PASS >=1331 genuine triples; 6n3-8N>=771; one signed 018 in >=9. Projective templates:',dict(z))
