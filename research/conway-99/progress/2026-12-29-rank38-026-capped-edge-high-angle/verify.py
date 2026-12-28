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
raw=gzip.decompress(base64.b64decode(b''.join(x.read_bytes().strip()for x in sorted(P.glob('prices.b64.*'))),validate=True));assert hashlib.sha256(raw).hexdigest()=='7cf1457d4f4b06709fe98d6f809a07783ba370f70e8315bd69ab34b10901cdb3'
def tau(n,k):
 d,j=divmod(n,k);return k*comb(d,2)+d*j
# Rank <=6 across any seven true neutral lines (all coefficients reduced modulo seven).
def gram_rank(m):
 A=[[(26 if i==j else 6)%7 for j in range(m)]for i in range(m)];h=0
 for j in range(m):
  if not any(A[i][j]for i in range(h,m)):continue
  i=next(i for i in range(h,m)if A[i][j]);A[h],A[i]=A[i],A[h];x=pow(A[h][j],-1,7);A[h]=[a*x%7 for a in A[h]]
  for i in range(h+1,m):
   x=A[i][j];A[i]=[(a-x*b)%7 for a,b in zip(A[i],A[h])]
  h+=1
 return h
assert gram_rank(7)==7
rho=3+F(24,9)+F(12,36)+F(60,144)
assert rho==F(77,12)
assert [m for m in range(1,49)if (rho-6)*m*m+2*tau(m,6)<=20*m]==list(range(1,37))
assert (rho-6)*49>20
def h(n):return (rho-6)*n*n/2-10*n+tau(n,6)
def bounds(R):
 d,i=divmod(R,693)
 return (ceil(F(R,3)),max(0,ceil(F(R-36*693,6))),max(0,ceil(((693-i)*h(d)+i*h(d+1))/42)))
expect=((4500,116137,38713,15199,106129),(5000,99343,33115,12400,74066),(5500,83640,27880,9782,49199),(6000,67937,22646,7165,29278),(7000,36770,12257,1971,4363),(8000,8173,2725,0,0))
cs=json.loads(raw);assert len(cs)==6
items=0;planes=[]
for c,ex in zip(cs,expect):
 cap=int(c['case']);assert ex[0]==cap and c['B']==c['T']==0
 v0=F(c['value']);t=F(0);acc=v0*o;seen=set()
 for typ,n,v in c['rows']:
  w=F(v);assert w and (typ,n)not in seen;seen.add((typ,n));items+=1
  if typ=='e':acc+=w*k[n]
  else:
   assert typ=='i'and w>0
   if n=='cutB':t=w
   else:acc+=w*r[n]
 R=Cmix-2*W
 assert t>0 and len(acc)==221 and R==acc+t*(cap*o-B)
 # R+tB>= v0+t*cap everywhere, not simply if B<=cap.
 planes.append((t,v0+t*cap));lo=ceil(v0);assert (cap,lo,*bounds(lo))==ex
 print('PASS',cap,'global R+',t,'B >=',v0+t*cap,'; threshold',lo,'true234, disjoint and all positive-high pairs',bounds(lo))
print('PASS all',len(cs),'exact original221 bounds and',items,'nonzero terms,',len(set(planes)),'distinct unrestricted planes')
