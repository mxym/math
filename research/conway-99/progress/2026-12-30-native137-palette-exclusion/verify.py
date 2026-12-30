"""Cold integer replay. No optimizer, graph candidate or precomputed LP cone."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys,math
P=Path(__file__).resolve().parent
if len(sys.argv)==7:
 upstream=Path(sys.argv[1]);ext=sys.argv[2:]
else:
 assert len(sys.argv)==1
 upstream=P.parent/'2026-12-30-first-native-hoffman-dichotomy'/'verify.py';ext=[]
s=upstream.read_bytes();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()=='3a67a3bc60f02ab28af4818cbef5b99556ba2bbf'
s=s.decode().split("cuts={'dkl_J'")[0]
i=s.index('raw=gzip.decompress(base64.b64decode(');j=s.index('W=324*N+2*sum',i)
s=s[:i]+s[j:] # only skip opening that paper's unrelated stored dual-certificate dump
save=sys.argv;sys.argv=[str(upstream),*ext];en={'__file__':str(upstream),'__name__':'__main__'}
exec(compile(s,str(upstream),'exec'),en);sys.argv=save
R={str(k):v for k,v in en['R'].items()};K={str(k):v for k,v in en['K'].items()}
D,N,a,b,x,v,o,J,g,W,ta=[en[k]for k in ('D','N','a','b','x','v','o','J','g','W','targets')]

# No J value/inequality/equality, no g interval, no N interval or parity/rounding.
K['noD']=D;K['noDDD']=sum(b.values());K['noDmix']=sum(x.values())
for t in (6,8):K['no_angle'+str(t)]=a[t]
K['Z24']=en['ar']['G024']
L22=en['L'][22];U0=v[(22,22,28),1];U1=v[(22,22,28),0]
R['raw22/-7,0,1,28']=2*(U0+U1)-7*a[7]+28*L22
# n(n-1)/2-7n+28=(n-7)(n-8)/2 >=0 at every integer n.
from itertools import combinations, product
from math import comb
canon=en['canonical']
ids={(ty,s,tuple(code)):i for i,row in enumerate(en['atlas'])if isinstance(row,list)for ty,s,code in [row]}
masks=[set(),{(0,1)},{(0,1),(1,2)},set(combinations(range(3),2))]
def missing(q,n,v,E):
 # Only conclusions from explicit integral shifts on the sites of this very mark.
 for k in product(range(-2,3),repeat=len(v)):
  ij=list(combinations(range(len(v)),2))
  a=q+sum(k)
  b0=n+sum(23*x*x+2*x*(7*y+2*q)for x,y in zip(k,v))+2*sum(k[i]*k[j]*(2-7*int((i,j)in E))for i,j in ij)
  z=[v[i]+3*k[i]-sum(k[j]for j in range(len(v))if tuple(sorted([i,j]))in E)for i in range(len(v))]
  for t in (-1,0,1):
   c=a-9*t;b=b0-22*a*t+99*t*t;zz=[w+t for w in z]
   if b-sum(w*w for w in zz)<abs(-11*c-sum(zz))or (abs(c)==1 and b<21) or (c==0 and 0<b<14):return True
 return False
holes=set()
def chart(q,n,marked,signs):
 # Degree 0: normalize on a random ordered physical nonedge. Degree 1: fix one
 # vertex then average a random nonneighbor. Degree 2,3: each unordered induced
 # site set is counted once, summing all admissible words on a labeled model.
 charts=([(0,1 if not marked else 99)]if marked<2 else enumerate([4158,693]if marked==2 else [98406,49896,8316,231]))
 row=0*o
 for i,fac in charts:
  E=masks[i];ty=i if marked<3 else 'T%d'%i
  words=(product(range(-3,4),repeat=2)if not marked else product(signs,range(-3,4))if marked==1 else product(signs,repeat=marked))
  for zz in words:
   cc=tuple(canon(q,n,E,zz));j=ids.get((ty,'C',cc))
   if j is None:
    assert missing(q,n,zz,E),(q,n,i,zz,cc)
    holes.add((q,n,ty,zz))
   else:row+=fac*R['atom%d'%j]
 return row
H=[chart(0,28,i,(-2,2))for i in range(4)]
M=[chart(1,37,i,(-2,2))for i in range(4)]
P2=chart(1,37,2,(2,));S3=chart(1,37,3,(-2,))
assert all(1-math.comb(r+s,1)+math.comb(r+s,2)-math.comb(r+s,3)+math.comb(r,2)+3*math.comb(s,3)>=0
           for r in range(3)for s in range(4))
# For any m, 1-m+C(m,2)-C(m,3)=1 at m=0, and -C(m-1,3) otherwise.
R['flow/-1/37/N/total']=M[0]-14*(H[0]-H[1]+H[2]-H[3])
target=-M[0]+M[1]-M[2]+M[3]-P2-3*S3
f=json.loads((P/'price.json').read_text());floor_=F(f['floor']);acc=0*o
for ty,k,z in f['rows']:
 h=F(z);assert h and (ty=='e' or ty=='i' and h>0)
 acc+=h*(K[k]if ty=='e' else R[k])
assert len(f['rows'])==98 and floor_==F(1027769855580494300768389,1023032180413040010610)>1004
assert target-acc==floor_*o
print('PASS: 12 sign-count cells; %d distinct missing native signatures disproved by explicit station shifts.'%len(holes))
print('PASS: 98 exact original-221 multipliers, J unrestricted; deficit >=',floor_,'>1004. Entire stated palette impossible.')
