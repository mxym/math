"""Exact bounded two-inverse decoder for the frozen three logical readout flags."""
import sys
import numpy as np
from random import Random
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_two_bank_readout_cone import plan_cut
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


def inputs(n,M,d):
 t,g,h=plan_cut(n,M,d)
 allg=M[(d-3)%len(M)]
 V={t,*g[1:],*h[1:]}
 core=[q for q in allg if V.intersection(q)]
 flags=[(np.array([(1<<t)<<n],dtype=np.int64),np.array([2],dtype=np.int64))]
 for G in (g,h):
  u,a,b=G
  flags.append((np.array([(1<<u)|(x<<n) for x in (0,1<<a,1<<b,(1<<a)|(1<<b))],dtype=np.int64),np.array([1,1,1,-1],dtype=np.int64)))
 return core,flags,(t,g,h)
def cert(n,M,d):
 core,f,_=inputs(n,M,d)
 rr=[]
 for S in range(1<<len(core)):
  W=[]
  for R,A in f:
   for j,G in enumerate(core):
    if not (S>>j)&1:R,A=update(R,A,n,d-3,G)
   W+=list(map(int,R))
  L=1<<n;mask=L-1
  bad=next(((a,b) for a in W for b in W if ((((a>>n)&(b&mask))^((b>>n)&(a&mask))).bit_count()&1)),None)
  rr.append((S,bad,len(set(W))))
 return core,rr

from statistics import median
from time import perf_counter,process_time
from fractions import Fraction as F
from verify_factor_nonflat_matching_gram import phase
from verify_factor_two_bank_readout_cone import gamma
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact
def prefix(n,M,d):
 X=np.arange(1<<n,dtype=np.int32);T=np.ones(len(X))
 order=list(range(n-1,-1,-1));cache={}
 for j in range(d-3):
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
 return T,order

def plan_by_support(n,M,d):
 core,rr=cert(n,M,d)
 mask,bad,ct=min((a for a in rr if a[1] is None),key=lambda a:(a[0].bit_count(),a[0]))
 core,fs,(t,g,h)=inputs(n,M,d);V=[];xs=0;zs=0
 for R,A in fs:
  den=2
  for j,G in enumerate(core):
   if not (mask>>j)&1:R,A=update(R,A,n,d-3,G);den*=2
  for s,z in zip(map(int,R),map(int,A)):
   xs|=s&((1<<n)-1);zs|=s>>n
  V.append((R,A,den))
 assert xs&zs==0
 active=(t,)+g+h
 base=(g[0],h[0]);extras=[j for j in range(n) if xs>>j&1 and j not in base]
 assert (1<<base[0])|(1<<base[1])|(1<<extras[0])|(1<<extras[1])==xs
 assert len(extras)==2 and not set(active).intersection(extras)
 front=active+tuple(extras)
 order=front+tuple(j for j in range(n-1,-1,-1)if j not in front)
 T=np.array([sum((1<<w) for i,w in enumerate(front) if k>>(8-i)&1) for k in range(512)],dtype=np.int64)
 labels=np.zeros(len(T),dtype=np.int32)
 for i,(R,A,den) in enumerate(V):
  v=np.zeros(len(T),dtype=np.int64)
  for s,z in zip(map(int,R),map(int,A)):
   v+=z*(1-2*(np.bitwise_count(T&((s&((1<<n)-1))|(s>>n)))&1).astype(np.int64))
  assert np.all(np.abs(v)==den)
  labels|=(v<0).astype(np.int32)<<i
 B=labels.reshape(128,4)
 assert np.array_equal(B[:,0],B[:,1]) and np.array_equal(B[:,0],B[:,2])
 return [g for j,g in enumerate(core) if mask>>j&1],order,base,B[:,0],B[:,3]

def plan(n,M,d):
 # If a retained reflected gate meets just one Z-active wire q, its
 # Heisenberg action on every flag is z_q -> z_q xor (x_p & x_r).
 t,g,h=plan_cut(n,M,d);active=(t,)+g+h
 Z={t,*g[1:],*h[1:]}
 Q=[G for G in M[(d-3)%len(M)] if Z.intersection(G)]
 assert sorted(len(Z.intersection(G)) for G in Q)==[1,2,2]
 skip=next(G for G in Q if len(Z.intersection(G))==1)
 q,=Z.intersection(skip);p,r=sorted(set(skip)-{q})
 assert not set([p,r]).intersection(active)
 front=active+(p,r)
 order=front+tuple(i for i in range(n-1,-1,-1) if i not in front)
 z=np.arange(128,dtype=np.int32)
 T,U,A,B,V,C,D=[(z>>k)&1 for k in range(6,-1,-1)]
 L=T+2*(U^(A&B))+4*(V^(C&D))
 return [G for G in Q if G!=skip],order,(g[0],h[0]),L,L[z^(1<<(6-active.index(q)))]

