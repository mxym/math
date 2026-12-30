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
ar=en['ar'];Fa=ar['G014']/2;S0=ar['C123']-99*o;S=en['Snn'];H=ar['C028']/2
M=ar['G333'];B=ar['G230'];E=ar['G228'];Z=ar['C042']/2
T=K['T absent'];L=L22
# Literal normalized identity before the three missing neutral shells and T=0 are imposed.
identity=196*Z-9905795*o-591*M-180*B+655*L+1413*E-5739*(N-2042*o)-943*(g-1092*o)+981*(S-180*o)+52578*S0+17199*(ar['C339']-253*o)-9751*(H-362*o)-15904*Fa
assert identity-F(10575,2)*ar['G016']-F(1519,2)*ar['G020']+4*ar['G024']+146412*(J-o)-355*T==0*o
K.update(F=Fa,lowest_g=g-1092*o,H362=H-362*o,C253=ar['C339']-253*o,S0=S0)
targets={'S':S,'G228':E,'G333':M,'B230':B,'L':L}
count=0;pnum=0
def get(n,src,nam,sgn):
 global count,pnum
 K['Nfixed']=N-n*o;K['N2fixed']=n2-n*n*o;R['floorN']=N-n*o;R['ceilN']=-R['floorN'];R['tan'+str(n)]=n2-2*n*N+n*n*o
 if src is not None:K['fixS']=S-src*o
 else:K.pop('fixS',None)
 tag=f'Z-end{n}'+('XS'+str(src)if src is not None else'')+f'B-{nam}-{sgn}'
 j=json.loads((P/f'exact-{tag}.json').read_text());assert j['s']==tag;q=F(j['floor']);acc=0*o;ids=set()
 for ty,k,c in j['rows']:
  c=F(c);assert(ty,k)not in ids and c and (ty=='e' or ty=='i' and c>0)
  acc+=c*(R[k] if ty=='i' else K[k]);ids.add((ty,k))
 assert len(o)==221 and sgn*targets[nam]==q*o+acc
 count+=len(ids);pnum+=1;print(tag,len(ids),q);return math.ceil(q)
def box(n,s,k):return get(n,s,k,1),-get(n,s,k,-1)
assert box(2041,None,'S')==(177,176)
assert box(2042,None,'S')==(179,180) and -get(2042,None,'G228',-1)==1
assert box(2042,179,'G333')==(334,333)
m0,m1=box(2042,180,'G333');b0,b1=box(2042,180,'B230');l0,l1=box(2042,180,'L')
assert (m0,m1,b0,b1,l0,l1)==(334,336,30288,30293,9959,9960)
Ntrial=0
for m,b,l,e in product(range(m0,m1+1),range(b0,b1+1),range(l0,l1+1),range(2)):
 y=9905795+591*m+180*b-655*l-1413*e
 assert y%196
 Ntrial+=1
assert Ntrial==72 and pnum==13
print('PASS',pnum,'prices',count,'terms, independent original-221 affine identity,',Ntrial,'terminal integer records all fail mod 196. All J1: g>=1094 and at least eight full C triangles.')
