"""Standard-library full replay of all one-unit orientations, SHA-pinned literal unbounded integer checks."""
import os,runpy,gzip,hashlib,base64,json
from pathlib import Path
from collections import Counter
os.chdir(Path(__file__).resolve().parent)
raw=gzip.decompress(base64.b64decode(Path('prices.b64').read_text().strip(),validate=True))
assert hashlib.sha256(raw).hexdigest()=='b595e99f422be05a87baa26db0ac2efdacc4c66be1929f662408264138e868f1'
pr=json.loads(raw);un=set(pr);ct=Counter();ncol=0;min_gap=None
Y=runpy.run_path('moments.py');m=runpy.run_path('paired.py');g=Y['g'];A=g['A'];Z=g['zz'];ids=g['ids']
def check(k,data):
 global ncol,min_gap
 assert k in un;un.remove(k);r,C=data[:2];n,gap,s=pr[k]
 assert n==len(C) and gap>0 and len(s)==len(dict(s)) and all(type(i)is type(v)is int and 0<=i<len(r)and v!=0 for i,v in s)
 assert sum(r[i]*v for i,v in s)==-gap
 assert all(len(c)==len(r)and sum(c[i]*v for i,v in s)>=0 for c in C)
 ncol+=n;min_gap=gap if min_gap is None else min(min_gap,gap)
for p,q in g['orbs']:
 for b in g['boards'](p,q,(0,)):
  zz=[]
  for eps in (1,-1):
   f=[1]*8+[-1]*8
   T=[(eps*Z[t]+(3 if i==p else -int(A[i]>>p&1))-(3 if i==q else -int(A[i]>>q&1)))//2-f[i] for i,t in enumerate(b)]
   zz.append([i for i,u in enumerate(T)if abs(u)==2])
  shape=tuple(map(len,zz));ct[shape]+=1
  if shape!=(0,1):continue
  assert b.count(7)+b.count(8)==1
  tt=[(Z[t]+(3 if i==p else -int(A[i]>>p&1))-(3 if i==q else -int(A[i]>>q&1)))//2-f[i] for i,t in enumerate(b)]
  assert sum(tt[i]==1 for i in ids(A[p]))==sum(tt[i]==-1 for i in ids(A[q]))==2
  for a in range(2,6):
   k=''.join(map(str,b))+'-'+str(a)
   if k in pr:check(k,Y['datasets'](b,a,0))
   else:
    for e in (0,1):check(k+'-'+str(e),m['data'](b,a,e))
assert ct=={(0,0):4,(1,1):5,(0,1):6,(1,0):6} and not un
assert len(pr)==25 and ncol==62272 and min_gap==80
print('PASS',dict(ct),'centered orientations; six mixed with unit sign fixed, 24 shore budgets, 25 exact prices,',ncol,'integer columns, minimum strict gap',min_gap)
