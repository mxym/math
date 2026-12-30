"""Exact all-221-coordinate replay for two larger graph-marker faces."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,ceil
from itertools import product
from ast import literal_eval
import runpy,sys,json
P=Path(__file__).resolve().parent
S=runpy.run_path(str(P/'source.py'));base=S['matrices'];source=S['support']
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

# Earlier 018 frame had two different odd test vectors. Rebuild them from the same 9x9 matrices.
old={8:([1]*9,1)}
for i,s0 in [(1,[0,0,417,208,-208,-417,0,10000,-10000]),(6,[0,283,0,-200,200,0,-283,10000,-10000])]:
 q=[sum(s0[j]*x*s0[l]for j,row in enumerate(c)for l,x in enumerate(row))for c in C];gg=gcd(*q)
 old[i]=([v//gg for v in q],-1)
def run():
 global N,angles,v
 setup=base(True); assert 'B0' not in setup[1]
 r,k,N,J,nn,angles,v,Fa,o=source(setup,'dgkuv',True);ar=setup[6]
 assert {x.split('/')[1] for x in k if x.startswith('abs/')}==set('aclw')
 assert not any(x.startswith(('positive/','active/'))for x in r)
 goals={'B':ar['G337'],'U127':344*ar['U127']}; tot=0
 for hi,jlow,jhigh,ds,ans in [(False,0,18,0,(375,1099)),(True,19,99999,15,(962,8887))]:
  rows=r.copy();dim=44-ds
  if hi: rows['smallF']=2*o-Fa;rows['minJActual']=J-19*o
  else:rows['Jcap']=18*o-J
  for target,lower in zip(('B','U127'),ans):
   f='w5P%d_%d_aculw_dgkuv-%02d-%s.json'%(jhigh,jlow,ds,target)
   z=json.loads((P/f).read_text());assert z['goal']==target and z['allow']=='dgkuv'
   val=F(z['floor']);acc=val*o;seen=set()
   for ty,key,wt in z['terms']:
    assert (ty,key)not in seen;seen.add((ty,key));w=F(wt);assert w and(ty=='e'or ty=='i'and w>0)
    if ty=='e':row=k[key]
    elif key.startswith('scheme/'):
     _,i,d,m=key.split('/');assert int(d)==dim;row=put(int(i),int(m),dim)
    elif key.startswith('natHarm/'):
     dd,i,m=literal_eval(key.split('/')[1]);assert dd==dim and m in (1,2,4);prev=K[i];K[i]=old[i];row=put(i,m,dim);K[i]=prev
    elif key.startswith(('tan/','fineNt')):
     n=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*n+1)*N+n*(n+1)*o
    elif key.startswith('welch'):
     assert 44-int(key[5:])==dim;row=324*N+2*sum(i*i*z for i,z in angles.items())-F(324,dim)*nn
    else:row=rows[key]
    acc+=w*row
   assert len(acc)==221 and acc==goals[target] and ceil(val)==lower;tot+=len(seen)
   print('PASS J',('>=19'if hi else '<=18'),target,lower,len(seen),'terms',flush=True)
 assert tot==549
 print('PASS 549 exact terms, all integer native counts, unrestricted 018/026/337')
if __name__=='__main__':run()
