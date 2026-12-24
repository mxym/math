from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
U=[v+(a,)for a in (0,1,3)for v in product(range(7),repeat=4)if any(v) and (sum(k*k for k in v)+a*a)%7==1]
mu={0:7,1:-3,3:5}
def poss(h):return {0:[7,-7],1:[-3],6:[3],3:[5],4:[-5],2:[],5:[]}[h]
@lru_cache(None)
def tri(a,b,c):
 if a*b*c>0 and abs(a)==abs(b)==abs(c)==7:return False
 return not (a*b*c<0 and sorted(map(abs,(a,b,c))) in ([3,7,7],[5,5,7]))
@lru_cache(None)
def quad(a,b,c,d,e,f):
 # rows correspond to xy,xv,xw,yv,yw,vw. Every oriented sum of four halves is integral neutral.
 if not tri(a,b,d) or not tri(a,c,e) or not tri(b,c,f) or not tri(d,e,f):return False
 for i,j,k in product((1,-1),repeat=3):
  norm=50+i*a+j*b+k*c+i*j*d+i*k*e+j*k*f
  if norm<14 or norm in (16,26):return False
 return True
from functools import lru_cache
from array import array
X=[v for v in product(range(7),repeat=4)if dot(v,v)==1];n=len(X)
def rel(y,z):
 if y==z or all((a+b)%7==0 for a,b in zip(y,z)):return 99
 return {0:-7,1:99,2:99,3:5,4:-5,5:99,6:3}[dot(y,z)]
T=[array('b',(rel(y,z)for z in X))for y in X]
ad=[sum(1<<j for j,s in enumerate(row)if s!=99)for row in T]
@lru_cache(None)
def cm(i,j):
 C=ad[i]&ad[j];F=0
 while C:
  q=C&-C;k=q.bit_length()-1;C^=q
  if quad(7,7,7,T[i][j],T[i][k],T[j][k]):F|=q
 return F
@lru_cache(None)
def mintup(s):
 k=next(k for k in range(2,10)if k*(k-1)//2==len(s));ij=list(combinations(range(k),2))
 # Use every nonzero coefficient on this exact subset; smaller supports are screened separately.
 for sg in product((1,-1),repeat=k-1):
  e=(1,)+sg;se=sum(e);base=25*k+2*sum(c*e[i]*e[j]for (i,j),c in zip(ij,s))
  for d in range(-4,5):
   h=base+25*d*d+14*d*se+11*((k+d)%2)
   if h!=0 and h<28 or h in (32,52):return False
 return True
def compat(G):
 return mintup(tuple(T[v][w]for v,w in combinations(G,2)))

import sys
goal=int(sys.argv[1]) if len(sys.argv)>1 else 3
assert goal in (3,4)
U=[v for v in U if v[-1]!=0]
allbits=(1<<len(U))-1
B={k:sum(1<<i for i,u in enumerate(U) if u[-1]==k)for k in (1,3)}
# b_i[s] is the set of type-1 or 3 points with real product s allowed against orthogonal root i.
outer=[]
for v in X:
 S={s:0 for s in (-7,-5,-3,3,5,7)}
 for k,u in enumerate(U):
  for s in poss(dot(v,u[:4])):
   if tri(7,mu[u[-1]],s): S[s]|=1<<k
 outer.append(S)
@lru_cache(None)
def overlay(i,j):
 i,j=sorted((i,j));inside=0;s=T[i][j]
 for k in (1,3):
  a=mu[k];mm=0
  for c,V in outer[i].items():
   for e,W in outer[j].items():
    if quad(7,7,a,s,c,e): mm|=V&W
  inside|=mm&B[k]
 return inside
# Ignoring all additional real constraints among mixed candidates is safe for an upper bound.
MA=[sum(1<<j for j,u in enumerate(U)if u!=v and any(tri(mu[u[-1]],mu[v[-1]],s)for s in poss(dot(u,v))))for v in U]
def color(X):
 cnt=0
 while X:
  cnt+=1;sl=X
  while sl:
   b=sl&-sl;j=b.bit_length()-1;sl^=b;X^=b;sl&=~MA[j]
 return cnt
def decision(C,target):
 if C.bit_count()<target:return False
 rem=C;O=[];V=[];k=0
 while rem:
  k+=1;sl=rem
  while sl:
   b=sl&-sl;i=b.bit_length()-1;sl^=b;rem^=b;sl&=~MA[i];O.append(i);V.append(k)
 for i,k in zip(reversed(O),reversed(V)):
  if k<target:return False
  if target==1 or decision(C&MA[i],target-1):return True
  C^=1<<i
 return False
def goall(i,j):
 best=0;ctr=Counter();c0=Counter()
 def go(L,C,Y):
  nonlocal best
  ell=len(L)
  for k in range(2,min(7,ell)+1):
   if any(not compat(u+(L[-1],))for u in combinations(L[:-1],k-1)):return
  if ell==goal:
   r=color(Y);tt={3:35,4:30}[goal];key=Y
   ctr[0 if r<tt or not decision(Y,tt) else 1]+=1;c0[r]+=1;return
  if ell+C.bit_count()<goal:return
  rem=C;O=[];B=[];c=0
  while rem:
   c+=1;sl=rem
   while sl:
    b=sl&-sl;v=b.bit_length()-1;sl^=b;rem^=b;sl&=~ad[v];O.append(v);B.append(c)
  for v,c in zip(reversed(O),reversed(B)):
   if ell+c<goal:return
   C1=C&ad[v];Y1=Y
   for w in L:C1&=cm(w,v);Y1&=overlay(w,v)
   go(L+(v,),C1,Y1);C^=1<<v
 go((i,j),cm(i,j),overlay(i,j));return sum(ctr.values()),max(ctr),max(c0),sorted(ctr.items())
for k in (0,3,4,6):
 j=next(i for i,y in enumerate(X)if T[0][i]!=99 and dot(X[0],y)==k)
 res=goall(0,j);print(goal,k,res,flush=True)
 assert res[1]==0 and res[0]=={3:{0:72,3:110,4:104,6:119},4:{0:1236,3:2751,4:2481,6:3073}}[goal][k]
