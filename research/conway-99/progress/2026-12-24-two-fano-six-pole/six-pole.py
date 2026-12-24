"""Exact verifier, Python 3.10+ and NumPy. All mathematical tests are integer or rational."""
from itertools import *
from fractions import Fraction as F
from collections import Counter
from math import lcm
import numpy as np
def physical(mask):
 # Physical corner x=2*i+j in sign i of Fano1 and sign j of Fano2.
 # Fano1 P ordered ++,+-, N ordered -+,--; Fano2 P ordered ++,-+, N ordered +-,--.
 f=[([0,1]+list(range(4,9)),[2,3]+list(range(9,14))),
    ([0,2]+list(range(14,19)),[1,3]+list(range(19,24)))]
 # Fano complement: dot(v,l)=1. Choose p1=1,p2=2, lines n1=2, n2=1 => off diagonal edges.
 def dot(x,y):return (x&y).bit_count()%2
 A=[set()for _ in range(24)]
 def edge(u,v):A[u].add(v);A[v].add(u)
 for P,N in f:
  for i,p in enumerate([1,2,3,4,5,6,7]):
   for j,q in enumerate([2,1,3,4,5,6,7]):
    if dot(p,q):edge(P[i],N[j])
 for i,j in product(range(2),repeat=2):
  P=f[0][i];N=f[1][j]
  a=[u for u in P[2:]if not A[u].intersection(N)]
  b=[u for u in N[2:]if not A[u].intersection(P)]
  assert len(a)==len(b)==2
  if mask>>(2*i+j)&1:b=b[::-1]
  for p,q in zip(a,b):edge(p,q)
 return f,A
from itertools import product,combinations_with_replacement,permutations
from collections import Counter
p=11;w=(1,3,9,5,4);r=range(5)
def Lsite(t):return tuple((t[0]*w[i]+t[1]*w[-i])%11 for i in r)
def Rsite(t):return tuple((2*t[0]*w[i]+6*t[1]*w[-i])%11 for i in r)
def orbit(a,b):return {(a*j%11,b*pow(j,-1,11)%11)for j in w}|{(b*j%11,a*pow(j,-1,11)%11)for j in w}
from functools import lru_cache
@lru_cache(None)
def local(a,b):return min(orbit(a,b))
def norm(ts):return min(tuple(sorted(local(s*a%11,s*b%11)for a,b in ts))for s in range(1,11))
V=sorted(set(local(a,b)for a,b in product(range(11),repeat=2)))
dom=sorted({norm(ts)for ts in combinations_with_replacement(V,3)if ts!=((0,0),)*3 and sum(a*b for a,b in ts)%11==0})
print(len(V),len(dom),flush=True)
ps=list(permutations(r))
def exactcovers(pset):
 ## Test if zero-sums matching triples can cover each of the two last components' positions.
 q=set(pset)
 return [(si,sj)for si in ps for sj in ps if all((i,si[i],sj[i])in q for i in r)]
def groups(ts,side):
 v=[side(t)for t in ts];pat=[h for h in product(r,repeat=3)if sum(v[i][h[i]]for i in range(3))%11==0]
 return exactcovers(pat)
good=[]
for ts in dom:
 a=groups(ts,Lsite);b=groups(ts,Rsite)
 if a and b:good.append(ts)
print('allowed after sign-pools',len(good),good)


ids=range(30)
ix=lambda c,sd,i:10*c+5*sd+i
adj=[[0]*30 for k in ids]
for c in range(3):
 for i,j in product(r,repeat=2):
  if j not in (i,(i+1)%5):
   a,b=ix(c,0,i),ix(c,1,j);adj[a][b]=adj[b][a]=1
E=list(combinations(ids,2));pos={e:i for i,e in enumerate(E)}
rhs=np.array([2-adj[int(a)][int(b)]-sum(x*y for x,y in zip(adj[a],adj[b]))for a,b in E]+[11]*30)
pools={(c,'M'):[(ix(c,0,i),ix(c,1,j))for i,j in product(r,repeat=2)]for c in range(3)}
for c in range(3):
 for sd,k in enumerate('LR'):
  pools[c,k]=[(ix(c,sd,i),ix(c,sd,(i+2)%5))for i in r]
def colgen(ts):
 v=[k for t in ts for side in (Lsite,Rsite)for k in side(t)];cs=[]
 for sd in (0,1):
  for h in product(r,repeat=3):
   b=tuple(ix(c,sd,i)for c,i in enumerate(h))
   if sum(v[j]for j in b)%11==0:cs.append(b)
 for mode in [('M','M','M')]+list(permutations('LMR')):
  for h in product(*(pools[c,k]for c,k in enumerate(mode))):
   b=sum(h,())
   if sum(v[j]for j in b)%11:continue
   cs.append(b)
 return sorted(set(tuple(sorted(c))for c in cs))
