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
for x in (1,2,3):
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

import time
permarr=np.array(P,dtype=np.int16)
zzs=(25*permarr[:,None,None,:]+5*permarr[None,:,None,:]+permarr[None,None,:,:]).reshape(-1,5).astype(np.uint8);assert len(zzs)==120**3
p2=10009
def det4(D,m):
 a,b,c,d,e,f,g,h,i,k=D
 # 2x2 Schur over first pair, with fallback for singular pivot.
 # Explicit 4×4 indefinite determinant; four 3x3 cofactors stay bounded via modular arithmetic after products.
 def three(a,b,c,d,e,f,g,h,i):return (a*((e*i-f*h)%m)-b*((d*i-f*g)%m)+c*((d*h-e*g)%m))%m
 return (a*three(e,f,g,f,h,i,g,i,k)-b*three(b,f,g,c,h,i,d,i,k)+c*three(b,e,g,c,f,i,d,g,k)-d*three(b,e,f,c,f,h,d,g,i))%m
def sch(pm,perm):
 global pr;pr=pm
 G=K[:5,:5]-sum(Q[v[:,None],v]for v in perm);iv=inv(G[:4,:4])
 assert iv is not None
 cr0=sum(Q[perm[k,:,None],zz[:,k]]for k in range(3))
 rows=[(K[:4,5+t,None]-cr0[:4])%pr for t in range(5)]
 return {(i,j):(K[5+i,5+j]-TT-(rows[i].T@iv%pr)@rows[j])%pr for i,j in combinations_with_replacement(range(4),2)}
st=Counter();t0=time.time();ss=Counter();bad=[]
for it,idx in enumerate(combinations_with_replacement(range(12),3)):
 perm=np.array([reps[i]for i in idx])
 common=sum(perm[k,:,None]==zz[:,k]for k in range(3))
 good=np.ones(len(zzs),dtype=bool)
 for i in range(5):ok=(common<=cap[:,i,None]).all(axis=0);good&=ok[zzs[:,i]]
 w=zzs[good];st['named']+=len(w)
 for pm in (10007,10009):
  mx=sch(pm,perm);D=[h[w[:,i],w[:,j]]for (i,j),h in mx.items()]
  w=w[det4(D,pm)==0];st[pm]+=len(w)
 assert not len(w) or it<363
 if it%100==0:print(it,dict(st),flush=True)
assert st=={'named':30381624,10007:3053,10009:0}
print('PASS',dict(st), 'over 364 positive label multisets')

