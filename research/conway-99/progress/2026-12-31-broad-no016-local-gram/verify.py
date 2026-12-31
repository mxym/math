from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,ceil,comb
from ast import literal_eval
import runpy,hashlib,json,sys
P=Path(__file__).resolve().parent
source=Path(sys.argv[1]).resolve() if len(sys.argv)==8 else P.parent/'2026-12-31-mixed-seven-cgkuv-projectors'/'source.py'
if len(sys.argv)==8:sys.argv=[str(source)]+sys.argv[2:]
else:assert len(sys.argv)==1
assert hashlib.sha256(source.read_bytes()).hexdigest()=='38e2be7dd976f673d36d769dd3c1488f065d97ede24670a8ef9aba9eebc3c30b'
src=runpy.run_path(str(source));S=src['matrices'](False);r,k,N,J,nn,angles,v,Fa,o=src['support'](S,'acgkluvw',False)
assert 'B0'in k and {z[4:]for z in k if z.startswith('abs/')}=={'d'}
L=S[3];ar=S[6];T=S[7];H=ar['C028']/2;c4=v['c',4]
Q=2*v[(22,24,26),0]+4*v[(20,26,26),0];r['true026only']=9*T-angles[5];r['true26qEdge']=8*angles[5]-Q
def box(tr):return sum((v.get((tr,i),0*o) for i in range(3)),0*o)
for tag,C,O,B,h in [('na',c4,v[(22,22,28),1],v[(20,24,28),1],H),('nn',angles[4]-c4,v[(22,22,28),0],v[(20,24,28),0],L[28]-H)]:
 if tag=='na':
  r['G28paid/na']=3*C-O-B+6*(v[(16,28,28),1]+2*v[(16,28,28),2])
  r['G28h/na/8']=3*C-O-B
 else:
  r['G28h/nn/0']=21*h+O+B-6*C
  r['G28h/nn/13']=57*C-34*O-13*B
