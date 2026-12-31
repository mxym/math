from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,ceil
import runpy,hashlib,json,sys
P=Path(__file__).resolve().parent
source=Path(sys.argv[1]).resolve() if len(sys.argv)==8 else P.parent/'2026-12-31-mixed-seven-cgkuv-projectors'/'source.py'
if len(sys.argv)==8:sys.argv=[str(source)]+sys.argv[2:]
else:assert len(sys.argv)==1
assert hashlib.sha256(source.read_bytes()).hexdigest()=='38e2be7dd976f673d36d769dd3c1488f065d97ede24670a8ef9aba9eebc3c30b'
src=runpy.run_path(str(source));S=src['matrices'](False);r,k,N,J,nn,angles,v,Fa,o=src['support'](S,'aguw',False)
assert 'B0'in k and {z[4:]for z in k if z.startswith('abs/')}==set('cdklv') and all('abs/'+x not in k for x in 'aguw')
T=S[7];r['true026only']=T-angles[5]
r['true26cv/0']=2*v[(22,24,26),0]+4*v[(20,26,26),0]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
neg=lambda x:tuple(-a%7 for a in x)
A=[u for u in product(range(7),repeat=6)if dot(u,u)==4];x=(2,0,0,0,0,0);assert len(A)==16856
def rel(x,y):return 7 if x==y else 8 if x==neg(y)else dot(x,y)
rx=[rel(x,y)for y in A];reps=[A[rx.index(i)]for i in range(9)]
seeds={3:[2,-2,0,1,1,0,-2,50,50],5:[36,36,-50,-7,-7,-50,36,2100,2100],6:[0,-28284,0,-20000,20000,0,28284,1000000,-1000000],8:[1]*9}
C=[]
for y in reps:
 c=[[0]*9 for j in range(9)]
 for z,i in zip(A,rx):c[i][rel(z,y)]+=1
 C.append(c)
K={}
for i,s in seeds.items():
 q=[sum(s[j]*x*s[l]for j,row in enumerate(c)for l,x in enumerate(row))for c in C];g=gcd(*q);q=[v//g for v in q]
 par=-1 if i==6 else 1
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

tot=0
for ds,fn,thresh,expected in [(0,'first',9,187),(8,'second',15,166),(12,'third',20,166),(14,'final',None,157)]:
 z=json.loads((P/(fn+'.json')).read_text());d=44-ds
 assert z['allow']=='aguw'
 if thresh is not None:assert z['goal']=='J';target=J
 else:
  assert z['goal']=='contr' and z['pivot']==['i','atom1478'];target=-r['atom1478']
 val=F(z['floor']);acc=val*o;seen=set()
 for t,key,raw in z['terms']:
  assert not key.startswith(('active/','positive/')) and key not in ('gcap','jlo','jhi')
  w=F(raw);assert(t,key)not in seen and w and (t=='e'or t=='i' and w>0);seen.add((t,key))
  if key.startswith('scheme/'):
   _,i,di,m=key.split('/');assert t=='i' and int(di)==d;u=put(int(i),int(m),d)
  elif key.startswith('natHarm/'):
   assert t=='i' and key=='natHarm/'+str((d,8,2));u=put(8,2,d)
  elif key.startswith('tan/'):
   a=int(key.split('/')[1]);assert t=='i';u=nn-(2*a+1)*N+a*(a+1)*o
  else:u=(r if t=='i' else k)[key]
  acc+=w*u
 assert len(acc)==len(target)==221 and acc==target and len(seen)==expected
 assert ceil(val)==thresh if thresh is not None else val>0
 tot+=len(seen);print('PASS',fn,'dimension',ds,'terms',len(seen),'ceil J' if thresh else 'positive exact margin',thresh if thresh else val,flush=True)
assert tot==676
print('PASS whole aguw rank38 B0 mixed allowance; no positivity of 121,125,127,230 in price.',flush=True)
