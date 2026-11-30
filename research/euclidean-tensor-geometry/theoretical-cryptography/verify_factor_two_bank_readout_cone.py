"""Compress the last two Walsh banks into the exact observable cone."""
import numpy as np
from fractions import Fraction as F
from random import Random
from time import perf_counter
from statistics import median
import sys
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_packed_readout import fwht_inplace
from verify_factor_paired_suffix_sectors import refexact
if not __debug__: raise RuntimeError("Use ordinary Python mode.")

def bit_walsh(A,j):
    V=A.reshape(-1,2,1<<j);u=V[:,0,:].copy();v=V[:,1,:]
    np.add(u,v,out=V[:,0,:]);np.subtract(u,v,out=v)

def plan_cut(n,M,d):
    o=n//2
    A=M[(d-1)%len(M)]
    C=M[(d-2)%len(M)]
    _,u,v=sorted(next(g for g in A if o in g),key=lambda x:x!=o)
    U=tuple(x for x in next(g for g in C if u in g) if x!=u)
    V=tuple(x for x in next(g for g in C if v in g) if x!=v)
    assert len({o,u,v,*U,*V})==7
    return o,(u,*U),(v,*V)

def halfdot(A,t):
    # Symmetric XOR uses each pair exactly once, then multiply its norm.
    c=A.reshape(-1,2,1<<t)
    return 2*float(c[:,0,:].ravel()@c[:,1,:].ravel())

def masked_halfdot(A,X,t,q,r):
    u,a,b=q;v,c,d=r
    bit=lambda j:((X>>j)&1)
    P=(bit(t)==0)&(bit(u)==(1^(bit(a)&bit(b))))&(bit(v)==(1^(bit(c)&bit(d))))
    I=X[P]
    assert len(I)==len(A)//8
    return 2*float(A[I]@A[I^(1<<t)])


def pruned_quartet(V):
    # V's last axis is indexed by (u,a,b), u the high bit.
    a,b,c,d,e,f,g,h=(V[...,i] for i in range(8))
    p=e+f;q=g+h;r=e-f;s=g-h
    # For u=0 keep only transformed ab=11. For u=1 keep 00,01,10.
    return np.stack(((a-b)-(c-d),p+q,r+s,p-q),axis=-1)

def projected_local_pair(A,n,t,q,r):
    active=[t,*r,*q]
    order=[j for j in range(n) if j not in active]+active
    W=A.reshape((2,)*n).transpose([n-1-j for j in order]).reshape(-1,2,8,8)
    V=pruned_quartet(pruned_quartet(W).swapaxes(-1,-2))
    return 2*float(V[:,0].ravel()@V[:,1].ravel())

def gamma(k):
    x=F(k,1<<53)
    return x/(1-x)

def error(n,d):
    # Unit-norm vector error from scalar rounding in (scaled) butterflies.
    N=1<<n
    g=gamma((d-3)*n+4)
    # Error of each physical expectation relative to its exact vector:
    # one redirection/normalized dot, projection contraction, and a
    # shape-independent worst sequential dot-product bound.
    e=g*(2+g)+gamma(2*N+2)*(1+g)**2
    # Bias = base - 2*projected; all normalizers are binary powers.
    return 3*e+F(1,1<<53)*(3+3*e)

def local(n,M,d,use_pruned=False):
    X=np.arange(1<<n,dtype=np.int32);sgn=[phase(X,b) for b in M]
    t,q,r=plan_cut(n,M,d);A=np.ones(len(X))
    for i in range(d-2):
        A*=sgn[i%len(M)]
        if i<d-3:fwht_inplace(A,n)
    ba=halfdot(A,t)
    if use_pruned:
        co=projected_local_pair(A,n,t,q,r)
    else:
        for j in sorted((*q[1:],*r[1:])):bit_walsh(A,j)
        co=masked_halfdot(A,X,t,q,r)
    beta=(ba-co/8)*2.0**(-(d-2)*n)
    return beta,error(n,d)

def baseline(n,M,d):
    X=np.arange(1<<n,dtype=np.int32);sgn=[phase(X,b) for b in M]
    A=np.ones(len(X))
    for i in range(d):
        A*=sgn[i%len(M)]
        if i+1<d:fwht_inplace(A,n)
    return halfdot(A,n//2)*2.0**(-d*n)

def self_test():
    rng=Random(295002);n=9;k=0
    for _ in range(300):
        M=[]
        for i in range(3):
            z=rng.sample(range(n),n)
            M.append([tuple(z[j:j+3]) for j in range(0,n,3)])
        d=rng.randrange(3,10)
        try:plan_cut(n,M,d)
        except AssertionError:continue
        a,e=local(n,M,d);b=baseline(n,M,d)
        assert abs(F(a)-F(b))<=2*e
        c,f=local(n,M,d,True)
        assert abs(F(c)-F(b))<=2*f
        k+=1
        if k==100:break
    assert k>=60
    return k


def bench(n,d):
    res=[[],[],[]]
    for i in range(15):
        for j in [(rq+i)%3 for rq in range(3)]:
            t=perf_counter();M=matchings(n)
            if j<=1:beta,e=local(n,M,d,j==1)
            else:beta=baseline(n,M,d)
            res[j].append(perf_counter()-t)
            assert abs(F(beta)-refexact(n))<F(1,10**10)
    M=matchings(n);a,e=local(n,M,d)
    print(n,d,'plan',plan_cut(n,M,d),'raw bias',a,'roundoff certificate',float(e),
          'measured dense local / pruned local / matched vector median ms',[round(1000*median(x),3) for x in res],
          'trimmed ranges',[(round(sorted(x)[3]*1000,3),round(sorted(x)[-4]*1000,3)) for x in res],flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:print('independent small terminal comparisons',self_test())
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:
            a,e=local(n,matchings(n),d,True);print(n,d,'certified physical bias',a,'error at most',F((e*10**15).__ceil__(),10**15))
