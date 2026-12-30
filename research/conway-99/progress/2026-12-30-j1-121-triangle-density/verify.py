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
for t in (1980,2040,2070):R['Ntan'+str(t)]=n2-2*t*N+t*t*o
lower={2:5166,5:11127,8:17058,-8:-15506};terms=0
for m,cut in lower.items():
 obj=json.loads((P/f'exact-{m}.json').read_text());q=F(obj['floor']);assert int(obj['s'])==m
 acc=0*o;ids=set()
 for ty,k,c in obj['rows']:
  c=F(c);assert (ty,k)not in ids and c and (ty=='e' or ty=='i' and c>0)
  acc+=c*(R[k] if ty=='i'else K[k]);ids.add((ty,k))
 assert len(o)==221 and g+m*N==q*o+acc
 lo=math.ceil(q)
 if m%2==0:lo+=lo%2
 assert lo==cut;terms+=len(ids);print('PASS',m,cut,len(ids))
 if m==8:
  w=next(F(c)for ty,k,c in obj['rows']if (ty,k)==('i','Nlo'))
  # Drop just this nonnegative N-lo contribution. For any N>=1959 slope becomes less negative for g.
  slopes=[2*math.ceil((q-8*n+w*(n-1959))/2)for n in range(1959,1966)]
  assert slopes==[1386,1380,1372,1364,1358,1350,1342];print('lower g by N=1959..1965',slopes)
def gmin(n):return 2*math.ceil(max(c-m*n for m,c in lower.items())/2)
ds=[n for n in range(1959,2079)if gmin(n)<=1078]
assert ds==list(range(2044,2074))
assert gmin(1959)==1386 and min(gmin(n)for n in range(1959,2001))>=1166
print('PASS',terms,'exact nonzero coefficients; no full C triangle forces N=2044..2073')
