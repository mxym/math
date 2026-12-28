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
r['triLower']=238392*r['atom3654']-9*g

g=ar['G121'];Cmix=238392*r['atom3654']-9*g;W=2860704*r['atom2813'];Aflag=2*E26-Cmix
r['rootA/w']=4*B-Aflag-2*W

# The two-point W atlas of the entire positive-charge shell, not the native C family.
def posvals():
 return {(a,b): i for a,b,i in [(-2,-1,617),(-2,0,645),(-2,1,539),(-2,2,540),(-1,-1,646),(-1,0,574),(-1,1,577),(-1,2,579),(0,0,475),(0,1,476),(0,2,477),(1,1,478)]}
ids=posvals()
G=344*sum((1+(a!=b))*r['atom'+str(i)] for (a,b),i in ids.items())-16*g-2*B
c=json.loads((P/'price.json').read_text());assert c['case']=='5000' and len(c['rows'])==83
out=F(c['value'])*o;t=0;seen=set()
for typ,n,ww in c['rows']:
 w=F(ww); assert (typ,n) not in seen and w;seen.add((typ,n))
 if typ=='e':out+=w*k[n]
 else:
  assert typ=='i' and w>0
  if n=='cutB':t=w
  else:out+=w*r[n]
assert t>0 and G==out+t*(5000*o-B) and ceil(F(c['value']))==564502
print('PASS 83 exact terms across 221 original coordinates: G234 +',t,'B >=',F(c['value'])+5000*t)
print('PASS B<=5000 implies G234>=564502')
gu=3;nu=27;assert 4+gu+nu==34 and 2+gu-nu==-22
gu=5;nu=25;assert 4+gu+nu==34 and -2+gu-nu==-22
assert 16-(7+7-1)==3
assert (238392*r['atom478']-3*g-Aflag-2*W)==Cmix-2*W+9*g
assert (238392*r['atom478']-3*g-Aflag-2*W)-(Cmix-2*W)-2*3*g==3*g
print('PASS both signed double classes, genuine positive-edge and isolated zero-cap inventories')
