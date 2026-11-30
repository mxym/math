"""Bounded phase-independent conditional target-history memory."""

import numpy as np
from math import isqrt, sqrt
from fractions import Fraction as F
from statistics import median
from random import Random
import sys
from time import perf_counter
from verify_factor_nonflat_matching_gram import matchings
def reflect(B,mask,rank):
 N=B.shape[1];X=np.arange(N,dtype=np.int64)
 bits=[1<<p for p in range(N.bit_length()-1) if mask>>p&1]
 pat=np.array([sum(t for i,t in enumerate(bits) if b>>i&1) for b in range(1<<rank)])
 ims=(X[(X&mask)==0][:,None]|pat).T.copy()
 signs=[(-1)**b.bit_count() for b in range(1<<rank)]
 for t in range(0,len(B),8):
  s=B[t:t+8]; q=s[:,ims[0]].copy()
  for a,sg in zip(ims[1:],signs[1:]):
   if sg==1:q+=s[:,a]
   else:q-=s[:,a]
  q*=2./(1<<rank)
  for a,sg in zip(ims,signs):
   if sg==1:s[:,a]-=q
   else:s[:,a]+=q
def masks(n,M):
 t=n//2; loc=lambda w:w-(w>t)
 enc=lambda G:sum(1<<loc(w) for w in G if w!=t)
 return tuple((next(enc(G) for G in A if t in G),
           tuple(enc(G) for G in A if t not in G)) for A in M)
def histories(n,M,k):
 N=1<<(n-1);X=np.arange(N,dtype=np.int64)
 C=masks(n,M);B=np.ones((1,N),np.float64); ex=0
 for j in range(k):
  a,E=C[j%3]; D=np.empty((2*len(B),N))
  D[:len(B)]=B; D[len(B):]=B
  if j&1:
   assert ex+(n+1)//2+5<53
   reflect(D[len(B):],a,2); ex+=1
  else:D[len(B):,(X&a)==a]*=-1
  B=D
  if j+1!=k:
   for b in E:
    if j&1:
     assert ex+(n+1)//2+5<53
     reflect(B,b,3);ex+=2
    else: B[:,(X&b)==b]*=-1
 return B,ex
def coefficient(k):
 H=1<<k;C=np.zeros((H,2),np.float64)
 for s in range(H):C[s,s>>(k-1)]=(-1)**(s&(s>>1)).bit_count()/sqrt(H)
 return C

UNIT=F(1,1<<53)
TINY=F(1,1<<950)
def gamma(m): return m*UNIT/(1-m*UNIT)
def mx(A): return F(float(np.max(np.abs(A))))
def calc(A,B):
 # (value, exact rational entrywise absolute-error bound)
 X,a=A;Y,b=B;k=X.shape[1];x,y=mx(X),mx(Y)
 V=X@Y
 assert np.isfinite(V).all()
 return V,k*(x*b+y*a+a*b+gamma(k+4)*x*y)+TINY
def sub(A,B):
 X,a=A;Y,b=B
 return X-Y,a+b+2*UNIT*(mx(X)+mx(Y))+TINY
def tr(A): return A[0].T,A[1]
def value(A): return A,F(0)
def cert(GV,gram_err,C,r):
 H=len(GV);G=GV,gram_err
 L,V=np.linalg.eigh(GV)
 assert np.isfinite(V).all() and np.isfinite(L).all() and np.all(L[1:]>=L[:-1])
 V=value(V)
 D=value(np.diag(L))
 o=sub(calc(tr(V),V),value(np.eye(H)))
 s=sub(calc(G,V),calc(V,D))
 a=H*(mx(o[0])+o[1]);b=H*(mx(s[0])+s[1])
 assert a<F(1,2)
 delta=2*b+(H+3*mx(L))*a
 keep=sum(map(F,L[-r:]))
 tail_lo=1-(keep+r*delta)/H
 tail_hi=1-(keep-r*delta)/H
 # Fixed phase-blind principal axes; exact span of stored dyadic columns.
 V=value(V[0][:,-r:].copy())
 K=calc(tr(V),calc(G,V));Z=calc(tr(V),calc(G,value(C)))
 W=value(np.linalg.solve(K[0],Z[0]))
 A=K[0];diag=A.diagonal()
 kap=F(float(diag.min()))-r*K[1]-(r-1)*mx(A-np.diag(diag))
 assert kap>0
 U=sub(value(C),calc(V,W));E=calc(tr(U),calc(G,U))
 en=sum(map(F,E[0].diagonal()))
 R=sub(Z,calc(K,W))
 lo=en-2*E[1]-2*r*(mx(R[0])+R[1])**2/kap
 hi=en+2*E[1]
 assert 0<=lo<=hi<1
 return tail_lo,tail_hi,lo,hi,delta,V[0]
