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

R['Ntan2060']=n2-4120*N+2060**2*o
c=F(120,539);kap=(1+c)*F(18,43)-F(2,7);den=1+c*c-(1+c)**2/43;theta=kap**2/den
assert theta==F(13728800,272562423)
R['Fframe']=R['K1']-theta*n2
obj=json.loads((P/'exact-0.json').read_text());q=F(obj['floor']);acc=0*o;used=set();omega=0
for ty,k,vv in obj['rows']:
 v=F(vv);assert (ty,k)not in used and v and (ty=='e' or ty=='i' and v>0)
 used.add((ty,k));acc+=v*(R[k] if ty=='i'else K[k])
 if (ty,k)==('i','Fframe'):omega=v
assert g==q*o+acc and len(used)==129 and omega>0
assert not any(s in used for s in [('e','abs228'),('e','fixedF1')])
assert 1959*kap>F(12,7)*70
def gbound(m):
 return q-omega*(2*2078*kap*F(12,7)*m-(F(12,7)*m)**2)/den
assert math.ceil(q)==1120 and min(gbound(i)for i in range(71))>1078 and math.ceil((q-1078)/2)==21
assert gbound(71)<1078
print('PASS',len(used),'original-coordinate multipliers;',str(q),'lower for g at m=0; 21 full C-triangles / 71 distinct angle-five 018s and genuine 228s.')
