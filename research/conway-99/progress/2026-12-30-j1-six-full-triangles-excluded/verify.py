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


K['F']=en['ar']['G014']/2;K['lowest_g']=g-1090*o
R['floorN']=N-2042*o;R['ceilN']=-R['floorN'];R['tan2042']=n2-4084*N+2042**2*o
S=en['Snn'];assert S==344*(en['ar']['W123']-en['ar']['C123'])-14*K['F']
prices=[];count=0
for name,target in [('lower.json',S),('upper.json',-S)]:
 j=json.loads((P/name).read_text());q=F(j['floor']);acc=0*o;ids=set()
 for ty,k,c in j['rows']:
  c=F(c);assert (ty,k)not in ids and c and (ty=='e' or ty=='i' and c>0)
  acc+=c*(R[k] if ty=='i' else K[k]);ids.add((ty,k))
 assert len(o)==221 and target==q*o+acc
 assert not any(k in ('S0','Snn') for t,k in ids if t=='e')
 prices.append(q);count+=len(ids);print(name,len(ids),q)
assert count==274 and 179<prices[0] and -180<prices[1] and sum(prices)<0
print('PASS 274 exact coefficients; 179<Snn<180 has no genuine count. g=1090 impossible, all J1: at least 7 full C triangles, g>=1092.')
