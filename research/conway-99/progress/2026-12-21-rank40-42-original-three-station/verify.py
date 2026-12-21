"""Pure rational replay. Optional: verify.py <unrestricted colored-certificate JSON/TAR> <dual-absence colored-certificate JSON/TAR>."""
import sys,json,gzip,hashlib,tarfile
from pathlib import Path
from fractions import Fraction as F
from functools import cache
HERE=Path(__file__).resolve().parent
dat=json.load(gzip.open(HERE/'proofs.json.gz'));cert=dat['certs'];rows=dat['rows']
if len(sys.argv)>1:
 assert len(sys.argv)==3
 public={}
 for dep,source,dig in zip(('unres','convex'),sys.argv[1:],('cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7','fa54659cb5d05514427fee9ec77dd9734e6b23ef96b9b21a5c326566b1ba0de5')):
  if tarfile.is_tarfile(source):
   ts=tarfile.open(source);ms=[m for m in ts if m.name.split('/')[-1]=='certificates.json.gz'];assert len(ms)==1;bb=gzip.decompress(ts.extractfile(ms[0]).read())
  else:bb=gzip.decompress(Path(source).read_bytes())
  assert hashlib.sha256(bb).hexdigest()==dig
  book=json.loads(bb);book=book[18:]if dep=='convex'else book
  for p in book:
   for s in 'ie':
    for t,d,w in p[s]:
     if t[0] not in ('color','cone'):continue
     if s=='i':assert F(w)>0
     k=json.dumps([dep,t],separators=(',',':'));assert public.setdefault(k,[s,d])==[s,d]
 assert all(public[k]==v for k,v in rows.items()); print('matched',len(rows),'colored sources')
@cache
def cq(a):return F(a)
def lin(n,l):
 r=[F(0)]*n
 for c,v in l:
  if c:
   for i,x in enumerate(v):
    if x:r[i]+=c*x
 return tuple(r)
def replay(rr,cert):
 path=HERE/('rank%d.json.gz'%rr);x=json.load(gzip.open(path));n=len(x['basis']);P={40:50,42:8}[rr];assert n=={40:139,42:107}[rr]
 Q=dict(x['ie']);N=x['native']
 @cache
 def av(s):return tuple(map(cq,Q[s]))
 @cache
 def nv(s):return tuple(map(cq,N[s]))
 def lin0(*z):return lin(n,z)
 o=nv('_o');assert o==tuple([0]*(n-1)+[1])
 @cache
 def u(s):return lin0((P,nv('U'+s)))
 @cache
 def cvec(k):return lin(n,[(F(v),av('atom'+j))for j,v in rows[k][1].items()])
 def vector(k,absent,side):
  if k.startswith('['):
   dep,tag=json.loads(k);assert(tag[0]in ('color','cone') and (dep=='unres' or (dep=='convex' and {'018','026'}<=absent)))
   assert rows[k][0]==side;return cvec(k)
  if k.startswith('abs:'):
   assert side=='e' and k[4:]in absent;return u(k[4:])
  if side=='i' and k in Q:return av(k)
  if k=='noZcap026':assert side=='e'and'337'in absent;return av('atom3703')
  assert side=='i'
  ext={'Hof014':[(1,nv('G222')),(-1,nv('G014'))],'V2772':[(2772,o),(-1,u('121'))],'Vorth':[(1386,o),(F(1,2),u('024')),(-1,u('121'))],'127from016':[(1,u('127')),(-1,u('016'))],'F128':[(256 if rr==40 else 4,o),(-1,nv('G014'))]}
  if '026' in absent:ext['FanoNo26']=[(22 if rr==40 else 4,o),(-1,nv('G014'))]
  if '337' in absent:ext['cap026']=[(4,u('026')),(-693*P,av('atom478')),(12,u('121'))]
  return lin(n,ext[k])
 out={}
 for d in cert:
  if d['rank']!=rr:continue
  s=d['obj'];t=set(d['abs']);b=F(d['bound']);T=lin0(*[(-1 if s[0]=='-'else 1,u(k))for k in s.lstrip('-').split('+')])if s!='iso026'else lin0((13,u('026')),(-1386*P,av('atom478')),(24,u('121')))
  for tag in ['i','e']:
   assert len(dict(d[tag]))==len(d[tag])
   for k,v in d[tag]:
    c=F(v);assert tag=='e' or c>0;T=lin0((1,T),(-c,vector(k,t,tag)))
  assert T==lin0((b,o));out[tuple(sorted(t)),s]=b
  print(rr,','.join(sorted(t))or'general',s,b,len(d['i']),len(d['e']),'PASS')
 return out
r40=replay(40,cert);r42=replay(42,cert)
C='018+026+337';D=('018','026');B=('018','337')
import math
assert [math.ceil(r40[(),C]),math.ceil(r40[D,C]),2*math.ceil(r40[B,C]/2),2*math.ceil(r40[B,'iso026']/2)]==[477,4985,11530,59066]
assert [math.floor(-r40[t,'-337'])for t in [(),D]]==[48331,30517]
assert [math.floor(-r42[t,'-337'])for t in [(),D]]==[13144,10470]
print('verified eight exact graph-wide prices')
