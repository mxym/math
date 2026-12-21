#!/usr/bin/env python3
"""Three support-free sum bounds; Python >=3.9, stdlib only."""
import ast, gzip, hashlib, json, sys, tarfile
from fractions import Fraction as F
from pathlib import Path
from functools import cache
here=Path(__file__).resolve().parent
expected=('cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7','fa54659cb5d05514427fee9ec77dd9734e6b23ef96b9b21a5c326566b1ba0de5')
def loadbook(f,sha):
 if tarfile.is_tarfile(f):
  with tarfile.open(f) as tf:
   lst=[m for m in tf.getmembers() if m.name.rsplit('/',1)[-1]=='certificates.json.gz'];assert len(lst)==1
   raw=gzip.decompress(tf.extractfile(lst[0]).read())
 else:raw=gzip.decompress(Path(f).read_bytes())
 assert hashlib.sha256(raw).hexdigest()==sha
 return json.loads(raw)
atlas=json.load(gzip.open(sys.argv[1],'rt'))
assert hashlib.sha256(json.dumps(atlas,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='15399a77b63044ffd5edcd70166a30efda2f88f253bb81b4be3bfd39966ef7f8'
ie=dict(atlas['ie']);nat=atlas['native'];n=138
@cache
def av(k):return tuple(map(F,ie[k]))
@cache
def nv(k):return tuple(map(F,nat[k]))
o=nv('_o');assert o[:-1]==(0,)*137 and o[-1]==1
def lin(terms):
 z=[F(0) for _ in range(n)]
 for c,r in terms:
  assert len(r)==n
  for i,x in enumerate(r):
   if x:z[i]+=c*x
 return tuple(z)
rowdata={}
for bi,(f,sha) in enumerate(zip(sys.argv[2:4],expected)):
 book=loadbook(f,sha)
 for rec in (book[18:] if bi else book):
  assert rec['name'].startswith('fullcone-' if bi else 'GLOBAL-')
  for side in ('e','i'):
   for tag,d,w in rec[side]:
    if tag[0] not in ('cone','color'):continue
    assert (side=='e' and tag[0]=='color') or (side=='i' and F(w)>0)
    lab=json.dumps([tag,side],separators=(',',':'))
    if lab in rowdata:assert rowdata[lab]==(d,side)
    rowdata[lab]=(d,side)
fixed={'G016cap':[(2300,o),(-1,nv('G016'))], 'G121cap':[(2772,o),(-1,nv('G121'))],
       'G014016':[(6930,o),(-3,nv('G016')),(-7,nv('G014'))],
       'collision9':[(83160,o),(9,nv('G020')),(-52,nv('G016')),(-84,nv('G014'))]}
@cache
def get(name,side):
 if name=='old.native028.edge-cap':
  assert side=='i'
  return lin([(5,nv('C028')),(-34,nv('C123')),(3366,o),(2772,av('atom770')),(-693,av('atom486'))])
 t,k=ast.literal_eval(name)
 if t=='A':assert side=='i';return av(k)
 if t=='N':
  assert side=='e' and k in ['U018','U026'];return nv(k)
 assert t=='D'
 if k in fixed:assert side=='i';return lin(fixed[k])
 d,s=rowdata[k];assert side==s
 return lin([(F(v),av('atom'+i))for i,v in d.items()])
proof=json.load(gzip.open(here/'duals.json.gz','rt'))
targets={('125','226','228'):300,('125','226','230'):1998,('226','228','230'):1434};assert len(proof)==len(targets)
for dd in proof:
 key=tuple(dd['missing']);lower=F(dd['lower']);ceil=-(-lower.numerator//lower.denominator)
 assert targets.pop(key)==ceil
 total=[]
 for side in ('i','e'):
  seen=set()
  for name,c in dd[side]:
   c=F(c);assert name not in seen and (side=='e' or c>0)
   seen.add(name);total.append((c,get(name,side)))
 assert lin(total+[(lower,o)])==lin([(344,nv('U'+t))for t in key])
 print('+'.join(key),'>=',ceil,';',len(dd['i']),'nonnegative and',len(dd['e']),'equality terms;',lower)
assert not targets
