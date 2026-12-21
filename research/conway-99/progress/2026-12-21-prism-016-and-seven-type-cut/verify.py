#!/usr/bin/env python3
"""Check N016 >= 1574 conditional on absent unit018,026,020,024,228. Python 3.9+."""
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
fixed={'FanoEndpoints':[(1,nv('G222')),(-1,nv('G014'))],'no24m1':[(1386,o),(-1,nv('G121'))],'pureorth':[(4,o),(-1,nv('G014'))]}
@cache
def get(t,k,side):
 if t=='A':assert side=='i';return av(k)
 if t=='N':assert side=='e' and k in ('U018','U026','U020','U024','U228');return nv(k)
 assert t=='D'
 if k in fixed:assert side=='i';return lin(fixed[k])
 d,s=rowdata[k];assert side==s
 return lin([(F(v),av('atom'+i)) for i,v in d.items()])
proof=json.load(gzip.open(sys.argv[4],'rt'))
assert proof['scope']==1 and proof['s']==1 and proof['abs']==['020','024','228']
v=F(proof['rhs']);assert v==F(1858180,1181)
terms=[(v,o)]
for side in ('i','e'):
 labels=set()
 for (t,k),w in proof[side*2]:
  w=F(w);assert (side=='e' or w>0) and w and (t,k) not in labels
  labels.add((t,k));terms.append((w,get(t,k,side)))
assert lin(terms)==nv('G016')
assert 1573<v<1574 and 52*1536<=79878<52*1538
print('138/138 coordinates; %d positive, %d signed; N016 >= %s > 1573; no-020 prism cap <=1536.'%(len(proof['ii']),len(proof['ee']),v))
