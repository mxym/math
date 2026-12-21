#!/usr/bin/env python3
"""Exact graph research audit; three inputs from specified public mxym/math releases. No LP package."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
import gzip,hashlib,json,sys,tarfile,math
from collections import defaultdict
here=Path(__file__).resolve().parent
expected=['cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7','fa54659cb5d05514427fee9ec77dd9734e6b23ef96b9b21a5c326566b1ba0de5']
def loadbook(path,h):
 if tarfile.is_tarfile(path):
  with tarfile.open(path)as t:
   a=[m for m in t.getmembers()if m.name.split('/')[-1]=='certificates.json.gz'];assert len(a)==1
   dat=gzip.decompress(t.extractfile(a[0]).read())
 else:dat=gzip.decompress(Path(path).read_bytes())
 assert hashlib.sha256(dat).hexdigest()==h
 return json.loads(dat)
X=json.load(gzip.open(sys.argv[1],'rt'))
assert hashlib.sha256(json.dumps(X,sort_keys=True,separators=(',',':')).encode()).hexdigest()=='15399a77b63044ffd5edcd70166a30efda2f88f253bb81b4be3bfd39966ef7f8'
A=dict(X['ie']); N=X['native']
@cache
def row(i,k):
 return tuple(map(F, (A if i=='A'else N)[k]))
def lin(p):
 z=[F()for i in range(138)]
 for cf,r in p:
  for i,w in enumerate(r):
   if w:z[i]+=cf*w
 return tuple(z)
def nr(k):return row('N',k)
o=nr('_o');G=nr('G337');books=[loadbook(f,s)for f,s in zip(sys.argv[2:4],expected)];assert len(books)==2
for fil in sorted(here.glob('cert-*.json')):
 d=json.load(open(fil));s=d['s'];scope=d['scope'];assert scope in (0,1)and s in (-1,1)
 D={'G016cap':(lin([(2300,o),(-1,nr('G016'))]),'i'),'G014016':(lin([(6930,o),(-3,nr('G016')),(-7,nr('G014'))]),'i'),'G121cap':(lin([(2772,o),(-1,nr('G121'))]),'i'),'FanoEndpoints':(lin([(1,nr('G222')),(-1,nr('G014'))]),'i')}
 for bi,bb in enumerate(books[:scope+1]):
  for rec in (bb[18:] if bi else bb):
   assert rec['name'].startswith('fullcone-'if bi else 'GLOBAL-')
   for sd in ['e','i']:
    for tag,v,m in rec[sd]:
     if tag[0] not in ('cone','color'):continue
     if sd=='e':assert tag[0]=='color'
     else:assert F(m)>0
     key=json.dumps([tag,sd],separators=(',',':'))
     f=(lin([(F(c),row('A','atom'+k))for k,c in v.items()]),sd)
     if key in D:assert D[key]==f
     D[key]=f
 for k in range(208):
  for name,Aa,Cc,Uu in [('fanotangent:',153707,21344499,156816),('fanotangent2:',32575603,4950567171,19924344)]:
   D[name+str(k)]=(lin([(2*Uu*344,nr('U026')),(Cc-Aa*(2*k+1),nr('G014')),(2*Aa*k*(k+1),o)]),'i')
 def get(k,sd):
  t,n=k
  if t=='A':assert sd=='i';return row('A',n)
  if t=='N':
   assert (sd=='e'and scope and n in ('U018','U026'))or(sd=='i'and n=='G222')
   return nr(n)
  assert t=='D'and D[n][1]==sd;return D[n][0]
 lhs=[]
 for sd,kk in [('i','ii'),('e','ee')]:
  for k,c in d[kk]:
   c=F(c);assert sd=='e'or c>0
   lhs.append((c,get(k,sd)))
 c=F(d['rhs'])
 assert lin(lhs)==lin([(s,G),(-c,o)])
 print(fil.name,'exact graph-wide bound',('B≤'+str(math.floor(-c)))if s==-1 else ('B≥'+str(math.ceil(c))),len(d['ii']),len(d['ee']))

