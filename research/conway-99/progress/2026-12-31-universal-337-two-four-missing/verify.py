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
src=runpy.run_path(str(source));S=src['matrices'](True);dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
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


import collections
outs={}
for group,absent in [('adglu','ckvw'),('adgku','clvw')]:
 r,k,N,J,nn,angles,v,Fa,o=src['support'](S,group,True)
 assert 'B0' not in k and not any(x.startswith(('active/','positive/'))for x in r)
 assert {z[4:]for z in k if z.startswith('abs/')}==set(absent)
 assert all(x not in r for x in ('loN','loT','T33','priNsec','Nlo','Nceil'))
 red=v[(16,26,30),0];cross=v[(20,22,30),0];q=red+v[(22,24,26),0]+2*v[(20,26,26),0];T=S[7];B=S[6]['G337']
 r['m30/2']=20*angles[3]+19*red-8*cross
 r['m30no230']=4*angles[3]+7*red-2*cross
 for key in (2,3,4,5,6):r['physical26/'+str((key*(key+1)//2,0,-key,1,0))]=key*(key+1)//2*T-key*angles[5]+q
 if group=='adglu':
  for co in [(0,0,7,-2,-2),(168,0,-42,6,-1)]:
   for n in range(9):
    for b in range(min(n,comb(n,2))+1):
     if b and n>6:continue
     assert sum(i*j for i,j in zip(co,(1,0,n,comb(n,2),b)))>=0
   r['physical26/'+str(co)]=co[0]*T+co[2]*angles[5]+co[3]*q+co[4]*red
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
 manifest=json.loads((P/'intervals.json').read_text())[group];actual=[];tot=0
 for it,(jl,jh,lo,hi,dims) in enumerate(manifest):
  assert it==0 and jl==0 or jl==manifest[it-1][1]+1
  admiss=[(0,0),(7,6),(8,7),(10,9),(12,11),(14,12),(15,13),(16,14),(17,15),(18,16),(20,17),(22,18),(23,19),(25,20),(31,21)]
  assert dims<=max(d0 for a0,d0 in admiss if jl>=a0)
  z=json.loads((P/f'{group}{it:02d}.json').read_text());d=44-dims
  assert z['allow']==group and z['goal']=='B'
  val=F(z['floor']);acc=val*o;seen=set();wlo=whi=0
  for t,key,raw in z['terms']:
   w=F(raw);assert(t,key)not in seen and w and(t=='e'or t=='i' and w>0);seen.add((t,key))
   assert not key.startswith(('active/','positive/','zeroB/','capB'))and key not in ('B0','loN','loT','gcap','zeroHcomp','22triple','F1','F8')
   if key.startswith('scheme/'):
    _,i,di,m=key.split('/');assert t=='i' and int(di)==d;u=put(int(i),int(m),d)
   elif key.startswith('natHarm/'):
    di,i,m=literal_eval(key.split('/')[1]);assert t=='i'and di==d and i in (1,6,8) and (m in (2,4)if i==8 else m==1);u=put(i if i==8 else i+100,m,d)
   elif key=='Fthree':
    assert t=='i';fx=(2 if lo<=22 else 1)
    assert jl>=(16 if fx==2 else 23);u=fx*o-Fa
   elif key=='Fno24':
    assert t=='i'and 'k'not in group;u=6*o-Fa
   elif key=='jlo':assert t=='i';u=J-lo*o;wlo=w
   elif key=='jhi':assert t=='i'and hi!=9999;u=hi*o-J;whi=w
   elif key=='welch'+str(dims):assert t=='i';u=324*N+2*sum(i*i*x for i,x in angles.items())-F(324,d)*nn
   elif key.startswith('tan/'):
    a=int(key.split('/')[1]);assert t=='i';u=nn-(2*a+1)*N+a*(a+1)*o
   else:u=(r if t=='i'else k)[key]
   acc+=w*u
  assert len(acc)==len(B)==221 and acc==B
  line=lambda j:val+wlo*(j-lo)+whi*(hi-j)
  if jh is None:assert wlo>=whi;low=line(jl)
  else:low=min(line(jl),line(jh))
  actual.append(ceil(low));tot+=len(seen);print(group,jl,jh,dims,len(seen),ceil(low),flush=True)
 assert manifest[-1][1] is None
 outs[group]=(actual,tot)
print('PASS complete two unrestricted rank38 four-absence budgets',outs)
assert outs=={'adglu':([4746,4224,4686,4232,3966,4505],1047),'adgku':([17332,16936,18086,17081,17358,17571,16946,16776,16800,16707],1317)}
