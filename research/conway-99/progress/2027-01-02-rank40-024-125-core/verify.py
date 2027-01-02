"""Eight exact identities on the absence-free or double-absent rank-40 chart."""
from fractions import Fraction as F
from functools import cache
import base64, gzip,hashlib,json,math,sys
from pathlib import Path
p=Path(__file__).resolve().parent
s=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'2026-12-21-rank40-42-original-three-station'
def get(file,h):
 data=file.read_bytes()
 assert hashlib.sha256(data).hexdigest()==h
 return json.loads(gzip.decompress(data))
x=get(s/'rank40.json.gz','2d9612bfbc5f2d9cc944f8d479917bd6e42263d3af8c218fa03588df496c7ea4')
old=get(s/'proofs.json.gz','1c4aef0806933be3be63ffe00c39d628f7763e1ba1fabf32919004297ef3523e')['rows']
assert x['rank']==11 and len(x['basis'])==139  # upstream reduction rank; station rank is fixed by the file hash
Q=dict(x['ie']);N=x['native'];n=139
@cache
def frac(x):return F(x)
@cache
def leaf(k):return tuple(map(frac,Q[k]if k in Q else N[k]))
def add(ts):
 c,vs=zip(*ts)
 return tuple(sum(a*b for a,b in zip(c,rs)if b)for rs in zip(*vs))
def obj(t):return add([(50,leaf('U'+k))for k in t.split('+')])
o=leaf('_o');assert o==(0,)*(n-1)+(1,)
def getrow(k,A,s):
 if k.startswith('abs:'):
  assert s=='e'and k[4:]in A;return obj(k[4:])
 if k.startswith('['):
  domain,tag=json.loads(k);assert domain=='unres' and tag[0]in('color','cone')
  side,ds=old[k];assert side==s
  return add([(frac(z),leaf('atom'+j))for j,z in ds.items()])
 if s=='e':raise ValueError(k)
 assert s=='i'
 if k in Q:return leaf(k)
 ext={'Hof014':[(1,leaf('G222')),(-1,leaf('G014'))],'V2772':[(2772,o),(-1,obj('121'))],'Vorth':[(1386,o),(F(1,2),obj('024')),(-1,obj('121'))],'127from016':[(1,obj('127')),(-1,obj('016'))],'Dbound':[(100 if A else 188,o),(-1,obj('016'))],'Fbound':[(4 if A else 40,o),(-1,leaf('G014'))]}
 return add(ext[k])
ps=sum([json.loads((p/f'prices-{j}.json').read_text())for j in range(4)],[])
names=['016+024+125','024+026+125','024+125+228','016','020','026','228','230+337']
expected=[56,341,946,60,128,14972,3300,4893]
assert len(ps)==len(names)==len(expected)
for i,(d,ob,bnd)in enumerate(zip(ps,names,expected)):
 A={'024','125'} if i>=3 else set()
 assert d['obj']==dict.fromkeys(ob.split('+'),1)
 terms=[(1,obj(ob)),(-F(d['bound']),o)]
 for side in ('i','e'):
  for k,c in d[side].items():
   c=F(c);assert side=='e'or c>0;terms.append((-c,getrow(k,A,side)))
 assert add(terms)==(0,)*n
 b=F(d['bound']);m=2 if ob in ('016','020','026')else 1
 assert m*math.ceil(b/m)==bnd
 print(i,ob,b,'=>',bnd,len(d['i']),len(d['e']),'PASS')
assert F(ps[1]['i']['Dbound'])==F(1986,203) and F(ps[2]['i']['Dbound'])==8
assert F(ps[4]['i']['Dbound'])==F(846,43) and F(ps[5]['i']['Dbound'])==F(2984,11) and F(ps[6]['i']['Dbound'])==16
assert obj('024')==leaf('G024') and obj('016')==leaf('G016')
print('PASS optional unreleased ordinary slacks.')
