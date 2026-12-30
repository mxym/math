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
# Unlike the no-226 theorem, explicitly discard all clean-226 absence assumptions.
from itertools import combinations, product
from math import comb
canon=en['canonical']
ids={(ty,s,tuple(code)):i for i,row in enumerate(en['atlas'])if isinstance(row,list)for ty,s,code in [row]}
masks=[set(),{(0,1)},{(0,1),(1,2)},set(combinations(range(3),2))]
def missing(q,n,v,E):
 # Only conclusions from explicit integral shifts on the sites of this very mark.
 for k in product(range(-2,3),repeat=len(v)):
  ij=list(combinations(range(len(v)),2))
  a=q+sum(k)
  b0=n+sum(23*x*x+2*x*(7*y+2*q)for x,y in zip(k,v))+2*sum(k[i]*k[j]*(2-7*int((i,j)in E))for i,j in ij)
  z=[v[i]+3*k[i]-sum(k[j]for j in range(len(v))if tuple(sorted([i,j]))in E)for i in range(len(v))]
  for t in (-1,0,1):
   c=a-9*t;b=b0-22*a*t+99*t*t;zz=[w+t for w in z]
   if b-sum(w*w for w in zz)<abs(-11*c-sum(zz))or (abs(c)==1 and b<21) or (c==0 and 0<b<14):return True
 return False
holes=set()

from itertools import permutations
def typ(v,E):
 cs=[]
 for p in permutations(range(len(v))):
  w=tuple(v[i]for i in p);f=tuple(tuple(sorted((p[i],p[j])))in E for i,j in combinations(range(len(v)),2));cs.append((w,f))
 w,f=min(cs);return ''.join('p' if z==2 else 'n' for z in w)+'/'+''.join(str(int(z))for z in f)
def count(q,n,kzz):
 if kzz=='mass':js=0
 else:js=len(kzz.split('/')[0])
 edges=([(0,1 if js==0 else 99)]if js<=1 else enumerate([4158,693]if js==2 else [98406,49896,8316,231]))
 row=0*o
 for i,fac in edges:
  E=masks[i];ct=i if js<3 else 'T'+str(i)
  words=product(range(-3,4),repeat=2)if not js else product((-2,2),range(-3,4))if js==1 else product((-2,2),repeat=js)
  for zz in words:
   if js and typ(zz[:js],E)!=kzz:continue
   code=tuple(canon(q,n,E,zz));j=ids.get((ct,'C',code))
   if j is not None:row+=fac*R['atom%d'%j]
   else:assert missing(q,n,zz,E)
 return row
import ast
from collections import Counter
from itertools import combinations,product
from functools import lru_cache
from math import comb

L20,L22,L24=[en['L'][i] for i in (20,22,24)]
ar=en["ar"]
Fano=ar['G014']/2
Uv=v[(22,22,28),1];Uu=v[(22,22,28),0];G=2*(Uv+Uu)
V=v[(20,22,30),0];V32=v[(20,20,32),0]
vv20=([0,0,0,0,0,0,0,0,0,0,0,7,11,15,19,35,61,76,96,108,120],[0,0,1,3,6,10,15,21,26,33,41,49,58,53,61,70,78,87,97,108,120])
@lru_cache(None)
def shapes(nm):
 rr=[]
 for A in range(3):
  for B in range(3):
   vs=(2,)*A+(-2,)*B
   for bit in product((0,1),repeat=comb(A+B,2)):
    E={p for z,p in zip(bit,combinations(range(A+B),2))if z};cross={(p,q)for p in range(A)for q in range(A,A+B)}
    if nm=='137':
     if not E<=cross:continue
     if A==2 and any(not any((i,j)in E for i in range(A))for j in range(A,A+B)):continue
     if B==2 and (any(not any((i,j)in E for j in range(A,A+B))for i in range(A))or len(E)<2*A-1):continue
    elif nm=='236':
     if B>1:continue
     if A==2 and (B!=1 or len(E)!=3):continue
     if A==1 and B==1 and not E:continue
    elif nm=='028':
     if A>1 or B>1 or A==B==1 and not E:continue
    elif nm=='339':
     if A+B>1:continue
    elif nm=='446':
     if A or B>1:continue
    else:raise AssertionError(nm)
    rr.append((vs,E))
 if nm=='137':rr.append(((-3,),set()))
 return rr
