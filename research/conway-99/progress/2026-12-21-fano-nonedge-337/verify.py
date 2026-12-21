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
 b=tuple(map(F, (A if i=='A'else N)[k]));return b[:-1]+(F(0),)*6+b[-1:]
def lin(p):
 z=[F()for i in range(144)]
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
 def zr(j):return tuple(F(i==136+j)for i in range(144))
 def shell(t):return lin([(344,nr('U'+t))])
 ty=((14,14,0),(0,4,0),(0,4,2),(1,1,3),(2,2,2),(4,4,0),(4,4,2))
 def kernel(name,k,t,u):
  p=F(9*t+18*u-56,70);q=F(11,120)*(t-F(196,99)-F(10,9)*p)
  if name=='kerp':return p
  if name=='kerq2':return (54*q*q-1)/53
  assert name in ('ker2','ker7/4')
  C=lambda a:(44*a-1)/43
  x=F(name[3:]);return C(F(k*k,196))+2*x*C(F(9,140)if k==1 else F(0))+x*x*C(p*p)
 for tag in ('kerp','kerq2','ker2','ker7/4'):
  coeff=[kernel(tag,*st)for st in ty]
  D[tag]=(lin([(coeff[0]/2,nr('G014'))]+[(coeff[j],zr(j))for j in range(1,7)]),'i')
 for k in [104]:
  D['fcount:'+str(k)]=(lin([(1,zr(j))for j in range(1,7)]+[(-k,nr('G014')),(k*(k+1),o)]),'i')
 D['phys0a']=(lin([(F(1,2),nr('G123')),(-F(99,2),o),(-F(7,2),nr('G014')),(-1,zr(1)),(-1,zr(2))]),'i')
 D['phys1a']=(lin([(1,shell('026')),(-1,zr(3))]),'i')
 D['phys1c']=(lin([(2,shell('125')),(-1,zr(3))]),'i')
 D['phys4b']=(lin([(1,shell('230')),(-1,zr(5)),(-1,zr(6))]),'i')
 D['disjoint026']=(lin([(1,shell('026')),(-1,zr(3)),(-2,zr(6))]),'i')
 D['C4caps228']=(lin([(1,nr('G228')),(-1,zr(5))]),'i')
 D['rog2:1']=(lin([(1,zr(3)),(1,zr(5)),(1,zr(6)),(-1,nr('G014')),(32,o)]),'i')
 D['wingslots:1:0']=(lin([(4158,o),(-F(49,2),nr('G014')),(F(1,3),zr(5)),(F(1,3),zr(6)),(F(7,3),zr(1)),(F(7,3),zr(2)),(F(3,2),nr('G018'))]),'i')
 def get(k,sd):
  t,n=k
  if t=='Z':assert sd=='i'and 1<=n<=6;return zr(n)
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
 t=d['target'];out=nr('G337')if t=='337' else shell(t)
 assert d['abs']=='' and (t,scope,s)in [('337',0,-1)]
 assert lin(lhs)==lin([(s,out),(-c,o)])
 val=math.floor(-c)if s<0 else math.ceil(c)
 if t=='016':val=2*math.ceil(c/2)
 assert val=={'337':162777,'016':32,'127':40003}[t]
 print(fil.name,t,'upper'if s<0 else 'lower',val,len(d['ii']),len(d['ee']),c)
