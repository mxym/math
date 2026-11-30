
"""Exact odd leading coefficient of every complete-bank all-plus amplitude."""
from random import Random
import sys
import numpy as np


def fw(T,wires):
    S=T.copy()
    for w in wires:
        A=S.reshape(-1,2,1<<w)
        B,C=A[:,0,:].copy(),A[:,1,:].copy()
        A[:,0,:]=B+C
        A[:,1,:]=B-C
    return S


def signs(T,G,X):
    for g in G:
        m=sum(1<<w for w in g)
        s=(X&m)==m;T[s]=-T[s]


def odd_scaled(T,k):
    d=1<<k
    # A number is exactly v2=k iff its low k+1 bits equal 2^k,
    # valid for signed integers as well.
    return bool(np.all(T%(2*d)==d))


def no_pure_wire(T,n):
    # A nonzero 2x2 minor of each single-wire flattening is exact.
    for w in range(n):
        A=T.reshape(-1,2,1<<w)
        B,C=A[:,0,:].ravel(),A[:,1,:].ravel()
        x,y=int(B[0]),int(C[0])
        assert any(x*int(v)!=y*int(u) for u,v in zip(B,C))


def trajectories(trials=64):
    R=Random(3121807)
    cnt=0;mixed=0
    for it in range(trials):
        n=(3,6,9,12)[it%4];m=n//3;D=R.randrange(1,9)
        assert n*(D+2)<126
        X=np.arange(1<<n,dtype=np.int64);T=np.ones(len(X),dtype=np.int64)
        for j in range(D):
            if j:T=fw(T,range(n))
            L=R.sample(range(n),n);G=[tuple(L[i:i+3]) for i in range(0,n,3)]
            signs(T,G,X)
            assert odd_scaled(T,m*j)
            no_pure_wire(T,n)
            T2=fw(T,range(n))
            assert odd_scaled(T2,m*(j+1))
            B=[z for g in G if R.randrange(2) for z in g]
            assert len(B)%3==0
            assert odd_scaled(fw(T,B),m*j+len(B)//3)
            mixed+=1
            cnt+=1
    return trials,cnt,mixed


def expansion(n,D,z,verbatim=True):
    """Brute inclusion-exclusion on the tiny independent physical path."""
    d=len(D)
    dim=n*(d-1)
    mon=[sum(1<<(j*n+r) for r in g) for j,B in enumerate(D[:-1]) for g in B]
    mon += [((1<<(j*n+w))|(1<<((j+1)*n+w))) for j in range(d-2) for w in range(n)]
    mon += [(1<<((d-2)*n+w)) for w in range(n) if (z>>w)&1]
    q=0;cnt=0;lowest=10**8
    for s in range(1<<len(mon)):
        g=0;k=s.bit_count()
        for i,m in enumerate(mon):
            if (s>>i)&1:g|=m
        ex=k+dim-g.bit_count()
        q+=(-1 if k%2 else 1)*(1<<ex)
        if ex<lowest:lowest=ex;cnt=1
        elif ex==lowest:cnt+=1
    if verbatim:
        r=0
        for x in range(1<<dim):
            f=0
            for p in mon:f^=int(x&p==p)
            r+=(-1)**f
        assert r==q
    required=(d-1)*n//3
    assert cnt==1 and lowest==required and q%(2<<required)==1<<required
    return q


def direct_path_checks():
    cnt=0;R=Random(119771)
    for n,d in ((3,2),(3,3),(3,4),(6,2)):
        W=np.arange(1<<n,dtype=np.int64);m=n//3
        for _ in range(5):
            B=[]
            for j in range(d):
                x=R.sample(range(n),n)
                B.append([tuple(x[i:i+3]) for i in range(0,n,3)])
            T=np.ones(len(W),dtype=np.int64)
            for j,G in enumerate(B[:-1]):
                if j:T=fw(T,range(n))
                signs(T,G,W)
            T=fw(T,range(n))
            for z in R.sample(range(1<<n),min(8,1<<n)):
                assert int(T[z])==expansion(n,B,z)
                cnt+=1
    return cnt


def partial_coverage_and_pair_linear():
    n=6;x=np.arange(1<<n,dtype=np.int64);A=np.ones(1<<n,dtype=np.int64)
    first=[(0,1,2)]
    second=[(3,4,5)]
    signs(A,first,x)
    A=fw(A,range(n))
    assert all(A[(x&56)!=0]==0)
    assert np.any(A!=0)
    # The sparse nonempty second bank is identity on the actual state:
    # a genuine joint physical guard can exist after undercoverage.
    B=A.copy();signs(A,second,x)
    assert np.array_equal(A,B)
    # Four pair-linear complete matchings on the 3x3 affine plane.
    n=9;x=np.arange(1<<n,dtype=np.int64)
    M=[]
    for a,b in ((1,0),(0,1),(1,1),(1,2)):
        M.append([tuple(3*s+t for s in range(3) for t in range(3) if (a*s+b*t)%3==c)
                  for c in range(3)])
    ids=(0,1,2,3,1,0,3,2)
    assert all(len(set(p)&set(q))<=1 for j,k in zip(ids,ids[1:]+ids[:1]) for p in M[j] for q in M[k])
    A=np.ones(len(x),dtype=np.int64)
    for j,b in enumerate(ids):
        if j:A=fw(A,range(n))
        signs(A,M[b],x)
        assert odd_scaled(A,3*j) and odd_scaled(fw(A,range(n)),3*(j+1))
    return len(ids)


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('No flags.')
    print('Exact random complete words, steps, mixed-chart steps:',trajectories())
    print('Independent direct and expanded integer path checks:',direct_path_checks())
    print('Pair-linear four-color banks and explicit sparse exception:',partial_coverage_and_pair_linear())
