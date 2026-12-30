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
n2=N+2*sum(a.values());R['K1']=W-F(81,11*43)*n2;K['J1']=J-o
K['conditionalZero']=sum(ta[s]for s in 'dkl');K['noD']=D;K['noDDD']=sum(b.values());K['noDmix']=sum(x.values())
for t in (6,8):K['no_angle'+str(t)]=a[t]
for tr,row in v.items():
 if isinstance(tr[0],tuple)and any(cost in (16,20,24)for cost in tr[0]):K['empty_box'+str(tr)]=row
R['many121']=g-1076*o;R['Nlo']=N-1959*o
R['tan2018']=n2-4036*N+2018**2*o
L22=en['L'][22];U0=v[(22,22,28),1];U1=v[(22,22,28),0]
R['raw22/-7,0,1,28']=2*(U0+U1)-7*a[7]+28*L22
assert min(m*(m-1)//2-7*m+28 for m in range(30))==0



from itertools import product
from fractions import Fraction
from itertools import permutations,combinations
from math import floor
def solve(M,b):
 A=[[F(v)for v in row]+[F(y)]for row,y in zip(M,b)]
 for i in range(len(b)):
  j=next(j for j in range(i,len(b))if A[j][i]);A[j],A[i]=A[i],A[j]
  q=A[i][i];A[i]=[t/q for t in A[i]]
  for j in range(len(b)):
   if j!=i:
    h=A[j][i];A[j]=[t-h*u for t,u in zip(A[j],A[i])]
 return [row[-1]for row in A]
def can(q,n,v): # the original ordered-nonedge chart: station translation, sign, interchange
 out=[]
 for p in permutations(v):
  for s in (1,-1):
   a=s*q;i,j=(s*x for x in p)
   x,y,h=[-floor(z)for z in solve([[1,1,-9],[3,0,1],[0,3,1]],[a,i,j])]
   aa=a+x+y
   nn=n+23*(x*x+y*y)+4*x*y+2*x*(7*i+2*a)+2*y*(7*j+2*a)-22*aa*h+99*h*h
   out.append((aa-9*h,nn,i+3*x+h,j+3*y+h))
 return min(out)
I={tuple(row[2]):k for k,row in enumerate(en['atlas']) if isinstance(row,list)and row[:2]==[0,'C']}
def shell(q,n):
 z=0*o;present=0;missing=0
 for p in product(range(-3,4),repeat=2):
  a=I.get(can(q,n,p))
  if a is None:
   if q==2:assert max(map(abs,p))==3
   else:assert max(map(abs,p))==3 and min(map(abs,p))>=2
   missing+=1;continue
  z+=R['atom%d'%a];present+=1
 print('native ordered nonedge marginal',q,n,present,missing)
 return z
ar=en['ar'];U=shell(2,36);Y=shell(1,37)
K['Z20']=ar['G020'];K['Z24']=ar['G024']
D=7*(U-693*o-17*(ar['C123']-99*o)-3*(ar['C339']-231*o-22*J))-Y
f=json.loads((P/'price.json').read_text());floor_=F(f['floor']);out=0*o
for ty,k,z in f['rows']:
 h=F(z);assert h and (ty=='e' or ty=='i' and h>0);out+=h*(K[k]if ty=='e' else R[k])
assert len(f['rows'])==66 and floor_==F(15071181465829731,1671445530978880)>9
assert D-out==floor_*o
print('PASS: 66 exact original-221 multipliers, target >=',floor_,'> 9, while graph injection gives target <= 0. Entire stated J=1 face excluded.')
