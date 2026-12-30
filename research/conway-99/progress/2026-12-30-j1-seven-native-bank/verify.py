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


K['F']=en['ar']['G014']/2;K['lowest_g']=g-1092*o
R['tan2042']=n2-4084*N+2042**2*o
C=en['ar']['C028']; H=C/2;S0=en['ar']['C123']-99*o;c4=v['c',4]
tar={'multi':6*c4-6*C-144*S0-N,'C339max':-en['ar']['C339'],'native123max':-S0,'Nm':-N,'Hmin':H,'Hmax':-H,'c4':c4,'U':U0}
def price(path,target):
 j=json.loads(path.read_text());q=F(j['floor']);acc=0*o;ids={};assert len(o)==221
 for ty,k,c in j['rows']:
  c=F(c);assert (ty,k) not in ids and c and (ty=='e' or ty=='i' and c>0)
  acc+=c*(R[k] if ty=='i' else K[k]);ids[ty,k]=c
 assert target==q*o+acc
 return q,ids.get(('e','lowest_g'),0),ids.get(('e','F'),0),len(ids)
p={k:price(P/f'exact-Z-seven-{k}.json',t) for k,t in tar.items()}
def value(k,g,Fano=0):
 q,s,f,n=p[k];return q+s*(g-1092)+f*Fano
for k in tar:
 q,s,f,n=p[k];print(k,n,'constant',q,'g-1092',s,'F',f)
assert [math.ceil(value(k,1092))for k in tar]==[77,-253,0,-2042,362,-362,1077,1066]
def last(k,t):return max(gg for gg in range(1092,1252,2)if math.ceil(value(k,gg))>=t)
assert sum(x[3] for x in p.values())==947
print('F=0, furthest even g for the following integer consequences: C339=253',last('C339max',-253),'S0=0',last('native123max',0),'H>=362',last('Hmin',362),'H<=362',last('Hmax',-362))
assert last('C339max',-253)==1104 and last('native123max',0)==1162
assert math.ceil(value('multi',1094))==38
print('PASS. At g=1092 there are exactly 362 native 028 lines, C339=253, S0=0, c4>=1077, U0>=1066, N<=2042; 6A3-N>=77. At g=1094, 6A3-N>=38.')
