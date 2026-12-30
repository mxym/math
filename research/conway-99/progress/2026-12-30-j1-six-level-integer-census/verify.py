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

# Valid for the whole stated J1 face, before population restrictions.
K["no_angle10"]=a[10]  # a neutral norm-16 difference is unit and forbidden here.
K['Z16']=K['emptyG016']=ar['G016'];K['Z20']=K['emptyG020']=ar['G020'];K['Z24']=K['emptyG024']=ar['G024'];K['S0']=S0;K['F']=Fa;K['C253']=ar['C339']-253*o
R['tan2042']=n2-4084*N+2042**2*o
lform=25*L+192150*o-13*M-12*B-g-33*N+49*ar['C339']-49*H+56*Fa+3*S+150*S0+27*E
assert lform+F(39,2)*ar['G016']-F(49,2)*ar['G020']-T+12*ar['G226']-3528*(J-o)==0*o
def total(vv):
 out=0*o
 for k,q in vv:out+=q*k
 return out
stock={'gg':g/2,'O':o,'N':N,'hh':H,'C339':ar['C339'],'F':Fa,'S0':S0,'Snn':S,'G228':E,'G333':M,'G230':B}
mproof=json.loads((P/'integer-costs.json').read_text());nw=0
for key,count in mproof['stock'].items():
 if not key.startswith('atom'):continue
 j=int(key[4:]);kind,space,word=en['atlas'][j];from math import prod
 # Only the following three genuine station-pattern types occur in this identity.
 assert kind in (0,1,'T0') and space in ('W','C')
 sig=word[2:];total_flags={0:8316,1:1386,'T0':590436}[kind];d=prod(math.factorial(sig.count(y))for y in set(sig));assert total_flags%d==0
 stock[key]=(total_flags//d)*(344 if space=='W'else 1)*R[key];nw+=1
assert nw==16
vsum=total((stock[k],int(v))for k,v in mproof['stock'].items())
assert g/2+4*E+M+3*B-7*vsum+total((K[k],F(z))for k,z in mproof['vanish'].items())==0*o
main={'o':o,'g':g,'N':N,'N2':n2,'h':H,'C':ar['C339'],'F':Fa,'S0':S0,'s':S,'e':E,'m':M,'b':B,'L':L,'Z':Z}
records=[r for i in range(1,7) for r in json.loads((P/f'prices-{i:02}.json').read_text())]
assert len(records)==39 and len(set(x[0] for x in records))==39
ct=0
for name,pr,rows in records:
 vout=0*o
 for ty,k,rr in rows:
  q=F(rr);assert q and (ty=='e' or ty=='i' and q>0);vout+=q*(K[k]if ty=='e'else R[k])
 assert total((main[k],F(q))for k,q in pr.items())==vout,name
 ct+=len(rows)
import runpy
left=runpy.run_path(str(P/'finite.py'))['replay'](records,True)
print('PASS exact original-221 planes',len(records),'terms',ct,'integer cost',len(mproof['stock']),len(mproof['vanish']),'87 -> 15 -> 3. All J1 g>=1100, at least eleven full C triangles; limited census at g=1100,1102,1104:',left)
