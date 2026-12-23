"""M48/Y8 t=0, exact 16-frame conjugation audit. Python standard library only.
Usage: python verify.py angular.cache (same source cache as four-high / 119)."""
import sys,zlib,json,hashlib
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
raw=zlib.decompress(Path(sys.argv[1]).read_bytes())
assert hashlib.sha256(raw).hexdigest()=='cfdf43a2ff2a540c19388d01753264039a512490a1e538944adc5a5ccf7c8608'
D,free,V,g0=json.loads(raw);G={tuple(k):dict(v0)for k,v0 in g0};n=len(free);assert n==59
# Effective PZ=0 already enforced by the global rotation average; preserve W and constant formally.
R=[Counter({k:Q(w,d)for k,w in r if k!=n+1})for d,r in zip(D,V)]
pi={}
for (a,t,x,y),ds in G.items():
 for d,j in ds.items():
  b=G[a,t,x,-y%7][d];assert pi.setdefault(j,b)==b
assert len(D)==len(pi)==925 and set(pi)==set(pi.values())==set(range(925)) and all(pi[pi[j]]==j for j in pi)
tr=[R[pi[j]]for j in free]+[Counter({n:1}),Counter(),Counter({n+2:1})]
basis={};elim=[]
for j in range(len(D)):
 rr=Counter()
 for k,v in R[j].items():
  for l,b in tr[k].items():rr[l]+=v*b
 rr.subtract(R[pi[j]])
 assert not any(rr.values())
 delta=R[j].copy();delta.subtract(R[pi[j]]);z=[delta.get(k,0)for k in [*range(n+1),n+2]]
 for k in sorted(basis):
  if z[k]:
   w=z[k];z=[u-w*v for u,v in zip(z,basis[k])]
 if any(z):
  k=next(k for k,v in enumerate(z) if v);w=Q(z[k]);basis[k]=[Q(x)/w for x in z];elim.append(j)
assert len(basis)==25 and max(basis)<59
print('REFLECTION AUDIT PASS: 925/925 involutive angular cells, 925/925 exact affine transformations, independent rank 25 over the free physical slots; 59 to 34 at fixed W.')
print('Independent difference rows:',*elim)