def maskgs(ts,fun):
 ps=groups(ts,fun);return [frozenset(tuple((i,b[i],c[i]))for i in r)for b,c in ps]
def leg2(ts,fun):
 gs=maskgs(ts,fun)
 return [a|b for i,a in enumerate(gs)for b in gs[:i]if not a&b]


assert len(dom)==15 and len(good)==6
prices={"0":[-9918,[-128,-128,-128,-128,-128,-128,-43,-128,-100,-128,-128,-128,-128,-128,21,21,21,21,21,-128,-128,-128,-128,-128,107,107,107,107,107,-128,-128,-128,-128,-128,-43,-128,-100,-128,-128,-128,-128,-128,21,21,21,21,21,-128,-128,-128,-128,-128,107,107,107,107,107,-128,-128,-128,-128,-43,-128,-100,-128,-128,-128,-128,-128,21,21,21,21,21,-128,-128,-128,-128,-128,107,107,107,107,107,-128,-128,-128,-43,-128,-100,-128,-128,-128,-128,-128,21,21,21,21,21,-128,-128,-128,-128,-128,107,107,107,107,107,-128,-128,-43,-128,-100,-128,-128,-128,-128,-128,21,21,21,21,21,-128,-128,-128,-128,-128,107,107,107,107,107,-128,-128,-128,-128,43,43,43,43,43,-128,-128,-128,-128,-128,-43,-43,-43,-43,-43,-128,-128,-128,-128,-128,-128,-43,-128,128,128,128,128,128,43,43,43,43,43,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-85,0,0,0,0,0,-128,-128,-128,-128,-128,-85,-85,-85,-85,-85,-128,-128,-128,-128,-128,-128,128,128,128,128,128,85,85,85,85,85,-128,-128,-128,-128,-128,-85,-85,-85,-85,-85,28,28,28,28,28,-128,-128,-128,-128,-128,-57,-57,-57,-57,-57,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,128,128,128,-128,128,128,128,-128,128,-128,128,128,-128,-128,-128,-128,128,-128,-128,128,128,-128,-128,128,128,128,-128,128,-128,128,128,-128,-128,128,128,-128,-128,128,128,-128,-128,128,128,128,-128,128,-128,128,-128,128,128,128,-128,-128,128,128,-128,-128,128,128,128,-128,128,-128,-128,128,128,128,-128,128,128,128,-128,-128,-128,128,128,-128,128,-128,-128,-128,-128,-128,128,128,-128,128,-128,128,128,128,-128,-128,-128,-128,128,-128,128,128,-128,-128,-128,128,128,128,-128,-128,-128,128,-128,128,128,128,-128,-128,128,128,-128,128,-128,128,-128,128,128,128,-128,-128,128,128,128,-128,128,-128,128,128,128,-128,-128,-128,-128,-128,-128,-128,-128,128,128,128,-128,-128,-128,128,-128,-128,128,128,-128,-128,128,128,-128,-128,128,-128,128,128,128,-128,-128,-128,128,128,128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-42,-42,-42,-42,-42,129,-42,129,-127,129,129,129,129,129,129,129,129,129,129,129,44,44,44,44,44,-127,-127,-127,-127,-127]],"4":[-7455,[-128,-128,-128,-128,-118,-118,128,128,128,128,-128,-117,-117,-128,-90,-90,-6,128,-6,-75,128,128,-75,-128,-128,51,23,51,-128,-128,-128,68,98,98,-128,128,-128,-128,128,-64,-64,128,110,110,-28,-22,-28,58,-3,-3,58,128,128,-11,-128,-11,128,-128,-128,128,128,37,-102,37,-115,-76,-128,-128,-76,128,128,128,-128,128,128,-79,-79,128,128,128,-128,-128,-128,128,-128,128,128,37,-102,37,-115,-76,-128,-128,-76,128,128,128,-128,128,128,-79,-79,128,128,128,-128,-128,-128,128,98,98,-128,128,-128,-128,128,-64,-64,128,110,110,-28,-22,-28,58,-3,-3,58,128,128,-11,-128,-11,128,-128,-128,-128,-128,-113,87,128,128,87,-128,-128,-66,-128,-66,-128,128,128,-128,-128,-80,128,128,128,-80,-128,-128,-128,-113,87,128,128,87,-128,-128,-66,-128,-66,-128,128,128,-128,-128,-80,128,128,128,-80,-128,-28,-61,-45,128,128,-45,-99,-99,128,-128,128,-54,117,117,-54,-128,-110,41,128,41,-110,-128,128,-36,-104,-104,-36,-128,-128,-128,128,-128,13,-128,-128,13,66,128,-87,-128,-87,128,-61,-45,128,128,-45,-99,-99,128,-128,128,-54,117,117,-54,-128,-110,41,128,41,-110,-128,-128,-128,-128,-128,-128,128,128,128,-63,128,128,-63,-128,-128,48,32,48,-128,-128,-128,95,98,98,-128,128,-128,62,-13,-13,62,128,128,-14,-128,-14,128,-128,-128,104,104,13,-112,13,128,-88,-88,128,128,128,-128,-128,-128,128,-128,104,104,13,-112,13,128,-88,-88,128,128,128,-128,-128,-128,128,98,98,-128,128,-128,62,-13,-13,62,128,128,-14,-128,-14,128,-128,-128,-128,-128,-128,128,128,-128,-128,-89,128,128,128,-89,-128,-128,-128,-128,128,128,-128,-128,-89,128,128,128,-89,-128,10,-51,76,76,-51,-128,-78,38,128,38,-78,-128,11,-128,-128,11,75,128,-76,-128,-76,128,-51,76,76,-51,-128,-78,38,128,38,-78,-128,-128,-128,-128,-80,107,128,107,-80,-128,-128,-128,128,-76,-128,-76,128,-128,-128,128,-76,-128,-76,128,-128,-80,107,128,107,-80,-128,128,128,128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,-128,130,-121,-126,-126,-121,-125,-125,-20,121,-20,130,-112,-126,-126,-112,-126,-126,-51,122,-51,130,0,0,130,130,13,82,129,82,13]]}
for tag,(gap,price) in prices.items():
 z=colgen(good[int(tag)]); assert len(price)==len(rhs)
 def val(t):return sum(price[pos[e]]for e in combinations(t,2))+sum(price[len(E)+i]for i in t)
 assert min(map(val,z))>=0 and sum(int(a)*b for a,b in zip(rhs,price))==gap<0
 print('integer price',tag,len(z),gap,flush=True)
