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

j=json.loads((P/'price.json').read_text());q=F(j['floor']);acc=0*o;ids=set()
for ty,k,c in j['rows']:
 c=F(c);assert (ty,k) not in ids and c and (ty=='e' or (ty=='i' and c>0))
 acc+=c*(R[k] if ty=='i' else K[k]);ids.add((ty,k))
assert len(o)==221 and len(ids)==139 and g-4*N==q*o+acc
assert math.ceil(q)==-7094 and 2*5166-7094==3238
assert 3*1078 < 3238 <= 3*1080
assert [n for n in range(1959,2079) if 1080+2*n>=5166 and 1080-4*n>=-7094]==[2043]
assert 3*77+2*154==539 and 1080//2==539+1
print('PASS 139 exact multipliers, g-4N >= -7094; g>=1080, at least one full C triangle. Sole full C triangle forces g=1080, N=2043, 77 full outside triangles and 153 C triangles of load 2.')

K['F']=en['ar']['G014']/2
for name,target,m,cut,size in [('F0-plus2.json',g+2*N,2,5174,144),('F0-minus4.json',g-4*N,-4,-7080,108)]:
 j=json.loads((P/name).read_text());q=F(j['floor']);acc=0*o;ids=set()
 for ty,k,c in j['rows']:
  c=F(c);assert (ty,k) not in ids and c and (ty=='e' or (ty=='i' and c>0))
  acc+=c*(R[k] if ty=='i' else K[k]);ids.add((ty,k))
 assert target==q*o+acc and len(ids)==size and 2*math.ceil(q/2)==cut
assert 2*5174-7080==3268 and 3*1088<3268<=3*1090
assert [n for n in range(1959,2079) if 1090+2*n>=5174 and 1090-4*n>=-7080]==[2042]
assert 1090//2==539+6 and 1252//2-539==87
print('PASS true F=0 exact 144+108 multipliers. All J1: >=6 full C triangles. Six implies F=0, g=1090, N=2042 and 77 full outside/148 C of load two.')
