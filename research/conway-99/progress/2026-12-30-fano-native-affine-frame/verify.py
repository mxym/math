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


# The additional exact-derived forms use only the published station+stock rows.
Pth=str(P);sys.path.insert(0,Pth)
from linear import tariffpoly
from rational import labels, D as finite
U,H=1959,2078
def O(name):return en['ar'][name]
vars={'F':O('G014')/2,'N':N,'N2':n2,'g':g}
vars.update({'a'+str(t):a[t]for t in (0,1,2,3,4,7)});vars.update({'c'+str(t):v['c',t]for t in (3,4)})
R['Nlo2']=N-U*o;R['Nhi2']=H*o-N;R['Nsec2']=(U+H)*N-H*U*o-n2
for n in [U,H,*range(1960,2081,10)]:R['tan'+str(n)]=n2-2*n*N+n*n*o
kap=F(5240,23177);de=F(1811046,1784629);R['frame']=R['K1']-kap*kap/de*n2
K['Ffix']=vars['F']-o;K['no228']=O('G228');R['fewer121']=1386*o-g
data=json.loads((P/'cutA.json').read_text());assert data['bare'] is True and len(data['rows'])==102 and len(labels(False)[1])==138 and [len(x)for x in finite]==[1,300]+[350]*6
T=tariffpoly(data,U,H);R['fanoAffine']=sum(vv*vars[n]for n,vv in T.items());print('AFFINE',T)
terms=0
for name,sig,expect in [('N',-1,-2052),('N',1,1968),('g',1,1252)]:
 cert=json.loads((P/f'exact-{name}{sig}.json').read_text());err=F(cert['floor']);acc=0*o;seen=set()
 for ty,k,c in cert['rows']:
  c=F(c);assert c and (ty,k)not in seen and (ty=='e' or ty=='i'and c>0);acc+=c*(R[k]if ty=='i'else K[k]);seen.add((ty,k))
 assert sig*vars[name]==err*o+acc
 lo=math.ceil(err);lo+=lo%2 if name=='g'else 0;assert lo==expect
 print('PASS',name,sig,lo,len(seen));terms+=len(seen)
assert terms==428 and 1252//2-539==87
print('PASS: 4 bins / 138 relations / 102 positive kernels / 428 original-coordinate terms; N=1968..2052, g>=1252, >=87 full triangles meeting C.')
