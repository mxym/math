#!/usr/bin/env python3
"""Rank-38 true026 lower, directly in the 138 physical chart; Python stdlib only."""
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
S={}
for rec in json.loads(buf):
 assert rec['name'].startswith('GLOBAL-')
 for tag,d,w in rec['e']:
  if tag[0]!='color':continue
  name=json.dumps([tag,'e'],separators=(',',':'));vs=add((F(c),ar('atom'+i)) for i,c in d.items())
  if name in S:assert S[name]==vs
  S[name]=vs
o=nr('_o')
D={'G121cap':add([(2772,o),(-1,nr('G121'))]),'collision9alone':add([(83160,o),(9,nr('G020')),(-52,nr('G016')),(-84,nr('G014'))])}
d=json.loads((here/'lower.json').read_text());assert(d['scope'],d['s'],d['abs'],d['target'])==(0,1,'018,337','026')
lhs=[]
for (s,k),w in d['ii']:
 w=F(w);assert w>0 and s in ('A','D');lhs.append((w,ar(k)if s=='A'else D[k]))
for (s,k),w in d['ee']:
 assert s=='D'or(s=='N'and k in ('U018','U337'));lhs.append((F(w),S[k]if s=='D'else nr(k)))
rhs=F(d['rhs']);assert rhs==F(532737937,3856)
assert add(lhs)==add([(344,nr('U026')),(-rhs,o)])
B=2*math.ceil(rhs/2);assert B==138160
print('PASS true026 lower',rhs,'=>',B,'oriented; terms',len(d['ii']),len(d['ee']))