passed=[]
for flag in range(16):
 _,a=physical(flag)
 if all(len(a[i]&a[j])<=2-int(j in a[i])for i,j in combinations(range(24),2)):passed.append(flag)
assert passed==[15]; print('unique named 24-core',passed,flush=True)
def reduction(aa):
 a=[[F(x)for x in row]for row in aa];n=len(a);m=len(a[0]);cols=[];i=0
 for j in range(min(n,m)):
  k=next((k for k in range(i,n)if a[k][j]),None)
  if k is None:continue
  a[i],a[k]=a[k],a[i];d=a[i][j];a[i]=[u/d for u in a[i]]
  for k in range(n):
   if k!=i:
    d=a[k][j];a[k]=[u-d*v for u,v in zip(a[k],a[i])]
  cols.append(j);i+=1
  if i==n:break
 return a,cols
f,Ac=physical(15)
sids=np.arange(4,24)
rs=np.zeros((24,2),dtype=int)
for ff in range(2):
 for ss,sg in enumerate((1,-1)):rs[f[ff][ss],ff]=sg
AD24=np.array([[int(j in Ac[i])for j in range(24)]for i in range(24)])
CS10=1-10*AD24[:4,4:]-5*(rs[:4]@rs[4:].T)
g=CS10.T@CS10;assert np.all(g%2==0)
KL=33*(300*np.eye(20,dtype='int64')-100*AD24[4:,4:]+11-50*(rs[4:]@rs[4:].T)-g//2)
# Exact block Laplacian pseudoinverse.
small=[[F(3*(i==j)-adj[i][j])+F(1,10)for j in range(10)]+[F(i==j)for j in range(10)]for i in range(10)]
iv,piv=reduction(small);assert len(piv)==10
small=[[3300*(v-F(1,10))for v in row[10:]]for row in iv];assert all(x.denominator==1 for row in small for x in row)
LL=np.zeros((30,30),dtype='int64')
for k in range(3):LL[10*k:10*k+10,10*k:10*k+10]=np.array(small,dtype='int64')
cap=np.array([[2-AD24[i,j]-len(Ac[i]&Ac[j])for j in f[0][1][2:]]for i in f[0][0][2:]])
def GS(ts,fun,sd):
 gs=maskgs(ts,fun)
 return [np.array([sum(1<<ix(c,sd,i)for c,i in enumerate(h))for h in sorted(g)],dtype=np.int64)for g in gs]
def inc(ms):return ((ms[:,None]>>np.arange(30)[None,:])&1).astype('int64')
pm=np.array(list(permutations(range(5))));ps8=np.array([list(a[:4])+[5+i for i in b[:4]]for a in pm for b in pm])
ps10=np.array([list(a)+[5+i for i in b]for a in pm for b in pm])
keep8=np.array([0,1,2,3,5,6,7,8]);KS8=KL[keep8[:,None],keep8]
P=10007
def binv(A):
 n=len(A);I=np.tile(np.eye(8,dtype=np.int64),(n,1,1))
 A=A.copy()%P;good=np.ones(n,dtype=bool)
 rr=np.arange(n)
 for j in range(8):
  non=(A[:,j:,j]!=0);active=non.any(axis=1);good&=active
  z=j+non.argmax(axis=1)
  for B in (A,I):B[:,j,:],B[rr,z,:]=B[rr,z,:].copy(),B[:,j,:].copy()
  piv=IP[A[:,j,j]];A[:,j,:]=A[:,j,:]*piv[:,None]%P;I[:,j,:]=I[:,j,:]*piv[:,None]%P
  q=A[:,:,j].copy();q[:,j]=0
  A=(A-q[:,:,None]*A[:,None,j,:])%P;I=(I-q[:,:,None]*I[:,None,j,:])%P
 return good,I
IP=np.array([pow(i,P-2,P)for i in range(P)],dtype=np.int64)
ass=np.array(list(permutations(range(5),4)))+np.array([0,5,10,15])
bb=np.repeat(np.arange(4),5);loc=np.tile(np.arange(5),4)
def item(fa,fb,cap,allB,diag=False):
 R=inc(np.concatenate((fa,fb)));U=R@R.T;T=R@LL@R.T
 # full-shore available capacities for 5x5 opposite sign pairs
 allow=(U[ps10[:,:5,None],ps10[:,None,5:]]<=cap).all(axis=(1,2))
 Aps=ps8[allow]
 M=KS8[None,:,:]-T[Aps[:,:,None],Aps[:,None,:]]
 # Don't use floating tests in proofs. Just use primemod dimension as conservative check, all 14400 represented.
 good,IV=binv(M)
 # score leftover case where chosen 8 rows dependent mod P; never silently drop!
 skipped=int((~good).sum())
 for z,hh in zip(M[~good],Aps[~good]):
  q,piv=reduction(z.tolist());free=next(k for k in range(8)if k not in piv)
  ker=[F(0)for i in range(8)];ker[free]=1
  for j,k in enumerate(piv):ker[k]=-q[j][free]
  DD=lcm(*(F(v).denominator for v in ker));kk=np.array([int(v*DD)for v in ker],dtype='int64')
  assert max(abs(int(x))for x in kk)<10**7 and not (kk@z).any() # exact real null vector
  for bs in allB:
   JJ=R@LL@inc(bs).T
   u=kk@KL[keep8[:,None],np.arange(10,15)[None,:]];v=kk@JJ[hh,:]
   assert sorted(u)!=sorted(v)
 Aps=Aps[good];IV=IV[good]
 if not len(IV):return len(M),skipped,0
 results=np.zeros(len(IV),dtype=bool)
 for b in allB:
  B=inc(b);UB=R@LL@B.T;TB=B@LL@B.T
  # Test first 3 named physical vertices of S2+ against the 5 slots from b.
  gramB=KL[10+bb[:,None],10+bb[None,:]]-TB[loc[:,None],loc[None,:]]
  crossK=KL[keep8[:,None],(10+bb)[None,:]]
  for j in range(0,len(IV),256):
   h=Aps[j:j+256];iv=IV[j:j+256]
   cross=(crossK[None,:,:]-UB[h[:,:,None],loc[None,None,:]])%P
   rr=(gramB[None,:,:]-(cross.transpose(0,2,1)@iv%P@cross))%P
   ok=np.ones((len(h),len(ass)),dtype=bool)
   for tri in combinations(range(4),3):
    a,b,c=[ass[:,i]for i in tri]
    x=rr[:,a,a];y=rr[:,b,b];z=rr[:,c,c];u=rr[:,a,b];v=rr[:,a,c];w=rr[:,b,c]
    ok&=(x*y*z+2*u*v*w-x*w*w-y*v*v-z*u*u)%P==0
   results[j:j+len(h)]|=ok.any(axis=1)
 return len(M),skipped,int(results.sum())
import sys,time
EXPECTED={1:(15120,0,0),2:(5040,40,0),3:(7104,0,0),5:(15120,40,0)}
for ix0 in (1,2,3,5):
 ts=good[ix0];a=GS(ts,Lsite,0);b=GS(ts,Rsite,1);st=time.time()
 DIC=Counter();SS=[]
 for i,x in enumerate(a):
  for j,y in enumerate(a):
   if i==j or set(x)&set(y):continue
   ax=item(x,y,cap,b);DIC[ax]+=1;SS.append(ax)
 assert tuple(np.sum(SS,axis=0))==EXPECTED[ix0]
 print('TYPE',ix0,'pairs',len(SS),'total [core-compatible, modular-singular, surviving regular]',np.sum(SS,axis=0),DIC,'time',time.time()-st,flush=True)

print('PASS: no nonzero mode vanishes globally; six residual dimensions are necessary.')

