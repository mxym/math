"""Number the 6 anchor and 3r spoke sites followed by the third positive."""
from functools import lru_cache
from itertools import combinations,permutations,product
import numpy as np
def core(c,e):
 r=len(c);n=7+3*r;A=[0]*n
 def join(i,j):
  A[i]|=1<<j;A[j]|=1<<i
 for k in range(0,n-1,3):
  for i,j in combinations(range(k,k+3),2):join(i,j)
 for i,b in enumerate(c):
  x=6+3*i;u,v=divmod(b,2)
  join(x,1+u);join(x,4+v);join(x+1,2-u);join(x+2,5-v)
 for i,j in e:join(6+i,6+j)
 if any((A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2 for i in range(n) for j in range(i)):return
 return tuple(A)
def canonical(c,e):
 r=len(c);ans=None
 for flip,sw,p in product(range(4),range(2),permutations(range(r))):
  h=[0]*r
  for i in range(r):
   x=c[i]^flip;h[p[i]]=((x&1)*2+(x>>1)) if sw else x
  def v(k):
   i,t=divmod(k,3)
   return 3*p[i]+(3-t if sw and t else t)
  ee=tuple(sorted(tuple(sorted((v(i),v(j)))) for i,j in e))
  key=tuple(h),ee
  if ans is None or key<ans:ans=key
 return ans
@lru_cache(None)
def boards(r):
 assert r in (2,3)
 edge_sets=[()]
 if r==2:
  for m in range(1,4):
   for X in combinations(range(3),m):
    for Y in permutations(range(3),m):
     if sum(a!=2 and b!=2 for a,b in zip(X,Y))>2 or sum(a!=1 and b!=1 for a,b in zip(X,Y))>2:continue
     edge_sets.append(tuple((a,3+b) for a,b in zip(X,Y)))
 a=set();n=p=0
 for c,e in product(product(range(4),repeat=r),edge_sets):
  n+=1
  if core(c,e) is None:continue
  p+=1;a.add(canonical(c,e))
 return n,p,sorted(a)
@lru_cache(None)
def exterior0(r):
 v=[]
 for t in product(range(-1,3),repeat=r+2):
  w=sum(1<<(3*i+j) for i,j in enumerate(t) if j>=0)
  for h in (0,1):
   mask=w|(h<<(6+3*r))
   for z in (-1,0):
    if z==0 and mask&1 and mask&8:continue
    v.append((mask,z))
 return np.array(v,dtype=int).T

def rows(c,e,core):
 r=len(c);n=len(core);m,zcol=exterior0(r)
 A=np.array([[m>>j&1 for j in range(n)] for m in core]);D=3*np.eye(n,dtype=int)-A
 s=n-1;Z=np.zeros(n,dtype=int);Z[[0,3,s]]=1
 z=np.array(m[:,None]&(1<<np.arange(n))>0,dtype=int)
 need=12*np.eye(n,dtype=int)+2-A-A@A
 left=np.tril_indices(n)
 v=14-A.sum(axis=1)
 ok=np.all(2-z>=z@A,axis=1)
 for i,j in zip(*left):
  if need[i,j]==0:ok&=(z[:,i]*z[:,j]==0)
 z=z[ok];vZ=zcol[ok]
 bmat=np.array([sum(D[i] for i in range(3*j,3*j+3)) for j in range(r+2)])
 wmat=np.column_stack([-z[:,3*j:3*j+3].sum(axis=1) for j in range(r+2)])
 forms=[(Z,vZ,3,39)]
 for j in (0,1):
  forms.append((bmat[j]-Z,wmat[:,j]-vZ,0,28))
 for j in range(2,r+2):
  forms.append((bmat[j]-Z,wmat[:,j]-vZ,0,42))
  for i in (0,1):
   forms.append((bmat[j]+bmat[i]-Z,wmat[:,j]+wmat[:,i]-vZ,3,39))
 okay=np.ones(len(z),dtype=bool)
 def ref(add):
  nonlocal okay
  okay&=add
 budgets=[]
 for idx,(b,x,q,cost) in enumerate(forms):
  if q==0:
   if max(abs(b))>1:return
   ref(abs(x)<=1)
  else:
   if max(b)>1 or min(b)<-2:return
   ref((x<=1)&(x>=-2))
   a=sum(b*(b+1))//2
   if a>3:return
   ref(x*(x+1)//2<=3-a)
   # if nonunit, double neighbors of its positive sites / no negative-single neighbor of double
   for j in np.flatnonzero(b>0):ref((x!=-2)|(z[:,j]==1))
   for j in np.flatnonzero(b==-2):ref(((x!=1)|(z[:,j]==1))&((x!=-1)|(z[:,j]==0)))
  if idx in (1,2):
   h=0 if idx==1 else 3
   nedge=sum(A[i,j] for i,j in combinations(np.flatnonzero(b==-1),2))
   c=(x==-1)*np.sum(z[:,b==-1],axis=1)-((vZ==0)&(z[:,s]==1)&(z[:,h]==1))
   ref((c>=0)&(c<=4-nedge));budgets.append((c,4-nedge))
   cp=(x==1)*np.sum(z[:,b==1],axis=1)
   npedge=sum(A[i,j] for i,j in combinations(np.flatnonzero(b==1),2))
   ref(cp<=5-npedge);budgets.append((cp,5-npedge))
 z=z[okay];vZ=vZ[okay]
 if not len(z):return
 M=[];rhs=[]
 def put(v,t):M.append(np.asarray(v,dtype=int));rhs.append(int(t))
 put(np.ones(len(z)),99-n)
 for i,j in zip(*left):put(z[:,i]*z[:,j],need[i,j])
 for b,x,q,cost in forms:
  x=x[okay]
  put(x,-11*q-sum(b));put(x*x,cost-b@b)
  for j in range(n):put(z[:,j]*x,-4*b[j]-2*q-A[j]@b)
 # Specify existing shared zero for each nonmissing pair and none for skipped pair.
 for i in (0,3):put((vZ==0)*z[:,i]*z[:,s],1)
 for v,t in budgets:put(v[okay],t)
 M=np.array(M,dtype=int);rhs=np.array(rhs,dtype=int)
 slack=np.zeros((len(rhs),len(budgets)),dtype=int);slack[-len(budgets):]=np.eye(len(budgets),dtype=int)
 return np.column_stack((M,slack)),rhs

