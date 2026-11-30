"""Exact cut dominance for Clifford re-encodings of disjoint cube banks."""
from fractions import Fraction as F
from random import Random
from time import perf_counter,process_time
from statistics import median
import sys
import numpy as np
from collections import Counter
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError('ordinary Python mode required')

def cut_table(n,M,d,start=0,stop=None):
    # For every possible smaller side cardinality, exhaust coordinate
    # splits up to complement. Math reduces arbitrary Clifford encodings
    # to these cuts; this is not a scan over basis changes.
    if stop is None:stop=d
    assert 0<=start<stop<=d
    W=Counter(tuple(sorted(g)) for j in range(start,stop) for g in M[j%len(M)])
    X=np.arange(1<<(n-1),dtype=np.uint32);level=np.bitwise_count(X)
    level=np.minimum(level,n-level)
    h=np.zeros(len(X),dtype=np.int32)
    for g,w in W.items():
        u=sum(1<<i for i in g);z=X&u
        h+=w*((z!=0)&(z!=u))
    ans=[]
    for k in range(1,n//2+1):
        I=np.flatnonzero(level==k);i=I[np.argmin(h[I])]
        s=int(X[i])
        if s.bit_count()!=k:s^=(1<<n)-1
        t=sum(w for g,w in W.items() if 0<sum((s>>i)&1 for i in g)<3)
        assert t==h[i] and s.bit_count()==k
        ans.append((k,t,s))
    return ans

def sides(n,k):
    L=(1<<k)-1;R=((1<<n)-1)^L
    return L|(L<<n),R|(R<<n)

def encode_pauli(p,n,ops):
    a=p&((1<<n)-1);b=p>>n
    for mode,i,j in ops:
        s=1<<i
        if mode==0:
            if (a^b)&s:a^=s;b^=s
        elif mode==1:
            if a&s:b^=s
        else:
            if a&s:a^=1<<j
            if (b>>j)&1:b^=s
    return a|(b<<n)

def classification(n,k,banks,encode):
    L,R=sides(n,k);A=[set(),set()];keep=[]
    for axis,G in banks:
        bank=[]
        for g in G:
            lab=[encode(1<<(w+(0 if axis else n))) for w in g]
            flags=[all(not p&R for p in lab),all(not p&L for p in lab)]
            assert not all(flags)
            if any(flags):
                j=flags.index(True);A[j].update(g);bank.append((g,j))
        keep.append(bank)
    assert A[0].isdisjoint(A[1])
    assert len(A[0])<=k and len(A[1])<=n-k
    A[0].update(sorted(set(range(n))-A[0]-A[1])[:k-len(A[0])])
    assert len(A[0])==k
    for bank in keep:
        for g,j in bank:assert all((w in A[0])==(j==0) for w in g)
    return A[0],keep

def magnitude_rank_one(n,k,G,axis,encode):
    # Independent small full Pauli coefficient table with common
    # denominator: each block contributes integer 3 or 1. Diagnose
    # rank-one by multiplying extreme row and column, not by labels.
    L,R=sides(n,k);m=len(G);C={(0,0):1}
    for g in G:
        flags=[1<<(w+(0 if axis else n)) for w in g]
        S=[encode(sum(flags[j] for j in range(3) if (z>>j)&1)) for z in range(8)]
        D={}
        for (x,y),w in C.items():
            for z,v in enumerate(S):
                u=(x^(v&L),y^(v&R));assert u not in D
                D[u]=w*(1 if z else 3)
        C=D
    assert C[0,0]==3**m
    X={x for x,y in C};Y={y for x,y in C}
    return all(3**m*C.get((x,y),0)==C.get((x,0),0)*C.get((0,y),0)
               for x in X for y in Y)

def check_small():
    rng=Random(612757)
    n=6;ct=0
    for i in range(50):
        k=rng.randrange(1,n)
        banks=[]
        for j in range(6):
            r=rng.sample(range(n),n);g=[tuple(r[x:x+3]) for x in range(0,n,3)]
            if rng.randrange(3)==0:g=g[:1]
            banks.append((j%2,g))
        ops=[]
        for j in range(rng.randrange(10)):
            x,y=rng.sample(range(n),2)
            ops.append((rng.randrange(3),x,y))
        encode=lambda x:encode_pauli(x,n,ops)
        A,K=classification(n,k,banks,encode)
        for (b,G),h in zip(banks,K):
            assert magnitude_rank_one(n,k,G,b,encode)==(len(G)==len(h))
            if h:assert magnitude_rank_one(n,k,[g for g,_ in h],b,encode)
            ct+=1
        nv=sum(len(G)-len(h) for (_,G),h in zip(banks,K))
        cv=sum(0<len(A.intersection(g))<3 for _,G in banks for g in G)
        assert cv<=nv
    return ct

def bench(n,d):
    ts=[[],[]];cpu=[[],[]]
    ref=refexact(n)
    for j in range(9):
        for a in (j&1,(j&1)^1):
            t=perf_counter();s=process_time();M=matchings(n)
            if a:R=cut_table(n,M,d)
            else:x,e,*_=fast(n,M,d,True)
            ts[a].append(perf_counter()-t);cpu[a].append(process_time()-s)
            if not a:assert abs(F(x)-ref)<=e
    dif=[h-k for k,h,_ in R]
    interior=cut_table(n,matchings(n),d,3,d-3)
    margin=min(h-k for k,h,_ in interior)
    assert margin>=0
    print(n,d,'min exceptions by side size',[(k,h) for k,h,_ in R],flush=True)
    print('min(h-k)',min(dif),'witness masks',[hex(s) for k,h,s in R],'structural pass',min(dif)<0,flush=True)
    print('min(h-k) even omitting the first and last three banks',margin,flush=True)
    print('complete frame / structural screen wall ms',[round(1000*median(t),3) for t in ts],
          'CPU ms',[round(1000*median(c),3) for c in cpu],
          'full-solve follow-up skipped by threshold',min(dif)>=0,flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('independent full magnitude matrices',check_small(),flush=True)
    for n,d in ((15,16),(18,10)):bench(n,d)