def sub(v,E,l):
 h=Counter(mass=1)
 for j in range(1,4):
  for I in combinations([i for i in range(len(v))if abs(v[i])==2],j):
   H0={(u,w)for u,w in combinations(range(j),2)if(I[u],I[w])in E};h[typ([v[i]for i in I],H0)]+=1
 return sum(h[k]*a for k,a in l.items())
@lru_cache(None)
def fieldflags(q,n,kind,word):
 E=masks[kind];j=ids.get((kind if len(word)==2 else 'T'+str(kind),'C',tuple(canon(q,n,E,word))))
 if j is None:
  assert missing(q,n,word,E),(q,n,E,word);return 0*o
 return R['atom'+str(j)]
def starprice(nm,t,signed):
 q,n=int(nm[0]),int(nm[1:]); zs=sorted({-1,0,1}|{v for pat,E in shapes(nm)for v in pat})
 zset=set()
 for pat,E in shapes(nm):
  m=len(pat);Nplus=(n-11*q)//2-sum(v*(v+1)//2 for v in pat);Nminus=(n+11*q)//2-sum(v*(v-1)//2 for v in pat);Nzero=99-Nplus-Nminus-m
  for root in range(-3,m):
   rv=(-1,0,1)[root+3]if root<0 else pat[root]
   if rv!=t or root<0 and {-1:Nminus,0:Nzero,1:Nplus}[rv]<=0:continue
   for msk in range(1<<m):
    S={i for i in range(m)if msk>>i&1}
    if root>=0 and S!={i for i in range(m)if tuple(sorted((root,i)))in E}:continue
    if any(sum(tuple(sorted((i,j)))in E for j in S if i!=j)>1 for i in S):continue
    if root<0 and any(1+sum(tuple(sorted((i,a)))in E and tuple(sorted((i,b)))in E for i in range(m)if i!=a and i!=b)>2-int((a,b)in E) for a,b in combinations(sorted(S),2)):continue
    for pos in range(15-len(S)):
     neg=pos+sum(pat[i]for i in S)+2*q+4*t;zero=14-pos-neg-len(S)
     if not (pos<=Nplus-int(t==1) and 0<=neg<=Nminus-int(t==-1) and 0<=zero<=Nzero-int(t==0)):continue
     ct=Counter(pat[i]for i in S);ct.update({1:pos,-1:neg,0:zero});zset.add(tuple(ct[z]for z in zs))
 weights={tuple(map(int,k.split(',')))if k else():u for k,u in signed.items()}
 assert all(sum(c*(1 if not w else C[zs.index(w[0])] if len(w)==1 else C[zs.index(w[0])]*(C[zs.index(w[1])]-int(w[0]==w[1])))for w,c in weights.items())>=0 for C in zset)
 row=0*o
 for w,c in weights.items():
  if not w:f0=99*sum(fieldflags(q,n,0,(t,j))for j in zs)
  elif len(w)==1:f0=1386*fieldflags(q,n,1,(t,w[0]))
  else:f0=16632*fieldflags(q,n,2,(w[0],t,w[1]))+1386*fieldflags(q,n,3,(w[0],t,w[1]))
  row+=c*f0
 return row
