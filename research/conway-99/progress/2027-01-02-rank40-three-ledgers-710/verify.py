"""Five exact identities on the original rank-40 affine space; no optimizer."""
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
  domain,tag=json.loads(k);assert(domain=='unres' or(domain=='convex'and {'018','026'}<=A))and tag[0]in('color','cone')
  side,ds=old[k];assert side==s
  return add([(frac(z),leaf('atom'+j))for j,z in ds.items()])
 if s=='e':assert k=='noZcap026'and'337'in A;return leaf('atom3703')
 assert s=='i'
 if k in Q:return leaf(k)
 ext={'Hof014':[(1,leaf('G222')),(-1,leaf('G014'))],'V2772':[(2772,o),(-1,obj('121'))],'Vorth':[(1386,o),(F(1,2),obj('024')),(-1,obj('121'))],'127from016':[(1,obj('127')),(-1,obj('016'))],'Dbound':[(188,o),(-1,obj('016'))],'Fbound':[(22 if '026'in A else 52,o),(-1,leaf('G014'))]}
 if '337'in A:ext['cap026']=[(4,obj('026')),(-693*50,leaf('atom478')),(12,obj('121'))]
 return add(ext[k])
ps=json.loads((p/'prices.json').read_text());tt=[([],1,'018+026+337'),(['018'],1,'026+337'),(['018','337'],1,'026'),([],-1,'337'),(['018','026'],-1,'337')];expected=[710,6967,19642,38185,27587];assert len(ps)==len(tt)
for d,(aa,sg,ob),want in zip(ps,tt,expected):
 assert (d['abs'],d['sign'],d['obj'])==(aa,sg,ob)
 terms=[(sg,obj(ob)),(-F(d['bound']),o)]
 for side in ('i','e'):
  for k,c in d[side].items():
   c=F(c);assert side=='e'or c>0;terms.append((-c,getrow(k,set(aa),side)))
 assert add(terms)==(0,)*n
 b=F(d['bound']); v=(2*math.ceil(b/2)if ob=='026'else math.ceil(b))if sg==1 else math.floor(-b)
 assert v==want;print(aa,sg,ob,b,'=>',v,len(d['i']),len(d['e']),'PASS')
assert [F(d['i']['Dbound']) for d in ps[:3]]==[F(71,83),F(84,11),F(8290,569)]
assert all('Fbound'not in d['i']for d in ps[:3])
