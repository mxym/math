
"""Pointwise physical readout bracket on one gate-defined X sector flag."""
from fractions import Fraction as F
from math import isqrt
from random import Random
from statistics import median
from time import perf_counter
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_two_bank_readout_cone import plan_cut


def plan(n,M,d):
    assert d>=4 and d%2==0
    t,g,h=plan_cut(n,M,d)
    Z={t,*g[1:],*h[1:]}
    R=[x for x in M[(d-3)%len(M)] if Z.intersection(x)]
    active=set((t,)+g+h).union(*R)
    D=M[(d-4)%len(M)]
    w=min(v for q in D if active.intersection(q) for v in q if v not in active)
    C=next(q for q in D if w in q)
    return t,g,h,R,tuple(sorted(active)),w,C,tuple(q for q in D if q!=C)


def reflection(A, bits):
    # Zero-copy fibres in the given leading-batch tensor layout.
    n=A.ndim-1;r=len(bits); cells=[]
    for s in range(1<<r):
        v=[slice(None)]*(n+1)
        for j,b in enumerate(bits):v[1+b]=(s>>j)&1
        cells.append(A[tuple(v)])
    q=cells[0].copy()
    for s,v in enumerate(cells[1:],1):
        if s.bit_count()&1:q-=v
        else:q+=v
    q*=2.0**(1-r)
    for s,v in enumerate(cells):
        if s.bit_count()&1:v+=q
        else:v-=q


def prefix(n,M,d,extra):
    X=np.arange(1<<n,dtype=np.int32);T=np.ones(len(X))
    order=list(range(n-1,-1,-1));cache={};count=0
    for j in range(d-4):
        G=M[j%len(M)]
        if j&1:
            D=[w for g in G for w in g]
            if D!=order:
                T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in D]).reshape(-1))
                order=D
            Y=T.reshape((1,)+(2,)*n)
            for k in range(len(G)):
                reflection(Y,(3*k,3*k+1,3*k+2));count+=1
        else:
            key=(tuple(order),j%len(M))
            if key not in cache:
                z={w:n-1-k for k,w in enumerate(order)}
                cache[key]=phase(X,tuple(tuple(z[w] for w in g) for g in G))
            T*=cache[key]
    z={w:n-1-k for k,w in enumerate(order)}
    if extra:T*=phase(X,tuple(tuple(z[w] for w in g) for g in extra))
    return T.reshape((2,)*n),order,count


def apply_M(A,order,t,g,h,R):
    # True last-three-bank Heisenberg observable, independent of w.
    n=len(order);Y=A.reshape((len(A),)+(2,)*n)
    G=[tuple(order.index(w) for w in q) for q in R]
    for b in G:reflection(Y,b)
    z={w:n-1-k for k,w in enumerate(order)}
    X=np.arange(1<<n,dtype=np.int32)
    P=phase(X,(tuple(z[w] for w in g),tuple(z[w] for w in h)))
    A*=P
    reflection(Y,(order.index(g[0]),order.index(h[0])))
    A[:,(X&(1<<z[t]))!=0]*=-1
    A*=P
    for b in reversed(G):reflection(Y,b)
    return 2*len(G)+1


def pinched(T,order,t,g,h,R,C):
    # T has rows for w=0 and w=1 in the computational frame.
    # Within each row compute only the diagonal C-eigenvalue blocks.
    sides=tuple(w for w in C if w in order)
    assert len(sides)==2
    masks=sum(1<<(len(order)-1-order.index(w)) for w in sides)
    idx=(np.arange(T.shape[1],dtype=np.int32)&masks)==masks
    V=np.zeros((4,T.shape[1]),dtype=np.float64)
    V[:2,~idx]=T[:,~idx]; V[2:,idx]=T[:,idx]
    count=apply_M(V,order,t,g,h,R)
    A=np.empty_like(T)
    A[:,~idx]=V[:2,~idx]; A[:,idx]=V[2:,idx]
    return A,count


def gamma(m):
    u=F(1,1<<53);return m*u/(1-m*u)


def sqrtup(a,bits=42):
    v=(a.numerator*(1<<(2*bits))+a.denominator-1)//a.denominator
    r=isqrt(v)
    return F(r+(r*r<v),1<<bits)


