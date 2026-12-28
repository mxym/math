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

r['HwBad']=B-W
r['Cw']=Cmix-2*W
r['E.positive']=E26
r['E.upper']=4*T-E26
r['triUpper']=2*E26-Cmix
r['Wedge26count']=2*T-W
r['degree026']=E26-W
# Independent enumeration of the broad local inventory cases. Each 337 root
# has m=0,1,2 zero-zero mate pairs; double roots cost at most 2*(8-2)/2.
for m in range(3):
 assert (0 if m==0 else m*(8-m)/m)<=7
 assert (0 if m==0 else m/m)<=1
for e in range(5):
 for a in range(2*e+1):
  for w in range(min(2,21-5*e)+1):
   n=2*e-a-2*w
   if n<0:continue
   if a:
    assert F(n,a)<=7
    if a>=2:assert F(n,a)<=3
   elif w:assert F(n,w)<=6
certs=json.loads((P/'prices.json').read_text());typed={}
for key,c in certs.items():
 cap=int(c['case']);nm=key[0]; value=F(c['value']);acc=value*o;lam=F(0);seen=set()
 for t,name,v in c['rows']:
  v=F(v);assert v and (t,name) not in seen;seen.add((t,name))
  if t=='e':acc+=v*k[name]
  else:
   assert t=='i'and v>0
   if name=='cutB':lam=v
   else:acc+=v*r[name]
 goal=Cmix-8*W-14*B if nm=='R' else T-2*B-W
 assert goal==acc+lam*(cap*o-B) and lam>0
 typed.setdefault(nm,[]).append((lam,value+lam*cap))
 print('PASS',key,len(seen),'exact 221 components: CLEAN-'+nm,'+',lam,'B >=',value+lam*cap)
r0=typed['R']
for cap,rr,n in ((4387,32371,4047),(4500,26137,3268),(4800,9625,1204),(4900,4484,561),(4950,1914,240),(4987,12,2)):
 val=max(t-l*cap for l,t in r0);assert ceil(val)==rr and ceil(val/8)==n
 print('PASS',cap,rr,'genuinely clean marks, on at least',n,'different nonempty matching axes')
assert ceil(max(t-l*5000 for l,t in typed['N']))==74912
print('PASS B<=5000 requires 74912 distinct clean matching 026 axes (possibly edgeless)')
