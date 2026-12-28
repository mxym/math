from fractions import Fraction as F
from pathlib import Path
from math import comb
import base64,hashlib,runpy,sys,json
P=Path(__file__).resolve().parent
if len(sys.argv)==4:
 az,bp,st=map(Path,sys.argv[1:]);data=az.read_bytes()
else:
 assert len(sys.argv)==1
 up=P.parent
 data=base64.b64decode(b''.join((up/'2026-12-23-rank38-four-family-overlap-2986'/('rank38-four-families.zip.b64.%02d'%i)).read_bytes()for i in range(13)))
 bp=up/'2026-12-24-rank38-global-small-shelf-prices'/'verify.py';st=up/'2026-12-26-rank38-three-stock-whole-rank'/'check.py'
assert hashlib.sha256(st.read_bytes()).hexdigest()=='20229b035cdf14d8e3d265988a0b49a7ade88faafcbcc31817c00d705a8c8dca'
import gzip
from math import ceil
if not __debug__: raise RuntimeError('assertions required')
r,k,ar,D,N,a,b,x,v,L,o=runpy.run_path(str(st))['replay'](data,bp.read_bytes(),None)
T=L[26]-4*ar['G121']; g=ar['G121'];E26=119196*r['atom478']-6*g; B=ar['G337'];J=ar['C222']
k['Nabs']=N
for i,z in a.items():k['no018.a'+str(i)]=z
for i,z in x.items():k['no018.x'+str(i)]=z
for (tr,i),z in v.items():
 if isinstance(tr,tuple):k['no018.box'+str((tr,i))]=z
for i in (3,5,6,8):k['b0/'+str(i)]=b[i]
r['T.present']=T-o
E26=119196*r['atom478']-6*g
Fa=ar['G014']/2;G127=ar['G127'];C444=ar['G444'];Z=ar['G335'];U=344*ar['U228'];V=344*ar['U230'];A125=344*ar['U125']
r['FM']=ar['G222']-2*Fa;r['lim142']=142*o-D;r['A']=A125;r['cap55']=110*o-2*Fa
r['minor']=G127-2*Fa+56*o
for tag,bd in [('CZ',C444/2+Z/4),('L',L[20]),('V',V/2)]:r['pairs'+tag+'103']=G127/2+3*bd-103*Fa+4473*o
r['viaL']=A125+G127/2+L[20]-54*Fa+1485*o
r['allUZ']=L[24]+U/2+Z/4-54*Fa+1485*o;r['allCZ']=L[24]+C444/2+Z/4-54*Fa+1485*o;r['edgeCZ']=E26/3+G127/2+C444/2+Z/4-54*Fa+1485*o;r['Zext']=Z-16*Fa+864*o
r['newActive']=2772*o-8*D-g
def model(lo,hi):
 R=dict(r);K=dict(k);R['lim141']=141*o-D
 if lo==hi: K['d fixed']=D-lo*o;K['pair fixed']=sum(b.values())-comb(lo,2)*o
 else:
  R['d low']=D-lo*o;R['d high']=hi*o-D
  R['secant']=(lo+hi-1)*D-lo*hi*o-2*sum(b.values())
 h=min(4,lo);R['edge union']=(2772-2*(32*h-8*comb(h,2)))*o-g
 return R,K
intervals=[(0, 0), (1, 1), (2, 2), (3, 3), (4, 7), (8, 15), (16, 31), (32, 63), (64, 95), (96, 141)]
forms=[(1, 0), (1, 1), (1, 2), (1, 3), (2, 1)]
expected=[4250, 69038, 90704, 91139, 90086]
raw=gzip.decompress(base64.b64decode(b''.join(p.read_bytes().strip()for p in sorted(P.glob('prices.b64.*'))),validate=True))
assert hashlib.sha256(raw).hexdigest()=='c974dc4026a35a6f39f0f45a41951703c57a06f5df2dd958c93a46ba921fddfb'
certs=json.loads(raw);seen=set();mins={};count=0
for c in certs:
 lo,hi,bc,tc=[c[k]for k in ('lo','hi','B','T')]
 assert (lo,hi) in intervals and (bc,tc) in forms and (lo,hi,bc,tc)not in seen
 seen.add((lo,hi,bc,tc)); R,K=model(lo,hi);value=F(c['value']);acc=value*o;used=set()
 for kind,n,m in c['rows']:
  q=F(m);assert q and (kind,n)not in used;used.add((kind,n))
  if kind=='i':assert q>0;acc+=q*R[n]
  else:assert kind=='e';acc+=q*K[n]
 assert len(o)==221 and acc==bc*B+tc*T
 mins[bc,tc]=min(ceil(value),mins.get((bc,tc),ceil(value)));count+=len(used)
 print('PASS',lo,hi,bc,tc,'bound',value,'integer ceiling',ceil(value),len(used))
assert sorted(i for lo,hi in intervals for i in range(lo,hi+1))==list(range(142))
assert seen=={(lo,hi,bc,tc)for lo,hi in intervals for bc,tc in forms}
assert [mins[f]for f in forms]==expected
print('PASS',len(seen),'exact identities on 221 coordinates;',count,'signed/nonnegative terms; integer lower bounds',expected)
