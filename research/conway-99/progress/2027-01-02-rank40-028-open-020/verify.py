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
def finite():
 from itertools import combinations
 def dop(a,b):return sum(i*j*k for i,j,k in zip(a,b,[1,1,1,3]))%7
 W=[w for w in product(range(7),repeat=4)if w<tuple(-x%7 for x in w)and dop(w,w)==4];assert len(W)==175
 N=[{j for j,y in enumerate(W)if dop(x,y)in(0,1,6)}for x in W]
 Z=[{j for j,y in enumerate(W)if dop(x,y)==0}for x in W]
 ans={(0,0,0,0)};V=range(len(W))
 def rec(q,P,e,t):
  n=len(q);ans.add((n,e,n*(n-1)//2-e,t))
  while P:
   i=min(P);P.remove(i);g=q&Z[i]
   rec(q|{i},P&N[i],e+len(g),t+sum(v in Z[u]for u,v in combinations(g,2)))
 rec({0},N[0].copy(),0,0)
 assert len(ans)==30 and max(v[0]for v in ans)==8 and all(t+b>=n-2 for n,e,b,t in ans)
 W=[w for w in product(range(7),repeat=2)if w<tuple(-x%7 for x in w)and sum(x*x for x in w)%7==4]
 assert len(W)==4
 for m in range(5):
  for q in combinations(W,m):
   E=sum(sum(x*y for x,y in zip(a,b))%7==0 for a,b in combinations(q,2));T=m*(m-1)//2-E
   assert E<=m//2 and T>=2*m-4
 print('finite 028: 30 native rows, native cap 8; four nonnative rays with orthogonal matching')
finite()
for stem in ('broad','no20'):
 q=json.loads((p/(stem+'.json')).read_text());open20=stem=='broad'
 # Retain ALL charged types in the semantic row-builder. Their old absence multipliers are released below.
 pa=univ-({'016','026','121'} if open20 else {'016','026','121','020'})
 rr=make(a,[],pa)
 def row(k,side):
  if k.startswith('['):
   dep,tag=json.loads(k);kind,vs=pr[k];assert dep=='unres' and tag[0]=='color' and kind==side
   return add([(F(x),lift(base['atom'+j]))for j,x in vs.items()])
  if k.startswith('abs:'):
   assert side=='e' and k[4:]in univ-pa;return obj(k[4:])
  if side=='e':
   assert not open20 and k in ('T0','T1');return rr(k,side)
  if k in base:return lift(base[k])
  if k.startswith('Q'):
   a0,b,g=map(int,k[1:].split(':'));assert g in(0,1,2)and g%2==a0
   return add([(F(1,2),lift(native['G018'])),*((x,rr(t,'i'))for x,t in zip(vals(a0,b,g),keys[:10]))])
  if k=='fan1':return add([(1,lift(native['G018'])),(-3,rr('c4','i')),(3,lift(native['C028'])),(3,rr('T0','i'))])
  if k=='fac(1, (-2, 0, 1, 4))':
   return add([(-2,rr('a4','i')),(2,rr('c4','i')),(1,rr('T1','i')),(2,lift(native['G028'])),(-2,lift(native['C028']))])
  if k=='24cap':assert not open20;return rr('24no20','i')
  assert k in ('c3','E8','recE826','recE827','stock24/2','stock24/7','sum/800','sum/900','sum/1000');return rr(k,side)
 # Rather than assuming positive labels absent, move their exact contributions to the claimed full target.
 release={'abs:127','abs:226'}if open20 else {'abs:226'}
 t=q['e'];assert all(k in t for k in release)
 actual=add([(F(w),row(k,side))for side in 'ie'for k,w in q[side].items()if k not in release])
 assert all(F(w)>0 for w in q['i'].values())
 if open20:
  b=3722534041;assert F(q['bound'])==F(35259854936,b)
  goal=add([(F(24259200,b),obj('127')),(F(195885312,b),obj('226')),(1,lift(native['G020'])),(-F(35259854936,b),o)])
 else:
  assert F(q['bound'])==F(450498637,236376)
  goal=add([(1,obj('127')),(F(57,7),obj('226')),(-F(450498637,236376),o)])
 assert actual==goal
 print(stem,'PASS',len(q['i']),len(q['e'])-len(release),'rows on 153 coordinates')
