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
src=runpy.run_path(str(source));S=src['matrices'](False);r,k,N,J,nn,angles,v,Fa,o=src['support'](S,'gkl',False)
assert 'B0'in k and {z[4:]for z in k if z.startswith('abs/')}==set('acduvw') and all('abs/'+x not in k for x in 'gkl')

L=S[3];ar=S[6];T=S[7];g=S[9];H=ar['C028']/2;c4=v['c',4];S0=ar['C123']-99*o;S1=344*(ar['W123']-ar['C123'])-14*Fa
E0=693*r['atom770'];E1=693*344*(r['atom769']-r['atom770']);Q=2*v[(22,24,26),0]+4*v[(20,26,26),0]
r['true026only']=9*T-angles[5];r['true26qEdge']=8*angles[5]-Q
for i in range(9):r['true26cv/'+str(i)]=Q-2*i*angles[5]+i*(i+1)*T
r['e026real']=18*T-2*angles[5]-(119196*r['atom478']-6*g)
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
phys=P/'physical.py';assert hashlib.sha256(phys.read_bytes()).hexdigest()=='a3ae1575640bba342130067c32ec80d10afd5f9d16b0a14297e2b4a4f9e562cd'
cols=runpy.run_path(str(phys))['columns']();assert len(cols)==988
tar={}
for u in (10,11,12):
 for nm,c in [('L0',99-2*u),('L1',10*u),('L2',u*(u-7)),('cap',4*u)]:tar[str((u,nm))]=c*L[2*u]
 tar[str((u,'load'))]=(18-u)*angles[18-u]
for na,ss,ee in ((False,S1,E1),(True,S0,E0)):
 tar[str(('bank',0,na))]=6*ss-2*ee+(0 if na else 42)*Fa
 tar[str(('bank',1,na))]=2*ee
cuts=json.loads((P/'cuts.json').read_text());labels=set().union(*cols)
for key,cf in cuts.items():
 assert set(cf)<=labels and all(type(a)is int for a in cf.values())
 assert min(sum(cf.get(z,0)*k for z,k in cc.items())for cc in cols)>=0
 r['flow/'+key]=sum((cf.get(z,0)*v for z,v in tar.items()),0*o)
print('PASS actual 988-column tariffs',len(cuts),flush=True)
tot=0
for it,(dims,reqJ,thresh,nt) in enumerate([(0,0,9,174),(8,9,14,177),(12,14,17,167),(14,17,20,166),(15,20,22,184),(18,22,28,148),(19,28,None,140)]):
 z=json.loads((P/f'stage{it}.json').read_text());d=44-dims
 assert z['allow']=='gkl'
 if thresh is not None:assert z['goal']=='J';target=J
 else:assert z['goal']=='contr' and z['pivot']==['i','atom1276'];target=-r['atom1276']
 val=F(z['floor']);acc=val*o;seen=set()
 for t,key,raw in z['terms']:
  w=F(raw);assert(t,key)not in seen and w and(t=='e'or t=='i' and w>0);seen.add((t,key))
  assert not key.startswith(('active/','positive/')) and key not in ('jlo','jhi')
  if key.startswith('scheme/'):
   _,i,di,m=key.split('/');assert t=='i' and int(di)==d;u=put(int(i),int(m),d)
  elif key.startswith('natHarm/'):
   di,i,m=literal_eval(key.split('/')[1]);assert t=='i'and di==d and i in (1,6,8) and (m in (2,4)if i==8 else m==1);u=put(i if i==8 else i+100,m,d)
  elif key=='gcap':assert t=='i' and reqJ>=3;u=684*o-S[9]
  elif key=='Fano1':assert t=='i'and reqJ>=17;u=o-Fa
  elif key.startswith('tan/'):
   a=int(key.split('/')[1]);assert t=='i';u=nn-(2*a+1)*N+a*(a+1)*o
  elif key.startswith('reserved7/'):
   a=int(key.split('/')[1]);assert t=='i'
   q=F(5*(2*a+1)-27,18)*J-F(5*a*(a+1),18)*o;u=7*(H-q)-c4
  else:u=(r if t=='i'else k)[key]
  acc+=w*u
 assert len(acc)==len(target)==221 and acc==target and len(seen)==nt
 assert ceil(val)==thresh if thresh is not None else val>0
 tot+=len(seen);print('PASS',dims,reqJ,len(seen),thresh if thresh else val,flush=True)
assert tot==1156
print('PASS whole gkl rank38 B0 allowance, all seven source identities, terms',tot)