def audit(n,d,M):
 r=isqrt((1<<n)//(4*d));k=(2*r-1).bit_length()
 assert 0<r and 2*d*r*r<=1<<(n-1) and k<d and k%2==0
 B,ex=histories(n,M,k);N=B.shape[1]
 assert ex==k//2+(k//2-1)*2*(n//3-1)
 G=(B@B.T)/N
 assert np.isfinite(G).all() and np.array_equal(G,G.T) and np.all(np.abs(G.diagonal()-1)<float(2*gamma(N+8)))
 e,t,q,u,delta,_=cert(G,gamma(N+8)+TINY,coefficient(k),r)
 assert e>F(1,1600*(1<<(k-1))) and q>F(1,1600)
 return r,k,ex,e,t,q,u,delta
def directM(m,G,odd):
 # Independent full Walsh-matrix conjugation (small controls only).
 N=1<<m
 s=np.array([(-1)**sum((x&b)==b for b in G) for x in range(N)],dtype=np.float64)
 if not odd:return np.diag(s)
 W=np.array([[(-1)**(x&y).bit_count() for y in range(N)] for x in range(N)],dtype=np.float64)
 return (W@(s[:,None]*W))/N
def check():
 rng=Random(6118033);count=0
 for n in (3,6):
  for k in (2,4,6):
   for _ in range(8):
    M=[]
    for color in range(3):
     P=rng.sample(range(n),n);M.append(tuple(tuple(P[i:i+3]) for i in range(0,n,3)))
    t=n//2; C=coefficient(k)
    B,_=histories(n,M,k);n_env=B.shape[1]
    A=B.T@C # in last target X eigenbasis
    E=masks(n,M)[(k-1)%3][1]
    A=directM(n-1,E,True)@A
    X=np.arange(1<<n);Y=(X&((1<<t)-1))|((X>>(t+1))<<t);T=np.where(X&(1<<t),-1,1)
    trial=A[Y,0]+T*A[Y,1]
    ans=np.ones(1<<n)
    for j in range(k):
     GM=tuple(sum(1<<w for w in g) for g in M[j%3]);ans=directM(n,GM,j&1)@ans
    assert np.array_equal(ans,trial)
    # For nonzero loss in controls compare the interval to independent QR
    # on the uncompressed environment column vectors.
    G=(B@B.T)/n_env
    ev=np.linalg.eigvalsh(G);rho=1
    if ev[-2]>1e-8 and ev[-1]<len(G)-1e-8:
     e,s,q,u,_,V=cert(G,gamma(n_env+8)+TINY,C,rho)
     J=np.linalg.qr(B.T@V)[0]
     A=B.T@C;rest=A-J@(J.T@A)
     q2=float(np.sum(rest*rest)/n_env)
     assert float(q)-2e-14<=q2<=float(u)+2e-14
     assert float(e)-2e-14<=sum(ev[:-rho])/len(G)<=float(s)+2e-14
    count+=1
 return count
def bench(n,d,reps=7):
 # Full baseline imported only for this optional cost comparison.
 from verify_factor_alternating_fourier_frame import run as full
 T=[[],[]]
 for i in range(reps):
  for j in (i%2,1-i%2):
   a=perf_counter();M=matchings(n)
   if j==0: _,cert0,*_=full(n,M,d,True);assert cert0<F(1,20)
   else: B=audit(n,d,M)
   T[j].append(1000*(perf_counter()-a))
 return [median(t) for t in T],[(min(t),max(t)) for t in T]
def report(n,d,M):
 r,k,ex,e,t,q,u,delta=audit(n,d,M)
 return dict(rank=r,cut=k,exponent=ex,universal_tail=(float(e),float(t)),
             actual_loss=(float(q),float(u)),certificate_radius_upper=2*sqrt(float(u)),
             eigen_error=float(delta))
if __name__=='__main__':
 assert __debug__ and sys.argv[1:] in ([],['--test'],['--benchmark'])
 if sys.argv[1:]==['--test']:print('Independent exact Walsh-matrix controls:',check(),flush=True)
 for n,d in ((15,16),(18,10)):
  print(n,d,report(n,d,matchings(n)),flush=True)
  if sys.argv[1:]==['--benchmark']:print('Cold paired full/screen ms:',bench(n,d),flush=True)