mn,mx=runpy.run_path(str(P/'finite.py'))['finite']()
assert all(57*m>=34*j+13*(m*(m-1)//2-j) for m in range(8)for j in range(mn[m],mx[m]+1))
assert all(m*(m-1)//2>=6*m-21 and m*(m-1)//2<=3*m for m in range(8))
dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
neg=lambda x:tuple(-a%7 for a in x)
A=[u for u in product(range(7),repeat=6)if dot(u,u)==4];x=(2,0,0,0,0,0);assert len(A)==16856
def rel(x,y):return 7 if x==y else 8 if x==neg(y)else dot(x,y)
rx=[rel(x,y)for y in A];reps=[A[rx.index(i)]for i in range(9)]
seeds={0:[0,28284,0,-20000,20000,0,-28284,1000000,-1000000],1:[0,0,1,-1,-1,1,0,48,48],2:[0,0,-1,1,-1,1,0,48,-48],3:[2,-2,0,1,1,0,-2,50,50],4:[-2,0,0,1,1,0,0,50,50],5:[36,36,-50,-7,-7,-50,36,2100,2100],6:[0,-28284,0,-20000,20000,0,28284,1000000,-1000000],7:[0,0,2,1,-1,-2,0,48,-48],8:[1]*9}
C=[]
for y in reps:
 c=[[0]*9 for j in range(9)]
 for z,i in zip(A,rx):c[i][rel(z,y)]+=1
 C.append(c)
K={}
for i,s in seeds.items():
 q=[sum(s[j]*x*s[l]for j,row in enumerate(c)for l,x in enumerate(row))for c in C];g=gcd(*q);q=[v//g for v in q]
 par=1 if s[7]==s[8] else -1
 assert q[7]>0 and q==[par*q[j]for j in (0,6,5,4,3,2,1,8,7)]
 K[i]=(q,par)
def put(i,m,d):
 q,par=K[i];assert (-1)**m==par
 def H(t):
  x=F(t,18);p,z=F(1),x
  if not m:return p
  for a in range(1,m):p,z=z,((2*a+d-2)*x*z-a*p)/(a+d-2)
  return z
 row=N+2*sum(H(t)*F(q[t%7],q[7])*z for t,z in angles.items())
 for t in(3,4,10):row+=2*H(t)*F(q[7 if t%7==4 else 8]-q[t%7],q[7])*v['c',t]
 return row

# Exact odd native-harmonic seeds from the kw span paper differ minutely from scheme seeds.
alt={1:[0,0,417,208,-208,-417,0,10000,-10000],6:[0,283,0,-200,200,0,-283,10000,-10000]}
for i,s in alt.items():
 q=[sum(s[j]*x*s[l] for j,row in enumerate(c)for l,x in enumerate(row))for c in C];z=gcd(*q)
 K[100+i]=([a//z for a in q],-1)
from itertools import product
from math import gcd
from fractions import Fraction as F
def chart(e):
 def dot(x,y):return (sum(a*b for a,b in zip(x[:4],y[:4]))+e*x[4]*y[4])%7
 S=[x for x in product(range(7),repeat=5)if dot(x,x)==1];x=(1,0,0,0,0)
 def rel(x,y):return 7 if x==y else 8 if all((a+b)%7==0 for a,b in zip(x,y)) else dot(x,y)
 rr=[rel(x,y)for y in S];ys=[S[rr.index(i)]for i in range(9)]
 C=[]
 for y in ys:
  z=[[0]*9 for j in ys]
  for a,i in zip(S,rr):z[i][rel(a,y)]+=1
  C.append(z)
 return C,[rr.count(i)for i in range(9)]

finit={}
for es,deck in json.loads((P/'localfive.json').read_text()).items():
 e=int(es);CS,vs=chart(e)
 for k0,(sgn,s) in enumerate(deck):
  assert len(s)==9 and sgn in (-1,1) and s==[sgn*s[i] for i in (0,6,5,4,3,2,1,8,7)]
  qs=[sum(s[i]*c[i][j]*s[j]for i in range(9)for j in range(9))for c in CS];h=gcd(*qs)
  assert qs[7]>0
  finit[e,k0]=sgn,[a//h for a in qs]
pat=sorted({a for (a,i) in v if isinstance(a,tuple)})
from itertools import combinations_with_replacement as cwr
assert pat==[tr for tr in cwr((16,*range(20,42,2)),3) if sum(tr)==72 and tr!=(16,16,40)] and len(pat)==12
def addlocal(key,dc):
 ky,*parts=key.split('/');nums=list(map(int,parts))
 ss=nums[0];rootm=(2 if ss==36 else 1)*angles[abs(18-ss//2)];rad=F(18)-F(ss,4)
 if ky=='rootT':
  it=nums[1];return 2*sum((tr.count(ss)*box(tr)for tr in pat if ss in tr),0*o)-2*it*rootm+it*(it+1)*(T if ss==26 else L[ss])
 ell,dr=nums[-2:];assert dr==dc-1 and dr>=2
 if ky=='LF5':
  vf=rad.numerator*pow(rad.denominator,-1,7)%7;assert ss%7 and vf
  ee=1 if ss*vf%7 in (1,2,4)else 3
  sg,vec=finit[ee,nums[1]];assert (-1)**ell==sg
 else:assert ky=='rootG' and ell%2==0
 out=rootm
 for tr in pat:
  if ss not in tr:continue
  cc=list(tr);cc.remove(ss);p=F(cc[1]-cc[0],4)/rad;p0,p1=F(1),p
  for m0 in range(ell):p0,p1=p1,((2*m0+dr)*p*p1-(m0+1)*p0)/(m0+dr-1)
  for na in range(3):
   if (tr,na)not in v:continue
   fac=F(1)
   if ky=='LF5':
    j=p.numerator*pow(p.denominator,-1,7)%7
    at=8 if na and cc[1]==28 else 7 if na and cc[0]==28 else j
    if at>=7:assert j==(1 if at==7 else 6)
    fac=F(vec[at],vec[7])
   out+=2*tr.count(ss)*p0*fac*v[tr,na]
 return out

tot=0
for tag,lb,n in [('N',490,107),('T',2119,177)]:
 z=json.loads((P/(tag+'.json')).read_text());assert z['goal']==tag and z['allow']=='acgkluvw'
 val=F(z['floor']);seen=set();acc=val*o
 for t,key,w in z['terms']:
  ww=F(w);assert (t,key)not in seen and ww and(t=='e' or t=='i'and ww>0);seen.add((t,key))
  assert not key.startswith(('active/','positive/','jlo','jhi','welch','Fcap','endpointF','zeroH','physical','PG','n7res'))
  if key.startswith(('LF5/','rootG/','rootT/')):assert t=='i';row=addlocal(key,44)
  elif key.startswith('scheme/'):
   _,seed,ds,m=key.split('/');assert t=='i' and int(ds)==44;row=put(int(seed),int(m),44)
  elif key.startswith('tan/'):
   j=int(key[4:]);assert t=='i';row=nn-(2*j+1)*N+j*(j+1)*o
  else:row=(r if t=='i'else k)[key]
  acc+=ww*row
 assert len(acc)==221 and acc==(N if tag=='N'else T)and ceil(val)==lb and len(seen)==n
 tot+=n;print('PASS',tag,lb,n,flush=True)
assert tot==284
