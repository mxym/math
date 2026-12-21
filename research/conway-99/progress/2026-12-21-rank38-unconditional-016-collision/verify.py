#!/usr/bin/env python3
"""Rank-38 physical 018, 026, 337 envelope, directly in the 138 physical chart; Python stdlib only."""
import sys,hashlib,gzip,json,tarfile,math
from functools import cache
from pathlib import Path
from fractions import Fraction as F
here=Path(__file__).resolve().parent
j=json.load(gzip.open(sys.argv[1],'rt'))
def sh(a):return hashlib.sha256(a).hexdigest()
assert sh(json.dumps(j,sort_keys=True,separators=(',',':')).encode())=='15399a77b63044ffd5edcd70166a30efda2f88f253bb81b4be3bfd39966ef7f8'
fn=Path(sys.argv[2])
if tarfile.is_tarfile(fn):
 with tarfile.open(fn) as t:
  v=[m for m in t if m.name.split('/')[-1]=='certificates.json.gz'];assert len(v)==1
  buf=gzip.decompress(t.extractfile(v[0]).read())
else:buf=gzip.decompress(fn.read_bytes())
assert sh(buf)=='cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7'
N=j['native'];A=dict(j['ie'])
@cache
def nr(k):return tuple(map(F,N[k]))
@cache
def ar(k):return tuple(map(F,A[k]))
def add(terms):
 out=[F(0)]*len(nr('_o'))
 for c,a in terms:
  for i,v in enumerate(a):
   if v:out[i]+=c*v
 return tuple(out)
o=nr('_o');S={};I={}
for rec in json.loads(buf):
 assert rec['name'].startswith('GLOBAL-')
 for sd,book in [('i',I),('e',S)]:
  for tag,v,w in rec[sd]:
   if tag[0]!='color':continue
   if sd=='i':assert F(w)>0
   key=json.dumps([tag,sd],separators=(',',':'));vs=add((F(c),ar('atom'+i))for i,c in v.items())
   if key in book:assert book[key]==vs
   book[key]=vs
I.update({'G121cap':add([(2772,o),(-1,nr('G121'))]),'G016cap':add([(2300,o),(-1,nr('G016'))]),'cold9':add([(83160,o),(9,nr('G020')),(-52,nr('G016')),(-84,nr('G014'))])})
I['cold9univ']=add([(83160,o),(9,nr('G020')),(-52,nr('G016'))])
del I['cold9']
table={'Mix018':(1,1,F(285355,52)),'Price8_1':(8,1,F(570710,13)),'Price12_1':(12,1,F(1669640,27)),'Price27_3':(27,3,F(15593633,116))}
seen=set()
for f in sorted(here.glob('*.json')):
 d=json.loads(f.read_text());t=d['target'];assert t not in seen;seen.add(t)
 z,b,rhs=table[t];assert d['scope']==0 and d['s']==1 and d['abs']==''and F(d['rhs'])==rhs
 lhs=[]
 for (s,k),w in d['ii']:
  assert s in ('A','D')and(k!='cold9'or t=='Mix')and F(w)>0
  lhs.append((F(w),ar(k)if s=='A'else I[k]))
 for (s,k),w in d['ee']:
  assert s=='D'
  lhs.append((F(w),S[k]if s=='D'else nr(k)))
 assert add(lhs)==add([(344,nr('U026')),(z,nr('G018')),(b,nr('G337')),(-rhs,o)])
 print(t,rhs,'terms',len(d['ii']),len(d['ee']))
assert seen==set(table)
