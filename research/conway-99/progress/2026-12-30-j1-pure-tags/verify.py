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
R['tan1959']=n2-3918*N+1959**2*o
L22=en['L'][22];U0=v[(22,22,28),1];U1=v[(22,22,28),0]
R['raw22/-7,0,1,28']=2*(U0+U1)-7*a[7]+28*L22
R['raw22/-6,0,1,21']=2*(U0+U1)-6*a[7]+21*L22
import runpy
runpy.run_path(str(P/'geometry.py'))['check']()
S0=en['ar']['C123']-99*o;Snn=en['Snn'];Fano=en['ar']['G014']/2
B=180*S0;D=36*Snn+126*Fano
R['differential']=105*L22+84*U0-14*(U0+U1)+2*U1+32*B+49*D
K['Snn']=Snn;K['F']=Fano


results={}
for lab,target,sign in [('D-nng',g,1),('D-nnN',-N,-1),('P0-fullg',g,1),('P0-fullN',-N,-1)]:
 j=json.loads((P/('exact-'+lab+'.json')).read_text());q=F(j['floor']);acc=0*o;ids=set();s=F(0);f=F(0)
 for ty,k,c in j['rows']:
  c=F(c);assert (ty,k)not in ids and c and (ty=='e' or ty=='i' and c>0)
  if ty=='e' and k=='Snn':s=c # leave this signed term on the RHS; S_nn is not set to zero
  if ty=='e' and k=='F':f=c
  acc+=c*(R[k]if ty=='i'else K[k]);ids.add((ty,k))
 assert target==q*o+acc and s<0 and f<=0 and ('e','S0')not in ids
 if lab[0]=='D':assert f==0
 print('PASS',lab,len(ids),'target >=',q,'+',s,'S_nn +',f,'F')
 results[lab]=(q,s,f,len(ids))
assert [results[k][3]for k in results]==[146,136,145,95]
assert [2*math.ceil(results[k][0]/2) for k in ('D-nng','P0-fullg')]==[1244,1256]
assert [math.floor(-results[k][0]) for k in ('D-nnN','P0-fullN')]==[1994,1991]
def need(key,val):
 q,s,f,n=results[key];return max(0,math.ceil((val-q)/s))
assert need('D-nng',1090)==150
assert need('P0-fullN',-2042)==107
assert need('D-nnN',-2000)==12
assert need('D-nnN',-2050)==117
print('PASS Snn=0: N<=1994, g>=1244; with F=0 N<=1991,g>=1256. Exactly 6 full C triangles: Snn>=150. N>=2000/2050: Snn>=12/117.')
