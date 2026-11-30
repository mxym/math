"""Two fixed-block tests for Clifford-encoded Gaussian/covariance transfer."""
import numpy as np
from random import Random
from statistics import median
import sys
from fractions import Fraction as F
from math import comb,sqrt,isqrt
from time import perf_counter,process_time
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError('ordinary Python mode required')
P=65521
assert all(P%q for q in range(2,isqrt(P)+1))
def right(n,M,d):
    t=n//2;u,v=[w for w in next(g for g in M[(d-1)%len(M)] if t in g) if w!=t]
    R=np.array([((1<<t)<<n)|z for z in (0,1<<u,1<<v,(1<<u)|(1<<v))],dtype=np.int64)
    A=np.array([1,1,1,-1],dtype=np.int64)
    return R,A

def update(R,A,n,j,g):
    # Store twice the local real Pauli-adjoint coefficients; uniform
    # factors of 2 are inverted only in the independent matrix test.
    G=sum(1<<i for i in g)
    C=(R>>n if j&1 else R)&G
    Rs=[R];As=[A*(1+(C==0))]
    D=G
    while D:
        X=C&D
        par=((X>>g[0])^(X>>g[1])^(X>>g[2]))&1
        I=(C!=0)&(par==0)
        if np.any(I):
            Rs.append(R[I]^(D if j&1 else D<<n));As.append(A[I]*((-1)**(1+D.bit_count())))
        D=(D-1)&G
    Q=np.concatenate(Rs);B=np.concatenate(As)
    if not len(Q):return Q,B
    o=np.argsort(Q,kind='stable')
    Q=Q[o];X=np.r_[0,np.flatnonzero(Q[1:]!=Q[:-1])+1]
    # At most four predecessor codes per output: one fixed conserved
    # triple, at most four compatible changed triples (one if all zero).
    assert np.max(np.diff(X,append=len(Q)))<=4
    V=np.add.reduceat(B[o],X);c=V!=0
    return Q[X[c]],V[c]

def pauli_block(n,M,d,w=4):
 R,A=right(n,M,d);count=1
 for j in range(d-2,d-w-1,-1):
  for g in M[j%len(M)]:
   R,A=update(R,A,n,j,g);count+=1
 return R,A,count

def covariance(n,M,d):
 R,A,count=pauli_block(n,M,d);sq=A*A;Z=1<<(2*count);assert int(sq.sum())==Z
 K=1+2*n+comb(2*n,2)
 T=int(sq.sum()) if K>=len(R) else int(np.partition(sq,-K)[-K:].sum())
 z=F(Z-T,Z)
 return len(R),K,z

def fw(T):
 n=(T.size-1).bit_length()
 for j in range(n):
  Q=T.reshape(-1,2,1<<j);a,b=Q[:,0].copy(),Q[:,1].copy()
  Q[:,0]=a+b;Q[:,1]=a-b
def gf(S,n):
 D={}
 for x in S:
  s=int(x)
  while s:
   d=s.bit_length()
   if d not in D:D[d]=s;break
   s^=D[d]
  if len(D)==n:break
 return len(D)
def parity(n,M,d,p=P):
 N=1<<n;X=np.arange(N,dtype=np.int64);i=d-4
 A,B,C,D=[M[j%len(M)] for j in range(i,d)]
 def counts(G):
  R=np.zeros(N,dtype=np.int16)
  for g in G:R+=(X&sum(1<<w for w in g))!=0
  return R
 a,c=counts(A),counts(C);m=n//3;W=np.array([(-1)**j*3**(2*m-j) for j in range(2*m+1)],dtype=np.int64)[a+c]%p
 b=phase(X,B).astype(np.int64)%p
 fw(W);fw(b);V=(W%p)*(b%p)%p;fw(V);V=(V%p)*pow(N*(1<<(4*m)),-1,p)%p
 Z=V*V%p;fw(Z)
 z=gf(np.flatnonzero(Z%p),n)
 # First column of R_A is its explicit signed convolution kernel.
 # Then one remaining reflected bank via the exact XOR transform.
 vals=np.array([(-1)**j*3**(m-j) for j in range(m+1)],dtype=np.int64)
 col=vals[a]*pow(1<<(2*m),-1,p)%p
 col*=1-2*(np.bitwise_count(X)&1).astype(np.int64)
 col=(col*phase(X,B).astype(np.int64))%p
 fw(col);col=col*phase(X,C).astype(np.int64)%p;fw(col)
 e=phase(X,D).astype(np.int64)
 col=col*pow(N,-1,p)*e%p
 q=gf(np.flatnonzero(col%p),n)
 return z,q,V*e%p,col

def independent():
 p=P;R=Random(712911);ct=0
 for n in (3,6):
  N=1<<n;idx=np.arange(N)
  H=np.array([[(-1)**((i&j).bit_count()%2) for j in range(N)] for i in range(N)],dtype=np.int64)
  I=np.eye(N,dtype=np.int64);h=pow(N,-1,p)
  for k in range(8):
   M=[]
   for j in range(3):
    s=R.sample(range(n),n);M.append([tuple(s[i:i+3]) for i in range(0,n,3)])
   d=R.choice((4,6,8))
   U=I.copy()
   for j in range(d-4,d):
    v=phase(idx,M[j%3]).astype(np.int64)
    G=np.diag(v) if j&1 else ((H@(v[:,None]*H))*h)%p
    U=(G@U)%p
   _,_,x,col=parity(n,M,d,p)
   assert np.array_equal(x,U.diagonal()) and np.array_equal(col,U[:,0])
   O=(U.T@U[idx^(1<<(n//2)),:])%p
   O=(((H@O)%p)@H)*h%p   # conjugate back to the alternating frame
   Q,V,den=pauli_block(n,M,d);W={int(x):int(y)%p for x,y in zip(Q,V)}
   K=(1<<den)*h%p
   for b in range(N):
    sgn=H[b]
    for a in range(N):
     val=int(O[idx^a,idx]@sgn)*K%p
     assert val==W.get(a|(b<<n),0)
   ct+=1
 return ct

def bench(n,d):
 A=[[],[]];B=[[],[]];truth=refexact(n)
 for i in range(7):
  for j in (i%2,1-i%2):
   t=perf_counter();s=process_time();M=matchings(n)
   if j:
    v=covariance(n,M,d);h=parity(n,M,d)[:2]
   else:y,e,*_=fast(n,M,d,True)
   A[j].append(perf_counter()-t);B[j].append(process_time()-s)
   if not j:assert abs(F(y)-truth)<=e
 assert v[-1]>F(1,400) and h==(n,n)
 print(n,d,'degree-2 count budget, minimum missing normalized HS square',v[1:],
       'diag-square Walsh and first column ranks',h,
       'lower operator error',sqrt(float(v[-1])),flush=True)
 print('complete alternating frame vs full structural screen cold median ms',
       [1000*median(t) for t in A],'CPU ms',[1000*median(t) for t in B],flush=True)

if __name__=='__main__':
 assert sys.argv[1:] in ([],['--test'])
 if sys.argv[1:]:print('independent full modular block matrices',independent(),flush=True)
 for n,d in ((15,16),(18,10)):bench(n,d)
