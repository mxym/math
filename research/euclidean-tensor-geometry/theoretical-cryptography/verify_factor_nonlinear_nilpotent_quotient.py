#!/usr/bin/env python3
"""Exact replay for common-nilpotent nonlinear constraint elimination."""
from fractions import Fraction
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import solve, span
from verify_factor_echo_quadratic_aggregation import exact_circuit, path_echo
from verify_factor_signed_multi_orbit import echelon, ev, fold, indices, par, pow2

if not __debug__:
    raise RuntimeError("Run without -O.")

def xor(seq):
    out=0
    for x in seq:
        out^=x
    return out

def quot(N,m):
    W=[1<<j for j in range(m)]
    L=0
    while True:
        V=echelon(fold(A,w) for A in N for w in W)
        if len(V)==len(W):
            break
        W=V
        L+=1
    X=[]
    top=W[:]
    for i in range(m):
        if len(echelon(top+[1<<i]))>len(top):
            X.append(1<<i)
            top.append(1<<i)
    def project(v):
        u,_=solve(m,((sum((w>>i&1)<<j for j,w in enumerate(top)),v>>i&1)
                     for i in range(m)))
        return u>>len(W)
    r=len(X)
    Q=[[project(fold(A,x)) for x in X] for A in N]
    for a in N:
        assert all(project(fold(a,w))==0 for w in W)
    V=[1<<j for j in range(r)]
    for _ in range(L):
        V=echelon(fold(A,w) for A in Q for w in V)
    assert not V
    return W,X,Q,L,project

def combine(m,N,z):
    return [xor(A[i] for j,A in enumerate(N) if z>>j&1) for i in range(m)]

def quotient_solution(q,z,b):
    W,X,A,L,project=q
    M=combine(len(X),A,z)
    w=project(b)
    x=w
    for j in range(1,L):
        w=fold(M,w)
        x^=w
    assert not len(X) or L>0
    return fold(X,x)

def compare_core(N,m,dim,b,g):
    q=quot(N,m)
    W,X,A,L,project=q
    direct=special=0
    for z in range(1<<dim):
        target=b(z)
        mat=combine(m,N,z)
        direct+=sum(1-2*g(z,x) for x in range(1<<m) if x^fold(mat,x)==target)
        l=quotient_solution(q,z,target)
        special+=sum(1-2*g(z,x) for u in span(W) for x in [l^u] if x^fold(mat,x)==target)
    assert direct==special
    assert direct*pow2(-m-dim)==special*pow2(-len(W)-dim)*pow2(-len(X))
    return len(W),len(X),L

def random_cases():
    rng=Random(339)
    n=0
    dec=0
    stabil=0
    for _ in range(180):
        m=rng.randrange(1,7)
        dim=rng.randrange(1,6)
        # General coefficient families and a random common invariant split.
        r=rng.randrange(m+1)
        K=m-r
        N=[]
        for j in range(dim):
            if rng.randrange(2):
                N.append([rng.randrange(1<<m) for i in range(m)])
            else:
                N.append([rng.randrange(1<<K) for i in range(K)]+
                         [rng.randrange(1<<i) for i in range(K,m)])
        terms=[sum(1<<i for i in q) for d in range(3) for q in combinations(range(dim),d)]
        qs=[{v for v in terms if rng.randrange(2)} for i in range(m)]
        b=lambda z:sum(ev(p,z)<<i for i,p in enumerate(qs))
        g=lambda z,x:par(z&x)^(x&1)^ev({3},z)
        a,c,L=compare_core(N,m,dim,b,g)
        n+=1
        dec+=c>0
        stabil+=bool(a and c)
    return n,dec,stabil

def physical():
    k=4
    m=4
    back=[]
    # directions on x^4: x2 depends on x0, x3 on x1 only.
    N=[[0]*m for _ in range(k)]
    N[2][0]=1<<2
    N[3][1]=1<<3
    polys=[{3},{6},{10},{5}]
    b=lambda z:sum(ev(p,z)<<i for i,p in enumerate(polys))
    q=quot(N,m)
    assert len(q[0])==0 and len(q[1])==m and q[3]==2
    U=[('H',z) for z in range(k)]
    for i in range(m):
        U.append(('H',k+i))
        for p in polys[i]:
            j,h=indices(p)
            U.append(('T',k+i,j,h))
        for j,M in enumerate(N):
            for other in range(i):
                if M[other]>>i&1:
                    U.append(('T',k+i,j,k+other))
        U.append(('H',k+i))
    t=k+m-1
    pH=exact_circuit(k+m,U,t)
    echo=U+[('P',t)]+list(reversed(U))
    d,H,f=path_echo(k+m,echo)
    assert H==2*k+4*m and d==k+3*m
    unscaled=pow2(-d)*sum(1-2*ev(f,x) for x in range(1<<d))
    reduced=pow2(-k)*sum(1-2*((quotient_solution(q,z,b(z))>>(m-1))&1)
                         for z in range(1<<k))
    assert unscaled*pow2(d-H//2)==reduced==pH
    return H,d,pH

def large():
    m,dim=96,72
    rng=Random(3393)
    # Two dependency layers on three 32-bit blocks, so index at most 3.
    N=[[0]*m for z in range(dim)]
    for x in range(64,96):
        for _ in range(3):
            N[rng.randrange(dim)][rng.randrange(32,64)]^=1<<x
    for x in range(32,64):
        for _ in range(3):
            N[rng.randrange(dim)][rng.randrange(32)]^=1<<x
    q=quot(N,m)
    assert len(q[1])==m and q[3]==3
    for _ in range(100):
        z=rng.randrange(1<<dim)
        b=rng.randrange(1<<m)
        x=quotient_solution(q,z,b)
        assert x^fold(combine(m,N,z),x)==b
    return m,dim,q[3]

def main():
    n,d,s=random_cases()
    h,r,b=physical()
    m,z,L=large()
    print("PASS",n,"exact systems,",d,"nontrivial quotients",s,"partial (both blocks);",
          h,"H /",r,"free bits physical bias",b,"; wide",m,z,"depth",L)
if __name__=="__main__":
    main()
