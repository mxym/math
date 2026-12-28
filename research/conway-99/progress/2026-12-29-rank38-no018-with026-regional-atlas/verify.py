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
def tau(n,k):
 q,v=divmod(n,k)
 return k*comb(q,2)+v*q
def strength(f):
 x=(18*tau(f,5)-f*(36-f)+26)//27
 y=tau(f-6,10)+f-12 if f>=6 else 10**5
 z=tau(f-7,10)+f-9 if f>=7 else 10**5
 return max(tau(f,10),min(x,y,z),0)
def i_plane(ws,key):
 return sum((F(w) for kind,n,w in ws if kind=='i' and n==key),F(0))
import functools
from math import gcd,lcm,floor
ds=[(27,100),(101,1000),(1001,10000),(10001,50000),(50001,90000),(90001,104755)]
Tglobal_lo=27;Tglobal_hi=104755
assert ds[0][0]==Tglobal_lo and ds[-1][1]==Tglobal_hi and all(ds[i][1]+1==ds[i+1][0]for i in range(len(ds)-1))
raw=gzip.decompress(base64.b64decode(b''.join(p.read_bytes().strip() for p in sorted(P.glob('prices.b64.*'))),validate=True))
assert hashlib.sha256(raw).hexdigest()=='1a2e2be56b981d3da1779c01fb310b902a1c77088595751df60a9dce69f9d57a'
cs=json.loads(raw)
ans={};items=0;planes=[]
for q in cs:
 lo,hi,sign=q['L'],q['H'],q['B']; terms=q['rows']; v0=F(q['value']); assert (lo,hi)in ds and sign in (-1,1) and q['T']==0
 key=(lo,hi,sign);assert key not in ans
 fs=[f for f in range(56)if 1801*hi+13104*f>=399873 and hi>=strength(f)]
 f0,f1=min(fs),max(fs)
 cond={'Tlo':T-lo*o,'Thi':hi*o-T,'boxFlower':Fa-f0*o,'boxFupper':f1*o-Fa}
 acc=v0*o;seen=set()
 for typ,n,v in terms:
  w=F(v);assert w and (typ,n)not in seen;seen.add((typ,n))
  if typ=='e':acc+=w*k[n]
  else:
   assert typ=='i' and w>0
   if n not in cond:acc+=w*r[n]
 a,b,c,d=[i_plane(terms,i)for i in cond]
 const=v0-a*lo+b*hi-c*f0+d*f1;ts=a-b;fg=c-d
 # acc excludes all four provisional box rows. What remains is valid everywhere in this entrance.
 assert len(acc)==221 and sign*B==acc+(a-b)*T+(c-d)*Fa+(-a*lo+b*hi-c*f0+d*f1)*o
 cc=(F(sign),-ts,-fg,const);D0=lcm(*(x.denominator for x in cc));qq=[int(y*D0)for y in cc];G=functools.reduce(gcd,qq);qq=tuple(y//G for y in qq)
 assert qq[0]*B+qq[1]*T+qq[2]*Fa-qq[3]*o == (acc-v0*o)*(D0//G) if D0%G==0 else qq[0]*B+qq[1]*T+qq[2]*Fa-qq[3]*o == (acc-v0*o)*F(D0,G)
 ans[key]=ceil(v0);items+=len(terms);planes.append(qq)
 print('PASS',key,'F',f0,f1,'integer endpoint',ceil(v0),'global row',qq)
assert set(ans)=={(lo,hi,s)for lo,hi in ds for s in(-1,1)} 
print('PASS',len(ans),'exact original-221 certificates',items,'nonzero terms;',len(set(planes)),'distinct global B/T/F planes')
for lo,hi in ds:
 rows=[]
 for t in (lo,hi):
  fset=[f for f in range(56)if 1801*t+13104*f>=399873 and t>=strength(f)]
  assert fset
  lows=[];ups=[]
  for f in fset:
   lower=max(ceil(F(v-c*t-d*f,a))for a,c,d,v in planes if a>0)
   upper=min(floor(F(v-c*t-d*f,a))for a,c,d,v in planes if a<0)
   if lower<=upper:lows.append(lower);ups.append(upper)
  rows.append((t,min(lows),max(ups)))
 print('global envelope at T=endpoints',rows)
