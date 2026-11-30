"""Bounded test of gate-table monomial transport on a long mirrored echo defect."""
import numpy as np
from fractions import Fraction as F
from time import perf_counter,process_time
from statistics import median
from math import isqrt
import sys
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_paired_echo_leakage import LABELS,mirror_witness
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import gamma

if not __debug__:raise RuntimeError('ordinary Python mode required')
P=65521
assert all(P%q for q in range(2,isqrt(P)+1))

def shape(M,d):
    assert d%2==0
    # The tail is injected immediately after the first reflected bank.
    bank=lambda j:tuple(sorted(tuple(sorted(g)) for g in M[j%len(M)]))
    Js=list(range(2,d,2));fixed=None
    for i,a in enumerate(Js):
        for b in Js[i+1:]:
            if max(len(set(u)&set(v)) for u in bank(a) for v in bank(b))<=1:
                fixed=(a,b);break
        if fixed is not None:break
    enclosed={bank(z) for z in range(Js[0]+1,Js[-1],2)}
    outside={bank(z) for z in (1,d-1)}
    return fixed,len(enclosed),outside.issubset(enclosed)

def source(n,M):
    # Select the strongest mirrored leak within the first bank by
    # exact gate-table generating functions, not by the output bias.
    t=n//2;_,w=LABELS(n);step,p=mirror_witness(n,M,w)
    assert step==len(M[0])-1
    last=sum(1<<i for i in M[0][step])
    X=np.arange(1<<n,dtype=np.int32);non=(1<<n)-1-(1<<t)
    v=np.ones(len(X),dtype=np.int64)
    for g in M[0]:
        a=X&sum(1<<j for j in g)
        v*=np.where(a==0,3,2*(np.bitwise_count(a)&1).astype(np.int64)-1)
    keep=(np.bitwise_count(X&non)>w)&(np.bitwise_count(X&non&~last)<=w)
    v*=keep
    h=2*len(M[0])
    assert F(int(v@v),1<<(2*h))==p
    return X,v,h,p

def long_pair(n,M,d,prime=None):
    X,T,h,p=source(n,M)
    if prime:T%=prime
    else:T=T.astype(np.float64)*2.0**(-h)
    order=list(range(n-1,-1,-1));cache={};count=0
    for j in range(1,d-1):
        G=M[j%len(M)]
        if j&1:
            key=(tuple(order),j%len(M))
            if key not in cache:
                z={q:n-1-i for i,q in enumerate(order)}
                Q=phase(X,[tuple(z[q] for q in g) for g in G])
                cache[key]=Q.astype(np.int64) if prime else Q
            T*=cache[key]
            if prime:T%=prime
        else:
            dest=[v for g in G for v in g]
            if dest!=order:
                T=np.ascontiguousarray(T.reshape((2,)*n).transpose([order.index(w) for w in dest]).reshape(-1))
                order=dest
            for k in range(len(G)):
                A=T.reshape(-1,8,1<<(n-3-3*k));Vs=[A[:,i,:] for i in range(8)]
                z=Vs[0].copy()
                for i,u in enumerate(Vs[1:],1):
                    if i.bit_count()&1:z-=u
                    else:z+=u
                if prime:z=(z*pow(4,-1,prime))%prime
                else:z*=.25
                for i,u in enumerate(Vs):
                    if i.bit_count()&1:u+=z
                    else:u-=z
                    if prime:u%=prime
                count+=1
    # The final bank is diagonal in the X gauge; all gates except the
    # one containing t cancel out of D X_t D.
    t=n//2;u,v=[j for j in next(g for g in M[(d-1)%len(M)] if t in g) if j!=t]
    t,u,v=(1<<(n-1-order.index(q)) for q in (t,u,v))
    I=X[(X&t)==0]
    sign=np.where((I&(u|v))==(u|v),-1,1)
    raw=(T[I]*sign)@T[I^t]
    if prime:
        assert len(I)*(prime-1)**2<1<<63
        return (2*int(raw)*pow(1<<(2*h),-1,prime))%prime
    g=gamma(32*count+4)
    e=p*(g*(2+g)+gamma(2*(1<<n)+8)*(1+g)**2)
    return 2*float(raw),e,p

def small():
    H=np.array([[(-1)**((x&y).bit_count()&1) for x in range(8)] for y in range(8)],dtype=np.int64)
    D=np.array([1,1,1,1,1,1,1,-1],dtype=np.int64)
    v=np.array([(-1)**i.bit_count() for i in range(8)],dtype=np.int64)
    assert np.array_equal((H@(D[:,None]*H))//2,4*np.eye(8,dtype=np.int64)-v[:,None]*v[None,:])
    G=[tuple(3*i+j for j in range(3)) for i in range(3)]
    J=[tuple(3*i+j for i in range(3)) for j in range(3)]
    r=lambda x,B:sum(any((x>>j)&1 for j in g) for g in B)
    assert all((r(x,G)==r(x,J)==1)==(x.bit_count()==1) for x in range(1,1<<9))
    # Independently propagate an actual tail in the global Walsh
    # representation, including the final bank rather than folding it.
    n=9;N=1<<n;p=P;X=np.arange(N,dtype=np.int32)
    M=[[(3,4,5),(0,1,2),(6,7,8)],J,[(0,4,8),(1,5,6),(2,3,7)]]
    B=np.array([[(-1)**((i&j).bit_count()&1) for i in range(N)] for j in range(N)],dtype=np.int64)
    C,_=LABELS(n);R=np.zeros(N,dtype=bool);R[C]=True
    w=np.zeros(N,dtype=np.int64);w[0]=1
    def on(T,g):
        D=phase(X,g).astype(np.int64)
        return (B@(D*(B@T))*pow(N,-1,p))%p
    for i,g in enumerate(M[0]):
        w=on(w,[g])
        w*=R if i+1<len(M[0]) else ~R
    for d in (4,6,8):
        r=w.copy()
        for j in range(1,d):
            if j&1:r=(r*phase(X,M[j%3]).astype(np.int64))%p
            else:r=on(r,M[j%3])
        y=int(r@r[X^(1<<(n//2))])%p
        assert long_pair(n,M,d,p)==y
        a,e,l=long_pair(n,M,d)
        q=F(a);assert (q.numerator*pow(q.denominator,-1,p))%p==y
    return (64,511,3)

def bench(n,d):
    M=matchings(n)
    structure=shape(M,d);assert structure[0] and structure[1]==3 and structure[2]
    t=perf_counter();mod=long_pair(n,M,d,P);dt=perf_counter()-t;assert mod
    ts=[[],[]];cs=[[],[]];truth=refexact(n)
    for i in range(9):
        for j in (i&1,(i&1)^1):
            w=perf_counter();u=process_time();M=matchings(n)
            if j:out=long_pair(n,M,d)
            else:a,e,*_=fast(n,M,d,True)
            ts[j].append(perf_counter()-w);cs[j].append(process_time()-u)
            if not j:assert abs(F(a)-truth)<=e
    a,e,m=out
    print(n,d,'transport structure',structure,'long mirror value',a,'FP error',float(e),'prior Cauchy',m,
          'nonzero residue',mod,'extra modular diagnostic ms',1000*dt,flush=True)
    print('complete frame vs one mirror wall ms',[1000*median(u) for u in ts],
          'CPU ms',[1000*median(u) for u in cs],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('integer local identity / common hypercube checks',small(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)
