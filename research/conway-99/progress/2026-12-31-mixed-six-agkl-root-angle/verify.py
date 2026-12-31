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
src=runpy.run_path(str(source));S=src['matrices'](False);r,k,N,J,nn,angles,v,Fa,o=src['support'](S,'agkl',False)
assert 'B0'in k and {z[4:]for z in k if z.startswith('abs/')}==set('cduvw') and all('abs/'+x not in k for x in 'agkl')

L=S[3];ar=S[6];T=S[7];g=S[9];H=ar['C028']/2;c4=v['c',4];S0=ar['C123']-99*o;S1=344*(ar['W123']-ar['C123'])-14*Fa
E0=693*r['atom770'];E1=693*344*(r['atom769']-r['atom770']);Q=2*v[(22,24,26),0]+4*v[(20,26,26),0]
r['true026only']=9*T-angles[5];r['true26qEdge']=8*angles[5]-Q
for i in range(9):r['true26cv/'+str(i)]=Q-2*i*angles[5]+i*(i+1)*T
def box(z):return sum((v.get((z,j),0*o)for j in range(3)),0*o)
A125=344*ar['U125'];A127=344*ar['U127'];V30=box((20,22,30));O0=v[(22,22,28),1];B0=v[(20,24,28),1];O1=v[(22,22,28),0];B1=v[(20,24,28),0]
r['u30with125']=angles[3]+21*A125-2*V30;r['prvPlus/old']=674*L[20]+30*E1+42*A125+96*A127-16*angles[8]
r['pg/11/3/1/0']=462*L[22]+14*(6*S1+42*Fa)+63*A125-21*angles[7]
r['pin/22/2']=2*(4*box((16,22,34))+2*V30+4*box((22,22,28)))+462*L[22]-28*angles[7]
r['m32unit3']=angles[2]-box((20,20,32))
r['nineExpV']=box((20,26,26))+96*T-12*angles[5];r['e026real']=18*T-2*angles[5]-119196*r['atom478']+6*g
for i,(xx,Bb,Oo,Cc,own) in enumerate(((H,B0,O0,c4,H),(L[28]-H,B1,O1,angles[4]-c4,L[28]-H))):
 r['n28ang/%d/3'%i]=3*Cc-Bb-Oo
 for it in range(7):r['n28tan/%d/%d'%(i,it)]=2*(Bb+Oo)-2*it*Cc+it*(it+1)*own
for t in range(43):
 pay=F(5*(2*t+1)-27,18)*J-F(5*t*(t+1),18)*o if t else 0*o
 h=H-pay;Bbad=6*S0-E0
 for j,rr in enumerate((7*h-c4,14*h+5*Bbad-O0,3*h+12*Bbad+3*B0-O0,9*Bbad+2*B0-O0+c4)):r['n7res/%d/%d'%(t,j)]=rr
 r['n28total/'+str(t)]=21*h-O0-B0
 for it in (3,5,6):r['n28T/%d/%d'%(t,it)]=2*(O0+B0)-2*it*c4+it*(it+1)*h
const=lambda j:r['atom%d'%j];idx=src['idx'];canon=src['canon']
masks=[set(),{(0,1)},{(0,1),(1,2)},set(combinations(range(3),2))]
def chart(n,sg):
 row=0*o
 for i,fac in ([(0,1 if n==0 else 99)]if n<2 else enumerate([4158,693]if n==2 else [98406,49896,8316,231])):
  for z in (product(range(-3,4),repeat=2)if n==0 else product(sg,range(-3,4))if n==1 else product(sg,repeat=n)):
   h=idx.get((i if n<3 else 'T%d'%i,'C',tuple(canon(1,37,masks[i],z))))
   if h is not None:row+=fac*const(h)
 return row
M=[chart(n,(-2,2))for n in range(4)];r['physical137']=M[0]-M[1]+M[2]-M[3]+chart(2,(2,))+3*chart(3,(-2,))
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
for it,(reqJ,dims,high,thresh,nt) in enumerate([(0, 0, None, 8, 175), (8, 7, None, 11, 169), (11, 10, None, 13, 169), (13, 12, None, 15, 169), (15, 13, None, 16, 192), (16, 14, None, 17, 180), (17, 15, None, 18, 179), (18, 16, None, 20, 168), (20, 17, None, 22, 166), (22, 18, None, 24, 179), (24, 19, None, 26, 168), (25, 20, None, 32, 164), (31, 21, None, None, 161)]):
 z=json.loads((P/f'stage{it:02d}.json').read_text());d=44-dims
 assert z['allow']=='agkl'
 if thresh is not None:assert z['goal']=='J';target=J
 else:assert z['goal']=='contr' and z['pivot'][0]=='i';target=-r[z['pivot'][1]]
 val=F(z['floor']);acc=val*o;seen=set()
 for t,key,raw in z['terms']:
  w=F(raw);assert(t,key)not in seen and w and(t=='e'or t=='i' and w>0);seen.add((t,key))
  assert not key.startswith(('active/','positive/')) 
  if key=='jlo':assert t=='i';u=J-reqJ*o
  elif key=='zeroHcomp':
   assert t=='i'and reqJ>=4
   zc=99-ceil(F(484*reqJ,8*reqJ+14));M=(3*zc*(9+2*reqJ)+zc*zc)//(2*(9+2*reqJ));u=4*M*o-S[9]
  elif key.startswith(('LF5/','rootG/','rootT/')):assert t=='i';u=addlocal(key,d)
  elif key=='endpointF':
   assert t=='i'and reqJ>=16;u=(2 if reqJ==16 else 1)*o-Fa
  elif key=='jhi':assert t=='i'and high is not None;u=high*o-J
  elif key.startswith('scheme/'):
   _,i,di,m=key.split('/');assert t=='i' and int(di)==d;u=put(int(i),int(m),d)
  elif key.startswith('natHarm/'):
   di,i,m=literal_eval(key.split('/')[1]);assert t=='i'and di==d and i in (1,6,8) and (m in (2,4)if i==8 else m==1);u=put(i if i==8 else i+100,m,d)
  elif key=='Fcap0':
   assert t=='i' and reqJ>=7
   cap=8 if reqJ<9 else 6 if reqJ<11 else 5 if reqJ<16 else 2 if reqJ==16 else 1
   u=cap*o-Fa
  elif key.startswith('welch'):assert t=='i' and int(key[5:])==dims;u=324*N+2*sum(i*i*x for i,x in angles.items())-F(324,d)*nn
  elif key.startswith('tan/'):
   a=int(key.split('/')[1]);assert t=='i';u=nn-(2*a+1)*N+a*(a+1)*o
  else:u=(r if t=='i'else k)[key]
  acc+=w*u
 assert len(acc)==len(target)==221 and acc==target and len(seen)==nt
 assert ceil(val)==thresh if thresh is not None else val>0
 tot+=len(seen);print('PASS',dims,reqJ,len(seen),thresh if thresh else val,flush=True)
assert tot==2239
print("PASS",tot,"terms; fully replayed stages",13)
