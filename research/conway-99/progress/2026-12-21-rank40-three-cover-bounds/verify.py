from pathlib import Path
from fractions import Fraction as F
from functools import cache
import json,gzip,tarfile,io,sys,hashlib
D=Path(__file__).resolve().parent
D0=json.load(gzip.open(D/'bundle.json.gz')); FD=D0['fixed']; OR,ON=json.load(gzip.open(D/'orig40.json.gz'))
if len(sys.argv)>1:
 p=Path(sys.argv[1])
 b=p.read_bytes()
 if hashlib.sha256(b).hexdigest()=='f060510af3d8b321e4f47afc11afbf75e6586bb57ef31efc094044af069654fa':
  T=tarfile.open(fileobj=io.BytesIO(b),mode='r:gz');b=T.extractfile('allrank-three-color-census/allrank-trip-joint-reduced.json.gz').read()
 assert hashlib.sha256(b).hexdigest()=='f8f25af801d2dafb290f94692ba2ebd965671e39397383988e33c68481b9d686'
 X=json.loads(gzip.decompress(b));L=dict(X['ie']);L.update(X['native']);assert all(FD[k]==L[k]for k in FD)
 print('all fixed source rows matched')
if len(sys.argv)>2:
 sys.path.insert(0,sys.argv[2]);from original_site_populations import calc
 o,w,c,g,u,ub,red=calc(40,[],export=True)
 for k,v in ub.items():assert OR[str(k)]==list(map(str,red(v))),k
 assert ON['_o']==list(map(str,red(o)))
 for k,v in ON.items():
  if k=='_o':continue
  at=divmod(int(k[1:]),100);r={'W':w,'G':g,'C':c,'U':lambda t:u[t]}[k[0]](at)
  assert v==list(map(str,red(r))),k
 print('all original rows used matched')
n0,n1=120,21;z=(F(0),);one=z*(n0+n1)+(F(1),)
@cache
def left(k):return tuple(map(F,FD[k]))+z*(n1+1)
@cache
def right(k):return z*n0+tuple(map(F,(ON if k in ON else OR)[k]))+z
def lin(*terms):return tuple(sum(c*x for (c,v),x in zip(terms,vs))for vs in zip(*(v for c,v in terms)))
U=lambda k:lin((50,left('U'+k)))
o=left('_o')
extra={'Hof014':lin((1,right('G222')),(-1,right('G014'))),'V2772':lin((2772,o),(-1,U('121'))),'Vorth':lin((1386,o),(F(1,2),U('024')),(-1,U('121'))),'127from016':lin((1,U('127')),(-1,U('016')))}
def iq(k):
 if k.startswith('fix:'):return left(k[4:])
 if k.startswith('ori:'):return right(k[4:])
 return extra[k]
def eq(k,absent):
 if k=='affine':return lin((1,o),(-1,one))
 if k=='unity':return lin((1,o),(-1,right('_o')))
 if k.startswith('abs:'):
  assert k[4:] in absent;return U(k[4:])
 if k.startswith("nn:('W'"):return lin((1,left(k)),(-1,right('nonneg'+k[3:])))
 assert k.startswith('form:');return lin((1,left(k[5:])),(-1,right(k[5:])))
for rec,expected in zip(D0['certs'],('560249/1503','926979/227','447639/56')):
 ass=rec['abs'];assert ass in ([],['018','026'],['018','337']);b=F(rec['bound']);assert b==F(expected)
 x=lin(*[(1,U(s))for s in rec['obj'].split('+')],(-b,one))
 for k,v in rec['i']:
  v=F(v);assert v>0; x=lin((1,x),(-v,iq(k)))
 for k,v in rec['e']:x=lin((1,x),(-F(v),eq(k,ass)))
 assert not any(x);print('PASS',ass,rec['obj'],b,len(rec['i']),len(rec['e']))