target=ar['G016']+ar['G020']+ar['G024']+ar['G226']
L16=ar['G016']/2
Fano=ar['G014']/2;Snn=344*(ar['W123']-ar['C123'])-7*ar['G014'];S0=ar['C123']-99*o;H=ar['C028']/2
E0=693*R['atom770'];HB=6*S0-E0
T0,T1=v[(20,24,28),1],v[(20,24,28),0];T=T0+T1
Z=[v[(16,28,28),i]for i in range(3)];z0=Z[1]+2*Z[2];z1=2*Z[0]+Z[1];Zsum=sum(Z)
Wb=v[(16,22,34),0];P36=v[(16,20,36),0];X32=v[(16,24,32),0]
upper=3*a[7]+10*Uv+36*Snn+252*Fano-G
def tur(n,k):q,r=divmod(n,k);return comb(n,2)-k*comb(q,2)-q*r
def orthpts(xh):
 pts=[]
 for n in range(11):
  for r in range(min(n//2,xh,4)+1):
   if n-r>9:continue
   k=tur(n,4)-int(sum((n+i)//4>=2 for i in range(4))>=3)
   if n>=5:k=max(k,10+min(3*(n-5)+r,4*(n-5))+tur(n-5,4))
   pts.append((n,r,k))
 return pts
pts=__import__('runpy').run_path(str(P/'ord.py'))['marks']()
rr=dict(R);kk=dict(K)
# Only actual source rows are imported. Empty atom tests are reconstructed below.
rr['Fano1']=o-Fano
kk['ZG226']=ar['G226'];kk['raw026no121-UNUSED']=ar['G026']
rr['all022/paid']=upper+26*(V+Wb)+12*(T1+z1)
rr['all022/tan10']=G+V+Wb-10*a[7]+55*L22
rr['all028/count2']=3*H+3*HB+T0+z0-en['v']['c',4]

rr['sm/yh']=-L24;rr['sm/XY']=-T
rr['sm/20(1, 0, 1, 1)']=55*L20-a[8]-T-V-P36
rr['sm/240']=L24-a[6]
sgs={}
for n in (20,24,26):
 ss=set()
 for jj in (2,3):
  for kind in range(2 if jj==2 else 4):
   typ0=kind if jj==2 else 'T'+str(kind)
   for vv in product((-1,0,1),repeat=jj):
    code=tuple(canon(2 if n==26 else 0,n,masks[kind],vv))
    for wr in 'CW':
     if (typ0,wr,code) in ids:ss.add(ids[typ0,wr,code])
 sgs[n]=ss
for j,n in [(42,20),(397,20),(2736,24)]:
 assert j in sgs[n];kk['emptyFlag'+str(j)]=R['atom'+str(j)]
fs=[a[10],v['c',10],Z[2],Z[1],Z[0],Wb]
E=693*(344*R['atom769']-343*R['atom770'])
# First case prior caps; positive edge price already classifies the exceptional double-opposition possibilities.
Vcap=4*b[0]+3*b[1]+2*b[2]+2*E+12*Fano
Pcap=2*b[0]+b[1]+b[2]+2*E+9*Fano
rr['new16masspos(0, 21)']=Vcap-16*21*L16+99*comb(22,2)*o
for j in range(1,22):rr['new16masspos(0, %d)'%j]=Vcap-16*j*L16+99*comb(j+1,2)*o
rr['new16massed(0, 6)']=Pcap-32*6*L16+693*comb(7,2)*o
sh=json.loads((P/'shapes.json').read_text());stars=json.loads((P/'stars.json').read_text());total=0
rr['9per016']=9*L16-a[10];rr['36per016']=36*L16-Wb-Zsum
rr['sm/xh']=-L20
rr['all022/tan8']=G+V+Wb-8*a[7]+36*L22
rr['all022/tan9']=G+V+Wb-9*a[7]+45*L22
rr['all022/tan11']=G+V+Wb-11*a[7]+66*L22
rr['all028/unit']=3*H+12*HB+3*T0+9*z0-Uv
rr['all028/mom']=en['v']['c',4]+9*HB+2*T0+8*z0-Uv
rr['sm/20(1, 0, 1, 1)']=55*L20-a[8]-T-V-P36
rr['dmaxq']=90*o-L16
rr['dmasstan89']=2*sum(b[j]for j in (0,1,2,3,4,5,6,8))-178*L16+8010*o
rr['raw026eqU']=8*g-ar['G026']
rr['squareSame123']=E+6*Fano-56*L16+4158*o
rr['componentBad']=b[0]+b[1]-2*L16+100*o
for j in [779, 3750]:
 assert any(j in sgs[n]for n in (20,24,26));kk['emptyFlag'+str(j)]=R['atom'+str(j)]
rr["016sidT/4"]=2*b[0]+Wb+Zsum-4*a[10]+10*L16
rr['diag8']=8*L16-a[10]
for j in range(1,10):rr['016sidT/'+str(j)]=2*b[0]+Wb+Zsum-j*a[10]+comb(j+1,2)*L16
rr['dtrueSec']=(28+86-1)*L16-28*86*o-2*sum(b[j]for j in (0,1,2,3,4,5,6,8))
rr['dtrueHi']=86*o-L16; rr['dtrueLo']=L16-28*o
kk['no_angle8']=a[8] # true 018 difference of cost 20
kk['empty_box((20, 22, 30), 0)']=V
for j in range(1,91):rr['dmasstan'+str(j)]=2*sum(b[j]for j in (0,1,2,3,4,5,6,8))-2*j*L16+j*(j+1)*o
rr['sign2parity']=b[0]+b[1]-L16+45*o
kk['ZG020']=ar['G020']
# Both entire physical shelves are zero; their acute-pair/box totals vanish.
rr['sm/20(-1, 2, -1, 1)']=35*L20+a[8]-4*V32+T-V-P36
rr['sm/XY']=-T;rr['sm/yh']=-L24;rr['sm/240']=L24-a[6]
kk['empty_box((20, 24, 28), 1)']=T0
import runpy
tab=runpy.run_path(str(P/'profiles.py'));pr=tab['profiles']();assert len(pr)==34
vals=(b[0],b[1],b[2],E,Fano,L16,o)
for i,w in enumerate(tab['generate']()):rr['throughcap/'+str(i)]=sum((v*r for v,r in zip(w,vals)),0*o)
calc=runpy.run_path(str(P/'target.py'))['target'];aux=json.loads((P/'markaux.json').read_text())
for nm0,rc in aux.items():
 assert rc[7]==nm0 and rc[-2:]==[28,86]
 target=sum((v*r for v,r in zip(calc(rc,pr),(o,L16,g,b[0],b[1],b[2],E,Fano))),0*o)
 dd=json.loads((P/('price-'+nm0+'.json')).read_text());acc=0*o

 for ty,k,c in dd['rows']:
  if k in sh:
   nm=k.split('/')[1];q,n=int(nm[0]),int(nm[1:]);ll=sh[k]
   assert all((sub(vv,EE,ll)==0 if ty=='e' else sub(vv,EE,ll)>=0)for vv,EE in shapes(nm))
   (kk if ty=='e' else rr)[k]=sum(f*count(q,n,word)for word,f in ll.items())
  if k in stars:
   nm,idx=k.split('/')[-1].split('_');rr[k]=starprice(nm,int(idx),stars[k])
  if k.startswith('ordJoint'):
   w=ast.literal_eval(k[8:]);hi=max(sum(x*y for x,y in zip(w,q))for q in pts)
   rr[k]=hi*L16-sum(x*y for x,y in zip(w,fs))
   print('ordinary root tariff',w,'<=',hi)
  w=F(c);assert w and (ty=='e' or ty=='i'and w>0)
  acc+=w*(kk if ty=='e'else rr)[k]
 val=F(dd['floor'])
 assert target-acc==val*o
 total+=len(dd['rows']);print('PASS',nm0,math.ceil(val),len(dd['rows']))
assert total==571