def bracket(n,M,d):
    t,g,h,R,active,w,C,extra=plan(n,M,d)
    assert w not in active and len(R)==3
    T,order,k=prefix(n,M,d,extra)
    T=np.ascontiguousarray(np.moveaxis(T,order.index(w),0)).reshape(2,-1)
    order=[v for v in order if v!=w]
    AT,l=pinched(T,order,t,g,h,R,C)
    Z=T.reshape(-1);Y=AT.reshape(-1);N=1<<n
    center=F(float(Z@Y))/N
    s=F(float(Y@Y))/N
    p=gamma(32*k+8);a=gamma(32*(k+l)+8);gdot=gamma(N+8)
    e=p+a+p*a+gdot*(1+p)*(1+a)
    q=a*(2+a)+gdot*(1+a)**2
    eta_lo=max(F(0),1-s-q);eta_hi=min(F(1),1-s+q)
    assert 0<=eta_lo<=eta_hi<=1
    r=sqrtup(eta_hi)
    interval=(max(F(-1),center-e-r),min(F(1),center+e+r))
    return w,C,len(active),center,e,eta_lo,eta_hi,r,interval


def control(n,d):
    # Orthogonal suffix adjoints via full Walsh butterfly modulo a prime.
    # Only on the gate-defined active subset, never full frozen input.
    p=65521
    M=matchings(n);t,g,h,R,active,w,C,extra=plan(n,M,d)
    order=sorted(set(active).union(C)-{w});m=len(order);N=1<<m
    bit={v:1<<(m-1-i) for i,v in enumerate(order)}
    X=np.arange(N,dtype=np.int64)
    DM=[]
    for j in range(d-3,d):
        G=[q for q in M[j%len(M)] if set(q).issubset(bit)]
        # Inactive disjoint last-bank gates can be omitted, but earlier
        # ones which meet an active rotated factor must all be present.
        DM.append(phase(X,tuple(tuple(bit[v].bit_length()-1 for v in q) for q in G)).astype(np.int64))
    def H(a):
        a=a.copy()
        for j in range(m):
            b=a.reshape(-1,2,1<<j)
            x,y=b[:,0,:].copy(),b[:,1,:].copy()
            b[:,0,:]=(x+y)%p;b[:,1,:]=(x-y)%p
        return a
    def U(a,j):
        if j==1:return a*DM[j]%p
        return H(DM[j]*H(a)%p)*pow(N,-1,p)%p
    def adj(a):
        for j in (0,1,2):a=U(a,j)
        a=np.where(X&bit[t],-a,a)%p
        for j in (2,1,0):a=U(a,j)
        return a
    c=sum(bit[v] for v in C if v!=w)
    sign=np.where((X&c)==c,-1,1)
    Rng=Random(1699667)
    for _ in range(12):
        B=np.array([[Rng.randint(-17,17) for _ in X] for _ in range(2)],dtype=np.int64)
        A,k=pinched(B.astype(np.float64),order,t,g,h,R,C)
        exact=np.array([(adj(b)+sign*adj(sign*b))*pow(2,-1,p)%p for b in B])
        den=1<<(2*k)
        assert np.array_equal(A*den,np.rint(A*den))
        assert np.array_equal((np.rint(A*den).astype(np.int64)*pow(den,-1,p))%p,exact)
    return 12


def bench(n,d,reps=7):
    from verify_factor_alternating_fourier_frame import run as full
    T=[[],[]]
    for i in range(reps):
        for mode in (i%2,1-i%2):
            start=perf_counter();M=matchings(n)
            if mode:bracket(n,M,d)
            else:
                _,e,*_=full(n,M,d,True);assert e<F(1,20)
            T[mode].append(1000*(perf_counter()-start))
    return tuple((round(median(s),3),round(min(s),3),round(max(s),3)) for s in T)


if __name__=="__main__":
    assert __debug__ and sys.argv[1:] in ([],["--test"],["--benchmark"])
    for n,d in ((15,16),(18,10)):
        w,C,A,center,e,lo,hi,r,I=bracket(n,matchings(n),d)
        if sys.argv[1:]==["--test"]:
            print("Independent exact active-subspace input checks:",control(n,d))
        print(n,d,dict(w=w,C=C,active=A,center=float(center),center_error=float(e),
                       squared_offdiag_interval=(float(lo),float(hi)),radius=float(r),
                       interval=tuple(map(float,I)),accept=I[1]-I[0]<=F(1,10)),flush=True)
        if sys.argv[1:]==["--benchmark"]:
            print("Alternating frame / bracket, cold millis (med/min/max)",bench(n,d),flush=True)
