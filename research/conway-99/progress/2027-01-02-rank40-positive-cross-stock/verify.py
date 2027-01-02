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
vals=runpy.run_path(str(p/'angular.py'))['vals']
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
prices=[]
for fn,expected in [('left','018 024 125 228 337'),('right','018 024 228 230 337')]:
 pp=json.loads((p/(fn+'.json')).read_text());pa=set(expected.split());assert pp['palette']==sorted(pa)
 rr=make(a,[],pa)
 def row(k,s):
  if k.startswith('abs:'):
   assert s=='e'and k[4:]in univ-pa;return obj(k[4:])
  if k.startswith('['):
   d,t=json.loads(k);assert d=='unres' and t[0]=='color' and s=='e'
   ss,ds=pr[k];assert s==ss;return add([(F(x),lift(base['atom'+j]))for j,x in ds.items()])
  if k in base:
   assert s=='i';return lift(base[k])
  if k.startswith('Q'):
   assert s=='i';a0,b,d=map(int,k[1:].split(':'));assert d in (0,1,2)and d%2==a0
   return add([(F(1,2),lift(native['G018'])),*((x,rr(t,'i'))for x,t in zip(vals(a0,b,d),keys[:10]))])
  if k in ('22cap','stock22/6'):
   assert s=='i';u=10 if k=='22cap'else 40
   return add([(1,rr('22no20'if k=='22cap'else k,'i')),(F(u,2),obj('337'))])
  if k=='24cap':
   assert s=='i';return rr('24no20','i')
  if s=='e':
   assert k in ('T0','T1','E8')
  else:
   assert k.startswith(('c4chord','c4nnchord','sum/'))
  return rr(k,s)
 expr=add([(F(w),row(k,s))for s in 'ie'for k,w in pp[s].items()])
 assert expr==[-v for v in o]
 i={k:F(w)for k,w in pp['i'].items()};e={k:F(w)for k,w in pp['e'].items()}
 assert len(i)==23 and len(e)==15 and min(i.values())>0
 assert set(k for k in e if not k.startswith(('abs:','[')))=={'T0','T1','E8'}
 assert {k for k in e if k.startswith('abs:')}=={'abs:'+k for k in univ-pa}
 released={k:-e['abs:'+k]for k in ['125','127','226','230']if k not in pa};assert min(released.values())>0
 j=i['22cap']/4;v=-e['E8']+F(3,2)*j
 b=-e['abs:020']+2*v;c=(6*i['24cap']+15*(v+max(-e['T0'],-e['T1'])+3*j))/2
 assert v>0 and b>0 and c>0 and e['T0']==e['T1']<0
 prices.append((released,b,c))
 print(fn,'23+15 -> minus one; numerator prices',released,'release020',b,'release024',c)
assert ceil(1/prices[0][0]['230'])==999 and ceil(1/prices[1][0]['125'])==1454
print('PASS raw016,020,026 absent, N127=N226=0 -> N125>=1454 and N230>=999')
