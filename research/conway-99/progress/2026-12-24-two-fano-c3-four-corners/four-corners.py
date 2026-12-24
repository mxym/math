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
r=range(5)
adj=[[0]*10 for _ in range(10)]
for i,j in product(r,repeat=2):
 if j not in (i,(i+1)%5):adj[i][5+j]=adj[5+j][i]=1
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


# Four occupied corners imply four orthogonal difference fields of norm 6 after scaling.
# Each takes values +1,-1 on the two opposite-shore sites of Fano1 in X_x.
K=KL[:10,:10].copy()
for x in range(4):
 X=[i for i in range(4,14) if (i not in f[0][x//2] and i not in Ac[x])]
 assert len(X)==2,(x,X)
 e=np.zeros(10,dtype='int64');e[X[0]-4]=1;e[X[1]-4]=-1
 K-=550*e[:,None]*e
Q=LL[:5,:5];P=list(permutations(range(5)));D5=[tuple((s*x+y)%5 for x in range(5))for s in [1,-1]for y in range(5)]
reps=[p for p in P if p==min(tuple(u[x]for x in p)for u in D5)]

from itertools import combinations_with_replacement
import sys,time
pr=10007
def inv(A):
 V=[[int(z)%pr for z in a]+[int(i==j)for j in range(len(A))]for i,a in enumerate(A)]
 for j in range(len(A)):
  k=next((k for k in range(j,len(A))if V[k][j]),None)
  if k is None:return
  V[j],V[k]=V[k],V[j];s=pow(V[j][j],-1,pr);V[j]=[z*s%pr for z in V[j]]
  for k in range(len(A)):
   if k!=j:s=V[k][j];V[k]=[(x-s*y)%pr for x,y in zip(V[k],V[j])]
 return np.array([r[len(A):]for r in V],dtype='int64')
zz=np.array(list(product(range(5),repeat=3)));nz=len(zz)
TT=sum(Q[zz[:,k,None],zz[:,k]]for k in range(3))
eq=(zz[:,None,:]!=zz).all(axis=-1)
cap=np.array([[2-int(j in Ac[i])-len(Ac[i]&Ac[j])for j in range(9,14)]for i in range(4,9)])
from collections import Counter
stats=Counter();surv=Counter()
t0=time.time();resall=[]
for it,inds in enumerate(combinations_with_replacement(range(12),3)):
 perm=np.array([reps[i]for i in inds])
 G=K[:5,:5]-sum(Q[v[:,None],v]for v in perm)
 ia=(0,1,2,3);iv=inv(G[:4,:4])
 assert iv is not None,(inds,G)
 cr0=sum(Q[perm[k,:,None],zz[:,k]]for k in range(3));common=sum(perm[k,:,None]==zz[:,k]for k in range(3))
 rows=[];ls=[]
 for t in range(5):
  rows.append((K[:4,5+t,None]-cr0[:4])%pr);ls.append(np.flatnonzero((common<=cap[:,t,None]).all(axis=0)))
 B={}
 for i in range(5):
  for j in range(i,5):
   B[i,j]=(K[5+i,5+j]-TT-(rows[i].T@iv%pr)@rows[j])%pr
 n=0;whole=0
 def ext(pts):
  global n,whole
  k=len(pts)
  if k==5:
   if not np.all(np.sort(zz[pts],axis=0)==np.arange(5)[:,None]):return
   whole+=1
   if len(resall)<4:resall.append((inds,pts.copy()))
   return
  cand=ls[k]
  if pts:cand=cand[eq[np.array(pts)[:,None],cand].all(axis=0)]
  for i,j in combinations(range(k),2):
   x,y=pts[i],pts[j];a=B[i,i][x,x];b=B[i,j][x,y];d=B[j,j][y,y];c=B[i,k][x,cand];e=B[j,k][y,cand];f=B[k,k][cand,cand]
   ds=((a*d-b*b)*f-a*e*e-d*c*c+2*b*c*e)%pr
   cand=cand[ds==0]
   if not cand.size:return
  if k==2:n+=len(cand)
  for u in cand:ext(pts+[int(u)])
 ext([])
 stats['3cases']+=n;stats['5cases']+=whole;surv[whole]+=1
 if it%40==0:print(it,stats,round(time.time()-t0,2),flush=True)
assert stats=={'3cases':1132,'5cases':0} and surv=={0:364}
print('PASS all 364 unordered triples; 1132 admissible three-site assignments, zero five-site assignments.')

