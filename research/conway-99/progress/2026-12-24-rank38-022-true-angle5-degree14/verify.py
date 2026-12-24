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
from array import array
import sys
d=5
assert d in (5,7)
t=0 if d==7 else 3
X=[v for v in product(range(7),repeat=4)if dot(v,v)==(1-t*t)%7];n=len(X)
def rel(y,z):
 if y==z or t==0 and all((a+b)%7==0 for a,b in zip(y,z)):return 99
 h=(t*t+dot(y,z))%7
 if t==0:return {0:-7,1:99,2:99,3:5,4:-5,5:99,6:3}[h]
 return {0:7,1:-3,2:99,3:5,4:-5,5:99,6:3}[h]
T=[array('b',(rel(y,z)for z in X))for y in X]
ad=[sum(1<<j for j,s in enumerate(row)if s!=99)for row in T]
@lru_cache(None)
def cm(i,j):
 C=ad[i]&ad[j];F=0
 while C:
  q=C&-C;k=q.bit_length()-1;C^=q
  if quad(d,d,d,T[i][j],T[i][k],T[j][k]):F|=q
 return F
@lru_cache(None)
def mintup(s):
 k=next(k for k in range(2,10)if k*(k-1)//2==len(s));ij=list(combinations(range(k),2))
 # Use every nonzero coefficient on this exact subset; smaller supports are screened separately.
 for sg in product((1,-1),repeat=k-1):
  e=(1,)+sg;se=sum(e);base=25*k+2*sum(c*e[i]*e[j]for (i,j),c in zip(ij,s))
  for v in range(-4,5):
   h=base+25*v*v+2*d*v*se+11*((k+v)%2)
   if h!=0 and h<28 or h in (32,52):return False
 return True
def compat(G):
 return mintup(tuple(T[v][w]for v,w in combinations(G,2)))

def opt(i,j):
 best=14;calls=0
 def go(L,C):
  nonlocal calls,best
  calls+=1;ell=len(L)
  # Last member creates exactly all new signed supports.
  for k in range(2,min(4,ell)+1):
   if any(not compat(u+(L[-1],))for u in combinations(L[:-1],k-1)):return
  assert ell<=14, ('15-class necessary star survives',L)
  if ell+C.bit_count()<=best:return
  rem=C;O=[];B=[];c=0
  while rem:
   c+=1;sl=rem
   while sl:
    b=sl&-sl;v=b.bit_length()-1;sl^=b;rem^=b;sl&=~ad[v];O.append(v);B.append(c)
  for v,c in zip(reversed(O),reversed(B)):
   if ell+c<=best:return
   C1=C&ad[v]
   for w in L:C1&=cm(w,v)
   go(L+(v,),C1);C^=1<<v
 go((i,j),cm(i,j));return best,calls
seen=set();answers=[]
for j in range(1,len(X)):
 if T[0][j]==99:continue
 key=(T[0][j], all((a+b)%7==0 for a,b in zip(X[0],X[j])))
 if key not in seen:
  seen.add(key);res=opt(0,j);answers.append(res[0]);print(key,res,flush=True)
assert len(answers)==6 and all(cap==14 for cap in answers)
print('PASS no 15 distinct projective neighbors of absolute real product 5/2; thresholds are not witnesses')