def run(n,M,d):
 G,order,B,L0,L1=plan(n,M,d)
 T,w=prefix(n,M,d)
 X=T.reshape((2,)*n)
 T=np.ascontiguousarray(X.transpose([w.index(x) for x in order]).reshape(-1))
 V=T.reshape((2,)*n)
 for g in G:
  A=[]
  for k in range(8):
   idx=[slice(None)]*n
   for i,x in enumerate(g):
    z=k>>i&1;idx[order.index(x)]=z
   A.append(V[tuple(idx)])
  q=A[0].copy()
  for j,x in enumerate(A[1:],1):
   if j.bit_count()&1:q-=x
   else:q+=x
  q*=.25
  for j,x in enumerate(A):
   if j.bit_count()&1:x+=q
   else:x-=q
 for a in B:
  U=T.reshape(-1,2,1<<(n-1-order.index(a)))
  x,y=U[:,0,:].copy(),U[:,1,:].copy()
  U[:,0,:]=x+y;U[:,1,:]=x-y
 P=T.reshape(128,4,-1)
 all0=np.einsum('ijk,ijk->i',P,P)
 z=(P[:,0,:]-P[:,1,:])-(P[:,2,:]-P[:,3,:])
 on=.25*np.einsum('ij,ij->i',z,z)
 bins=(np.bincount(L0,weights=all0-on,minlength=8)+np.bincount(L1,weights=on,minlength=8))*2.0**(-n-2)
 B=np.array([(-1 if (x&6)==6 else 1)*(-1 if x&1 else 1)for x in range(8)])
 a=float(bins@B)
 nr=((d-3)//2)*(n//3)+len(G)
 e=gamma(32*nr+8)
 error=e*(2+e)+64*gamma(2*(1<<n)+64)*(1+e)**2
 return a,error,bins

if not __debug__:raise RuntimeError('ordinary Python mode required')

def independent(n,M,d):
 # Generic first checked route applies all three actual reflected gates.
 # Compare it to the two-inverse circuit with full local H on all four
 # X-measured wires on arbitrary active-space inputs, exact modulo p.
 p=65521;inv4=pow(4,-1,p);inv2=pow(2,-1,p)
 G,order,H0,L0,L1=plan(n,M,d);S,flags,abc=inputs(n,M,d)
 X0=order[:9];A=X0+tuple(w for Q in S for w in Q if w not in X0)
 assert len(A)==len(set(A))
 N=len(A);bits={q:N-1-i for i,q in enumerate(A)}
 X=np.arange(1<<N,dtype=np.int32)
 def reflect(T,C):
  A0=T.reshape((2,)*N);V=[]
  for i in range(8):
   a=[slice(None)]*N
   for j,q in enumerate(C):
    z=i>>j&1;v=N-1-bits[q];a[v]=slice(z,z+1)
   V.append(A0[tuple(a)])
  r=V[0].copy()
  for j,u in enumerate(V[1:],1):r=r+(-1)**j.bit_count()*u
  r=r*inv4%p
  for j,u in enumerate(V):u[:]=(u-(-1)**j.bit_count()*r)%p
 def had(T,w):
  B=T.reshape(-1,2,1<<bits[w])
  a,b=B[:,0,:].copy(),B[:,1,:].copy()
  B[:,0,:]=(a+b)%p;B[:,1,:]=(a-b)%p
 T,U,A1,B1,V,C,D=[(X>>bits[w])&1 for w in order[:7]]
 true=T+2*(U^(A1&B1))+4*(V^(C&D))
 fword=X>>(N-7);event=((X>>bits[order[7]])&1)&((X>>bits[order[8]])&1)
 pred=np.where(event,L1[fword],L0[fword])
 K=Random(910264)
 for i in range(8):
  x=np.array([K.randrange(-17,18)%p for _ in X],dtype=np.int64)
  y=x.copy()
  for C in S:reflect(x,C)
  for w in H0:had(x,w)
  a=[int(x[true==j]@x[true==j])*inv4%p for j in range(8)]
  for C in G:reflect(y,C)
  for w in H0+order[7:9]:had(y,w)
  b=[int(y[pred==j]@y[pred==j])*inv4*inv4%p for j in range(8)]
  assert a==b
  # Independently compare the deferred |--> pair calculation to
  # the four-H joint circuit, without a numerical square sum.
  z=np.array([K.randrange(-17,18)%p for _ in X],dtype=np.int64);u=z.copy()
  for w in H0:had(z,w);had(u,w)
  for w in order[7:9]:had(u,w)
  for j in range(8):
   Q=z.reshape(128,4,-1)
   r=(Q[:,0]-Q[:,1]-Q[:,2]+Q[:,3])%p
   on=np.sum(r*r,axis=1)*inv4%p
   off=(np.sum(Q*Q,axis=(1,2))-on)%p
   v=(int(np.sum(off[L0==j]))+int(np.sum(on[L1==j])))*inv4%p
   assert v==int(u[pred==j]@u[pred==j])*inv4*inv4%p
 return 8

def structural(n,d,M):
 C,V=cert(n,M,d)
 R,order,H,L0,L1=plan(n,M,d)
 W,order0,H0,B0,B1=plan_by_support(n,M,d)
 assert R==W and order==order0 and H==H0 and np.array_equal(L0,B0) and np.array_equal(L1,B1)
 assert len(R)==2 and len(C)==3
 print(n,d,'undo masks permitting any Clifford',[i for i,r,k in V if r is None],flush=True)
 return independent(n,M,d)

def bench(n,d):
 M=matchings(n);truth=refexact(n)
 print('all-eight independent exact tests',structural(n,d,M),flush=True)
 ts=[[],[]];cpu=[[],[]]
 for i in range(9):
  for j in (i%2,1-i%2):
   t=perf_counter();u=process_time();M=matchings(n)
   if j:a,e,P=run(n,M,d)
   else:a,e,*_=fast(n,M,d,True)
   ts[j].append(perf_counter()-t);cpu[j].append(process_time()-u)
   assert abs(F(a)-truth)<=e
 a,e,P=run(n,M,d)
 print(n,d,'joint mass',P,'physical normalized bias',a,'L1/bias error certificate',float(e),flush=True)
 print('complete frame vs exact joint decoder wall ms',[1000*median(s) for s in ts],
       'CPU ms',[1000*median(s) for s in cpu],flush=True)
if __name__=='__main__':
 assert not sys.argv[1:]
 for n,d in ((15,16),(18,10)):bench(n,d)
