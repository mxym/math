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
r['lim141']=141*o-D
r['Dsec141']=140*D-2*sum(b.values())
S=ar['C123']-99*o;E=693*r['atom770'];theta=693*r['atom3803'];psi=295218*r['atom912']-96*S+10*E
R=693*r['atom486']-26*S+6*E+2*theta+4*psi;W=ar['C028']/2-6*S+E
Z339=ar['C339']-231*o-22*ar['C222']
A=ar['C042']/2
base=A-560*S+132*E-14*theta-27*psi-1155*ar['C222']-140*W+3*R-4158*o
I=98406*r['atom1023'];J1=49896*r['atom1823']
r['lit1921']=base-1921*o
r['grid-priceL0']=base+4*Z339-(3696-830)*o
r['grid-priceL9']=base+4*Z339+F(9,6)*(2772*o-g)-(3696-776)*o
r['grid-priceIJ0']=base+4*I+J1-(3696-830)*o
terms=json.loads((P/'price.json').read_bytes())
seen=set();acc=399873*o
for tag,name,v0 in terms:
 v0=F(v0)
 assert (tag,name)not in seen and v0;seen.add((tag,name))
 if tag=='i':
  assert v0>0;acc+=v0*r[name]
 else:
  assert tag=='e';acc+=v0*k[name]
assert acc==1801*T+13104*Fa and len(acc)==221
def turma(n,k):
 z,v=divmod(n,k)
 return k*comb(z,2)+v*z
def cap14(n):
 y=max(0,n-14);return 2*y
bounds={n:max(1,ceil(F(399873-13104*n,1801)),min(turma(n,13),cap14(n))if n>=14 else 0)for n in range(56)}
assert min(bounds.values())==19 and [n for n,v in bounds.items()if v<=20]==[28,29]
assert [bounds[i]for i in (27,28,29,30,31,32)]==[26,19,19,21,23,25]
assert {i for i in bounds if i==55 and bounds[i]>=0}=={55}
print('PASS exact 221 coefficients with',len(terms),'priced rows; 1801T+13104F>=399873; all 56 F cases give T>=19; at 19/20 only F=28,29')
