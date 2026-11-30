"""Exact CRT bias with one byte per live amplitude and no persistent residue histories."""
from fractions import Fraction as F
from math import gcd
from time import perf_counter
from statistics import median
from random import Random
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_alternating_fiber_census import grp
from verify_factor_narrow_dyadic_frame import deposit, run as narrow, px
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

def bases(bound):
    ps=[];M=1
    for p in range(255,1,-2):
        if gcd(M,p)==1:
            M*=p;ps.append(p)
            if M>bound:return ps,M
    raise ValueError('insufficient byte moduli')

def finish(T,n,M,d,p,B):
    t=n//2;a,b=[i for i in next(g for g in M[(d-1)%len(M)] if t in g) if i!=t]
    it,ia,ib=[1<<x for x in (t,a,b)]
    A=0
    if (d-1)&1:
        def ss(x):return int(x@x)
        for I in deposit(n,(t,),B):
            c,s=T[I].astype(np.int64),T[I|it].astype(np.int64)
            A+=ss(c)-ss(s)
        Q=0
        for I in deposit(n,(t,a,b),B):
            def proj(x):return (T[x].astype(np.int64)-T[x|ia])-(T[x|ib].astype(np.int64)-T[x|ia|ib])
            Q+=ss(proj(I))-ss(proj(I|it))
        return ((2*A-Q)*pow(1<<(n+1),-1,p))%p
    for I in deposit(n,(t,),B):
        c,s=T[I].astype(np.int64),T[I|it].astype(np.int64)
        c[(I&(ia|ib))==(ia|ib)]*=-1
        A+=int(c@s)
    return (A*pow(1<<(n-1),-1,p))%p

def one(n,M,d,p,B):
    assert n>=6
    T=np.ones(1<<n,dtype=np.uint8)
    # Four positive and four negative residues per fiber: +/-4*(p-1).
    off=1024
    Q=((np.arange(-off,off,dtype=np.int32)*pow(4,-1,p))%p).astype(np.uint8)
    Mod=(np.arange(-off,off,dtype=np.int32)%p).astype(np.uint8)
    Neg=(-np.arange(p,dtype=np.int16)%p).astype(np.uint8)
    for j in range(d-1):
        G=M[j%len(M)]
        if not j&1:
            V=T.reshape((2,)*n)
            for g in G:
                a=[slice(None)]*n
                for w in g:a[n-1-w]=1
                x=V[tuple(a)];x[:]=Neg[x]
        else:
            for g in G:
                V=grp(T,n,g);z=V[0].astype(np.int16)
                for i,y in enumerate(V[1:],1):
                    if i.bit_count()&1:z-=y
                    else:z+=y
                z+=off
                h=Q[z]
                for i,y in enumerate(V):
                    np.copyto(z,y)
                    if i.bit_count()&1:z+=h
                    else:z-=h
                    z+=off
                    y[:]=Mod[z]
    return finish(T,n,M,d,p,B)

def solve(n,M,d,B=None):
    assert n in (6,9,12,15,18) and 2<=d<=20
    B=B if B is not None else (128 if n<=15 else 512)
    assert all(len(g)==3 for m in M for g in m)
    assert all(sorted(x for g in m for x in g)==list(range(n)) for m in M)
    R=sum(len(M[j%len(M)]) for j in range(1,d-1,2))
    # The compiled-pair identity proves that if a first odd bank is
    # present its *entire* output fits denominator 2^(n/3), without
    # running the wider solver. Later reflections can add two bits each.
    h=2*R-(n//3 if R else 0)
    D=1<<(n+2*h+1)
    ps,N=bases(2*D);z=0
    for p in ps:
        v=one(n,M,d,p,B)*(D%p)%p
        q=N//p;z=(z+v*q*pow(q,-1,p))%N
    if 2*z>N:z-=N
    assert -D<=z<=D
    return F(z,D),len(ps),D.bit_length()-1

def self_test():
    r=Random(99129);n=6
    for _ in range(40):
        M=[]
        for j in range(3):
            z=r.sample(range(n),n);M.append([tuple(z[i:i+3]) for i in range(0,n,3)])
        d=r.randrange(2,13)
        assert solve(n,M,d,16)[0]==narrow(n,M,d)[0]
    return 40

def bench(n,d):
    fs=[lambda:solve(n,matchings(n),d),lambda:narrow(n,matchings(n),d)]
    T=[[],[]]
    for i in range(7):
        for j in (i%2,1-i%2):
            t=perf_counter();v=fs[j]();T[j].append(perf_counter()-t)
            assert v[0]==refexact(n)
    P=[px(f)[1] for f in fs]
    print(n,d,'exact',fs[0](),'peak MiB',[round(x/(1<<20),6) for x in P],
          'median ms',[round(1000*median(x),3) for x in T],flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:print('small exact controls',self_test())
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:print(n,d,solve(n,matchings(n),d))
