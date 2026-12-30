"""Solver-free replay of the common all-palette contradiction and the extra 228 face."""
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
def run(allow,bfree,spec):
 global N,angles,v
 r,k,N,J,nn,angles,v,Fa,o=source(base(bfree),allow,bfree);total=0
 def get(ty,key,d):
  if ty=='e':return k[key]
  assert ty=='i'
  if key.startswith('scheme/'):
   _,i,di,m=key.split('/');assert int(di)==d;return put(int(i),int(m),d)
  if key.startswith('natHarm/'):
   dd,i,m=literal_eval(key.split('/')[1]);assert dd==d and m in (1,2,4)
   prev=K[i];K[i]=old[i];row=put(i,m,d);K[i]=prev;return row
  if key.startswith(('tan/','fineNt')):
   n=int(key[4:]if key.startswith('tan/')else key[6:]);return nn-(2*n+1)*N+n*(n+1)*o
  if key.startswith('welch'):
   assert 44-int(key[5:])==d;return 324*N+2*sum(i*i*z for i,z in angles.items())-F(324,d)*nn
  return r[key]
 Jlower=0
 for f,ds in spec:
  d=44-ds;z=json.loads((P/(f+'.json')).read_text());assert z['allow']==allow
  if ds:
   assert not bfree
   if allow in ('agl','gkv'):
    assert Jlower>=22 and ds==18 and not set(allow)&set('uc')
   else:assert allow=='gku' and Jlower>=18 and ds==15 and 'c' not in allow
   if allow=='gkv':assert Jlower>=23;r['smallF']=o-Fa
   elif allow=='gku':assert Jlower>=19;r['smallF']=2*o-Fa
  fl=F(z['floor']);acc=fl*o;seen=set()
  for t,key,wt in z['terms']:
   assert (t,key)not in seen;seen.add((t,key));w=F(wt)
   assert w and(t=='e'or t=='i'and w>0);acc+=w*get(t,key,d)
  if z['goal']=='J':
   assert not ds and acc==J;Jlower=ceil(fl);assert Jlower>=18
  else:
   assert z['goal']=='contr'and z['pivot'][0]=='i' and tuple(z['pivot'])not in seen and fl>0
   assert acc==-get(*z['pivot'],d)
  assert len(acc)==221;total+=len(seen)
  print('PASS',allow,z['goal'],'dimension',d,'terms',len(seen),'round',ceil(fl),flush=True)
 return total
if __name__=='__main__':
 tot=0
 for l,ds,goal in [('agl',18,29),('gkv',18,24),('gku',15,20)]:
  z=json.loads((P/('w5n'+l+'-00-J.json')).read_text());assert ceil(F(z['floor']))==goal
  tot+=run(l,False,[('w5n'+l+'-00-J',0),('w5n'+l+'-'+str(ds)+'-gap',ds)])
 print('PASS new three whole supports',tot,'terms')
