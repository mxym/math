
from pathlib import Path
from fractions import Fraction as F
from ast import literal_eval
import gzip,json,sys,hashlib
D=Path(__file__).resolve().parent
def rf(fl):return tuple(map(F,fl))
def add(*p):return tuple(sum(s*x for (s,r),x in zip(p,z))for z in zip(*(r for s,r in p)))
def get(path):return json.load(gzip.open(path) if str(path).endswith('.gz') else open(path))
M=get(D/'M.json');Q=get(D/'Q.json')
for d in [M,Q]:
 a=rf(d['target']);o=(F(0),)*(len(a)-1)+(F(1),);b=F(d['bound'])
 assert all(F(w)>=0 for k,w,r in d['lhs_i'])
 assert add((1,a),(-b,o),*[(-F(w),rf(r))for k,w,r in d['lhs_i']+d['lhs_e']])==(F(0),)*len(a)
 print(d['mode'],len(a),b,len(d['lhs_i']),len(d['lhs_e']))
assert F(M['bound'])==F(95,2) and F(Q['bound'])==F(51898,2109)
if len(sys.argv)==1:sys.exit()
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()=='0ab88cc8a6b3a1eb87bc28dd3372c4562b53076386d3971f85f399f6c734aa6b'
raw=Path(sys.argv[2]).read_bytes()
if str(sys.argv[2]).endswith('.gz'): raw=gzip.decompress(raw)
assert hashlib.sha256(raw).hexdigest()=='5157a303c109db8a2ccb654431a6175c2a009ebf61de0f3230579ad7669919b4'
x=get(sys.argv[1]);J=json.loads(raw);n0=len(x['basis']);n1=J['n']
assert (n0,n1)==(107,57)
At={k:rf(v)for k,v in x['ie']};Nv={k:rf(v)for k,v in x['native'].items()}
def L(r):return r[:-1]+(F(0),)*n1+r[-1:]
def H(r):return (F(0),)*(n0-1)+r
tmp={}
for k,r in Nv.items():
 if k.startswith("nonneg('W',"):
  h=literal_eval(k[len('nonneg'):]); tmp[h[-1]]=r
keys0=get(D/'joins.json');pcmp={}
for key,ls in keys0.items():
 if key.startswith('join'):rr=add((1,H(rf(J['sh'][key[4:]]))),*[(-1,L(tmp[tuple(q)]))for q in ls])
 else:rr=add((1,H(rf(J['at'][key[3:]]))),(-1,L(tmp[tuple(ls[0])])))
 pcmp[key]=rr
qtar=H(rf(J['target']['(2, 30, 8)']));q123=H(rf(J['target']['(1, 23, -3)']))
assert rf(M['target'])==Nv['C222']
assert rf(Q['target'])==add((48,qtar),(-27,L(Nv['U230'])))
for z in (M,Q):
 Lt=(lambda x:x)if z is M else L
 for k,w,r in z['lhs_i']:
  if k=='extreme339cap2':key=add((2,L(Nv['C339'])),(-44,L(Nv['C222'])),(7,L(Nv['C014'])),(-48,q123),(22*48-462,L(Nv['_o'])))
  elif k.startswith('new'):key=H(rf(J['rows'][int(k[3:])]))
  else:key=Lt(At[k])
  assert key==rf(r),(z['mode'],k)
 for k,w,r in z['lhs_e']:
  key=Lt(tuple(8*v for v in Nv['U'+k[4:]])) if k.startswith('abs:') else pcmp[k]
  assert key==rf(r),(z['mode'],k)
print('all source rows and both original targets reconstructed')

