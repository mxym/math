"""Hashes, 153-coordinate identities and lifting of the deleted families. No optimizer."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import ceil
import json,gzip,hashlib,sys,runpy
p=Path(__file__).resolve().parent
up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2026-12-21-rank40-42-original-three-station'
old=Path(sys.argv[2])if len(sys.argv)>2 else p.parent/'2026-12-24-rank40-pop125'/'verify.py'
def chk(p,h):
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h;return b
a=json.loads(gzip.decompress(chk(up/'rank40.json.gz','2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4')))
pr=json.loads(gzip.decompress(chk(up/'proofs.json.gz','1c4aef0806933be3be63ffe00c39d628f7763e1ba1fabf32919004297ef3523e')))['rows']
chk(old,'14243e1aeffeb9d3360c670cf467a85a9ed9761dbed84ba1148921c80d184d65');make=runpy.run_path(str(old))['make']
ak=(Path(sys.argv[3])if len(sys.argv)>3 else p.parent/'2027-01-02-rank40-positive-cross-stock'/'angular.py')
chk(ak,'eb892c821354986800462149dc90e083f3971d53c46f466d3504b688040b2ec9')
vals=runpy.run_path(str(ak))['vals']
base=dict(a['ie']);native=a['native'];keys='a0 a1 a2 a3 a4 E6 E7 E8 c3 c4 T0 T1 U0 U1'.split();univ=set('016 018 020 024 026 121 125 127 226 228 230 337'.split())
def lift(v):return [*map(F,v[:-1]),*([0]*14),F(v[-1])]
def add(ts):
 n=153;r=[F(0)]*n
 for b,v in ts:
  assert len(v)==n
  for k,x in enumerate(v):r[k]+=b*x
 return r
def obj(k):return add([(50,lift(native['U'+k]))])
o=lift(native['_o']);assert o==[0]*152+[1]
pp=json.loads((p/'prices.json').read_text())
pa=set('018 024 125 228 230 337'.split())
assert sorted(pa)==pp['palette'] and pp['bound']==['triple',1330]
rr=make(a,[],pa)
def row(k,s):
 if k.startswith('abs:'):
  assert s=='e' and k[4:] in univ-pa;return obj(k[4:])
 if k.startswith('['):
  d,t=json.loads(k);assert d=='unres' and t[0]=='color' and s=='e'
  ss,ds=pr[k];assert s==ss;return add([(F(x),lift(base['atom'+j]))for j,x in ds.items()])
 if k in base:
  assert s=='i';return lift(base[k])
 if k.startswith('Q'):
  assert s=='i';p0,b,g=map(int,k[1:].split(':'));assert g in (0,1,2) and g%2==p0
  return add([(F(1,2),lift(native['G018'])),*((x,rr(t,'i'))for x,t in zip(vals(p0,b,g),keys[:10]))])
 if s=='e':
  assert k in ('T0','T1','E8');return rr(k,s)
 C=lift(native['C028']);G=lift(native['G028']);a4=rr('a4','i');c4=rr('c4','i')
 if k=='n28cap':return add([(F(3,2),C),(-1,c4)])
 if k=='r28cap':return add([(1,G),(-1,C),(-1,a4),(1,c4)])
 if k=='capTarget':return add([(1330,o),(1,C),(-1,c4)])
 if k=='24cap':return rr('24no20','i')
 assert k in ('sum/900','c3','stock24/6');return rr(k,s)
assert len(pp['i'])==21 and len(pp['e'])==10 and min(map(F,pp['i'].values()))>0
assert set(k for k in pp['e']if k.startswith('abs:'))=={'abs:'+k for k in univ-pa}
expr=add([(F(w),row(k,s))for s in 'ie' for k,w in pp[s].items()])
assert expr==[-v for v in o]
def dot(x,y):return sum(b*v*w for b,v,w in zip((1,1,1,3),x,y))%7
def opp(x):return tuple(-k%7 for k in x)
V=[x for x in product(range(7),repeat=4) if x<opp(x) and dot(x,x)==4]
N=[{j for j,y in enumerate(V)if dot(x,y)==0}for x in V]
assert len(V)==175 and {len(t)for t in N}=={28}
assert {len(N[i]&N[j])for i in range(175)for j in N[i]}=={3}
print('PASS 21 positive + 10 signed; all 153 coefficients give -1')
print('PASS >=1331 native raw028 unoriented axes with exactly 3 splits; >=23 at one residue, >=2 at one perpendicular pair')
