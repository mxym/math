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
from itertools import product
from functools import lru_cache
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def typ(x,y):return 7 if x==y else 8 if all((a+b)%7==0 for a,b in zip(x,y)) else dot(x,y)
pts=[u for u in product(range(7),repeat=6) if dot(u,u)==4];assert len(pts)==16856
orig=pts[0];rep={typ(orig,d):d for d in pts}
w=[0,-283,0,-200,200,0,283,10000,-10000];a0=[w[typ(orig,x)]for x in pts]
k=[sum(a*w[typ(y,z)]for a,z in zip(a0,pts))for y in (rep[h]for h in range(9))]
assert k==[0,-22187200,0,-15688722,15688722,0,22187200,784436100,-784436100]
R['newodd']=N+sum(F(2*t*k[t%7],18*k[7])*a[t]for t in (1,2,3,4,7))+sum(F(2*t*(k[7 if t==4 else 8]-k[t%7]),18*k[7])*v['c',t]for t in (3,4))
for n in range(1959,2079):R['tan'+str(n)]=n2-2*n*N+n*n*o
R["Ntan2060"]=R["tan2060"]
W2=324*N+2*sum(t*t*a[t]for t in (1,2,3,4,7))
D41=F(324,41)*n2-W2;D42=F(324,42)*n2-W2
R['real42']=-D42;R['nofull']=1078*o-g;K['noF']=en['ar']['G014']/2
total=0
for tag,tar,kval in [('w41',D41,672286),('g',g,1346),('n',N,2004),('hi',-N,-2030),('nf',g,1356),('w42g',D42,645307)]:
 obj=json.loads((P/('exact-'+tag+'.json')).read_text());q=F(obj['floor']);s=0*o;seen=set()
 for t,i,val in obj['rows']:
  c=F(val);assert c and (t=='e' or t=='i' and c>0) and (t,i)not in seen
  if i=='real42':assert tag in ('g','n','hi','nf')
  if i=='nofull':assert tag=='w42g'
  if i=='noF':assert tag=='nf'
  seen.add((t,i));s+=c*(K if t=='e'else R)[i]
 assert len(s)==221 and tar==q*o+s and kval<q<kval+1
 total+=len(seen);print('PASS',tag,len(seen),q)
# For r real directions if the total energy is s, D_(43-r) <= (2*T*s - 43*s*s/r)/(43-r).
# The right sides below are increasing on the tested intervals.
assert 2*18*2078*F(41888,100)-F(43,2)*F(41888,100)**2 < 41*672286
assert 2*18*2073*F(51745,100)-43*F(51745,100)**2 < 42*645307
assert 23*18<F(41888,100) and F(51745,100)*F(441,22)/49>211 and F(51745,100)*F(238,11)/49>228
assert total==762
print('PASS 16856 vectors, 9 pair classes, six original prices, span>=42; every two-plane sees >=24 distinct 018; codim1 2005..2029 and >=135 full C triangles; no full => >=212/229 per physical station.')
