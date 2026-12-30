from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,ceil
from collections import Counter
import hashlib,json,sys
P=Path(__file__).resolve().parent
src=(Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-022-024-joint-collision-budget'/'verify.py').resolve()
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='1975052df18105cf520f83dfbd8a239f565f5df6730eda36fe7d9749b85f7164'
env={'__file__':str(src),'__name__':'__main__'};sys.argv=[str(src)]+sys.argv[2:]
# Only build source rows for the kl iteration (other palettes have different equalities).
s=raw.decode().split(' J0=5')[0]+' break\n';exec(compile(s,str(src),'exec'),env)
r,k,o,N,T,J,angles,v,HH,S0,nn,idx,canon=[env[s]for s in ('r','k','o','N','T','gg','a','v','HH','S0','nn','idx','canon')]
assert env['allow']=='kl'
const=lambda j:r['atom%d'%j];E0=693*const(770)
r['ranknat28']=7*HH-v['c',4];r['nativeU14']=14*HH+5*(6*S0-E0)-v[(22,22,28),1];r['nativeE']=S0-E0;k['nativeNull1151']=const(1151)
E1=693*344*(const(769)-const(770));S1=env['Snn'];L20=env['L'][20]
assert [idx[1,side,tuple(canon(1,23,{(0,1)},(1,1)))]for side in ('W','C')]==[769,770]
r['non123edge']=S1-E1;r['edge020:(2, 674)']=30*E1+674*L20-16*angles[8]
r['egrade026']=18*T-2*angles[5]-119196*const(478)
Hb=6*S0-E0;U=v[(22,22,28),1];M=v[(20,24,28),1];c4=v['c',4]
for j in range(7):r['nat28pair'+str(j)]=2*(U+M)-2*j*c4+j*(j+1)*HH
r['nativeU3']=3*HH+12*Hb+3*M-U;r['nativeUc']=c4+9*Hb+2*M-U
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
results=[(12,'J',17),(14,'J',18),(15,'J',20),(15,'hiN',-3426),(15,'T',51853),(15,'hiS0',-23)]
tot=0
for ds,obj,expected in results:
 d=44-ds;f=P/('klmark-%02d-%s.json'%(ds,obj));z=json.loads(f.read_text());assert (z['goal'],z['allow'])==(obj,'kl')
 y=F(z['floor']);assert ceil(y)==expected;acc=y*o;seen=set()
 for t,key,w in z['terms']:
  assert(t,key)not in seen;seen.add((t,key));w=F(w);assert w and(t=='e'or(t=='i'and w>0))
  if key.startswith('scheme/'):
   _,i,di,m=key.split('/');assert int(di)==d and t=='i';u=put(int(i),int(m),d)
  elif key.startswith('natHarm/'):
   mm=next(m for m in (2,4)if key=='natHarm/'+str((d,8,m)));assert t=='i';u=put(8,mm,d)
  elif key.startswith('welch'):
   assert key=='welch'+str(ds) and t=='i';u=324*N+2*sum(i*i*h for i,h in angles.items())-F(324,d)*nn
  elif key.startswith('fineNt'):
   n=int(key[6:]);assert t=='i';u=nn-(2*n+1)*N+n*(n+1)*o
  else:u=(k if t=='e'else r)[key]
  acc+=w*u
 assert len(acc)==221 and acc=={'J':J,'T':T,'hiN':-N,'hiJ':-J,'hiS0':-S0}[obj];tot+=len(seen)
 print('PASS',ds,obj,expected,len(seen),flush=True)
print('PASS',tot,'exact source terms',flush=True)



