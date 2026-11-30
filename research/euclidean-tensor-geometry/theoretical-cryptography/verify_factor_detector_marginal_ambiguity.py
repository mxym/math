"""Physical two-marginal ambiguity on the fixed seven-wire detector cones."""
import numpy as np
from fractions import Fraction as F
from itertools import combinations
from statistics import median
import sys
from time import perf_counter, process_time
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import plan_cut,gamma
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError('ordinary Python mode required')
N0=128
Q0=1<<40
STEADY=F(1,1<<18)

def density(n,M,d):
 X=np.arange(1<<n,dtype=np.int32);T=np.ones(len(X))
 order=list(range(n-1,-1,-1));cache={}
 for j in range(d-2):
  G=M[j%len(M)]
  if j&1:
   D=[w for g in G for w in g]
   if D!=order:
    T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in D]).reshape(-1))
    order=D
   for k in range(len(G)):
    A=T.reshape(-1,8,1<<(n-3-3*k));V=[A[:,i,:] for i in range(8)]
    r=V[0].copy()
    for i,v in enumerate(V[1:],1):
     if i.bit_count()&1:r-=v
     else:r+=v
    r*=.25
    for i,v in enumerate(V):
     if i.bit_count()&1:v+=r
     else:v-=r
  else:
   key=(tuple(order),j%len(M))
   if key not in cache:
    z={w:n-1-i for i,w in enumerate(order)}
    cache[key]=phase(X,[tuple(z[w] for w in g) for g in G])
   T*=cache[key]
 t,g,h=plan_cut(n,M,d);active=(t,)+g+h
 r=active+tuple(w for w in order if w not in active)
 V=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in r]).reshape(128,-1))
 for q in (5,2): # local Hadamards on u and v
  F=V.reshape(-1,2,(1<<q)*V.shape[1])
  a,b=F[:,0,:].copy(),F[:,1,:].copy()
  F[:,0,:]=a+b;F[:,1,:]=a-b
 R=(V@V.T)*2.0**(-n-2)
 R=.5*(R+R.T)
 g=gamma(32*((d-2)//2)*(n//3)+8)
 e=g*(2+g)+gamma((1<<(n-7))+8)*(1+g)**2
 return R,e
def obs():
 X=np.arange(128,dtype=np.int32)
 t,u,a,b,v,c,d=[((X>>j)&1).astype(np.int32) for j in reversed(range(7))]
 A=1-2*(u^(a&b));B=1-2*(v^(c&d));Z=1-2*t
 O=Z*(1+A+B-A*B)//2
 L=Z*(.5+.25*(1-2*u)+.25*(1-2*v))
 Q=O-L
 assert np.max(np.abs(Q))==2 and sum(Q*O)/128==.625
 return O,Q

def perturb(R,O):
 N=len(R);X=np.arange(N,dtype=np.int32)
 L=np.linalg.cholesky(R);Ps=[];G=[]
 for a in range(N):
  for b in range(N):
   if (a|b).bit_count()>2 or (a&b).bit_count()%2:continue
   s=1-2*(np.bitwise_count((X&b))&1).astype(np.int32)
   p=X^a
   Ps.append((p,s))
   V=L.T@(s[:,None]*L[p])
   G.append(V.ravel())
 Q=L.T@(O[:,None]*L)
 S=np.array(G)
 c=np.linalg.solve(S@S.T,S@Q.ravel())
 B=(Q.ravel()-c@S).reshape(N,N);B=(B+B.T)*.5
 norm=max(np.abs(np.linalg.eigvalsh(B)))
 V=L@B@L.T*(.85/norm);V=(V+V.T)*.5
 m=np.rint(V*(1<<40)).astype(np.int64);D=m*N
 for q,s in Ps:
  k=int(m[q,X]@s);D[q,X]-=s*k
 assert np.max(np.abs(D))<1<<53
 delta=D.astype(np.float64)/(N*(1<<40))
 assert np.array_equal(D,D.T)
 return D


def test_partial_traces(J):
 Z=J.reshape((2,)*14)
 for i,j in combinations(range(7),2):
  u=[i,j]+[x for x in range(7) if x not in (i,j)]
  r=Z.transpose(u+[7+w for w in u]).reshape(4,32,4,32)
  assert not np.any(np.trace(r,axis1=1,axis2=3))

def certify(R,e,J,O):
 assert R.shape==J.shape==(N0,N0)
 assert np.max(np.abs(J))<1<<53
 # Validation uses the exact integer numerator, not the approximate
 # optimization's Gram system or its unconstrained low moments.
 test_partial_traces(J)
 D=J.astype(np.float64)/(N0*Q0)
 assert np.max(np.abs(R))<=1 and np.max(np.abs(D))<=1
 lb=[]
 for s in (-1,1):
  W=R+s*D
  W.flat[::N0+1]-=float(STEADY)
  L=np.linalg.cholesky(W)
  assert np.max(np.abs(L))<=1
  r=F(float(np.max(np.abs(W-L@L.T))))
  # The maximum entry residual gives a D-times bound in operator norm.
  # Allow for forming W, the checked product and the final subtraction.
  c=N0*(r+10*(N0+1)*gamma(2*N0+8))+F(1,1<<900)
  v=STEADY-c-e
  assert v>0
  lb.append(v)
 gap=F(2*abs(int(np.diag(J)@O)),N0*Q0)
 return gap,min(lb)

def check_local():
 # Verify the exact detector table independently with full modular
 # local matrices, including both banks and the local basis rotation.
 p=65521;I=np.arange(N0,dtype=np.int64)
 def H(S):
  S=sum(1<<x for x in S)
  return np.array([[0 if (i^j)&~S else (-1)**((i&j&S).bit_count()%2) for i in range(N0)]for j in range(N0)],dtype=np.int64)
 def mask(S):return sum(1<<x for x in S)
 def D(S):
  u=mask(S)
  return np.where((I&u)==u,-1,1)
 X=H([6,5,2]);r=(X@(D([6,5,2])[:,None]*X)*pow(8,-1,p))%p
 Z=D([6]);W=D([5,4,3])*D([2,1,0])
 Y=(((r.T@(Z[:,None]*r))%p)*W[None,:]*W[:,None])%p
 B=H([5,2]);T=(((B@Y)%p)@B)*pow(4,-1,p)%p
 O,_=obs()
 assert np.array_equal(T,np.diag(O)%p)
 return len(O)

def witness(n,M,d):
 R,e=density(n,M,d)
 O,_=obs()
 J=perturb(R,O)
 g,l=certify(R,e,J,O)
 assert g>F(1,10)
 # Diagnostic scalar from the 7-wire density. It is not an argument
 # to the ambiguity verifier or to the floating witness search.
 return g,l,float(np.diag(R)@O),N0*e+gamma(2*N0+3)*2

def bench(n,d):
 A=[[],[]];B=[[],[]];y=refexact(n)
 for k in range(7):
  for j in (k%2,1-k%2):
   t=perf_counter();s=process_time();M=matchings(n)
   if j:r=witness(n,M,d)
   else:v,e,*_=fast(n,M,d,True)
   A[j].append(perf_counter()-t);B[j].append(process_time()-s)
   if j:assert abs(F(r[2])-y)<=r[3]
   else:assert abs(F(v)-y)<=e
 g,l,*_=r
 print(n,d,'exact PSD ambiguity gap',g,float(g),'certified PSD slack',float(l),flush=True)
 print('complete frame vs ambiguity construction wall ms',[1000*median(t) for t in A],
       'CPU ms',[1000*median(t) for t in B],flush=True)

if __name__=='__main__':
 assert sys.argv[1:] in ([],['--test'])
 if sys.argv[1:]:print('independent exact detector table check',check_local(),flush=True)
 for n,d in ((15,16),(18,10)):bench(n,d)
