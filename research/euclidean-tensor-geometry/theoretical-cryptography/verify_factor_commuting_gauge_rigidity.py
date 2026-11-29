#!/usr/bin/env python3
"""Exact finite checks of quadratic gauge tradeoff and canonical rigidity."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, parity, word


def fact(rows):
    m=len(rows)
    basis=[]
    lookup={0:0}
    for r in rows:
        if r not in lookup:
            k=1<<len(basis)
            basis.append(r)
            lookup.update({s^r:u^k for s,u in tuple(lookup.items())})
    x=[sum(((r>>j)&1)<<i for i,r in enumerate(basis)) for j in range(m)]
    z=[lookup[r] for r in rows]
    assert all(parity(z[i]&x[j])==((rows[i]>>j)&1)
               for i,j in product(range(m),repeat=2))
    return len(basis),x,z,set(lookup)


def lower(rows):
    return [r&((1<<i)-1) for i,r in enumerate(rows)]


def transpose(rows):
    m=len(rows)
    return [sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(m)]


def q_exp(A,linear,a):
    return parity(a&linear)^(sum(parity(r&a) for i,r in enumerate(lower(A))
                                        if a>>i&1)&1)


def fwt(vals):
    vals=vals[:]
    d=1
    while d<len(vals):
        for j in range(0,len(vals),2*d):
            for k in range(d):
                a,b=vals[j+k],vals[j+k+d]
                vals[j+k],vals[j+k+d]=a+b,a-b
        d*=2
    return vals


def test_gauge(G,A,lin):
    H=[r^a for r,a in zip(G,A)]
    rh,X,Z,_=fact(H)
    ra,_,_,_=fact(A)
    rg,_,_,_=fact(G)
    m=len(G)
    qs=[(x,z,2*(lin>>i&1)) for i,(x,z) in enumerate(zip(X,Z))]
    assert all(comm(qs[i],qs[j])==(((G[i]>>j)^(G[j]>>i))&1)
               for i,j in product(range(m),repeat=2))
    phase=[1-2*q_exp(A,lin,b) for b in range(1<<m)]
    assert phase==[1-word(qs,b)[2] for b in range(1<<m)]
    # Rephasing the ordered word vector by q changes its cocycle to H.
    for u,v in product(range(1<<m),repeat=2):
        polar=q_exp(A,0,u)^q_exp(A,0,v)^q_exp(A,0,u^v)
        assert polar==(sum(parity(A[i]&v) for i in range(m) if u>>i&1)&1)
    vals=[x for x in fwt(phase) if x]
    assert len(vals)==(1<<ra)
    assert all(x*x==(1<<(2*m-ra)) for x in vals)
    assert rh+ra>=rg
    return rh,ra,rg


def apply_axis(R,g,j,v):
    # action in the outcome basis: K_j |b> = (-1)^b_j |b+g>
    return {b^g:(1-2*(b>>j&1))*v[b] for b in R}


def apply_word(G,R,a,v):
    cur=v
    for j in reversed(range(len(G))):
        if a>>j&1:
            cur=apply_axis(R,G[j],j,cur)
    return cur


def test_nonoptimal(m,a,b):
    G=[sum(((i^j)&1)<<j for j in range(i)) for i in range(m)]
    rg,X,Z,_=fact(G)
    R={sum(parity(v&x)<<i for i,x in enumerate(X)) for v in range(1<<rg)}
    assert len(R)==1<<rg
    k=2
    t=sum(parity(k&g)<<i for i,g in enumerate(G))
    assert t in R and t and not parity(k&t)
    # The signed permutation L_(t,k) commutes with all K_i and L^2=I.
    for k0,g in enumerate(G):
        for v in R:
            assert ((t>>k0&1)^parity(k&g))==0
    def L(v):
        return {u^t:(1-2*parity(k&u))*v[u] for u in R}
    one={u:1 for u in R}
    u0={u:int(u==0) for u in R}
    lo,lu=L(one),L(u0)
    psi={u:a*one[u]+b*lo[u] for u in R}
    phi={u:a*u0[u]-b*lu[u] for u in R}
    p2=sum(v*v for v in psi.values())
    f2=sum(v*v for v in phi.values())
    assert p2==len(R)*(a*a+b*b) and f2==a*a+b*b
    F_by_coordinate={x:[] for x in R}
    for s in range(1<<m):
        y=apply_word(G,R,s,psi)
        assert sum(phi[u]*y[u] for u in R)==a*a-b*b
        for u in R:
            F_by_coordinate[u].append(y[u])
    F_by_coordinate={u:fwt(v) for u,v in F_by_coordinate.items()}
    for v in range(1<<m):
        pin=[F_by_coordinate[u][v] for u in R]
        if v not in R:
            assert not any(pin)
            continue
        assert pin==[(1<<m)*((a if u==v else 0) +
                             (b*(1-2*parity(k&v)) if u==(v^t) else 0)) for u in R]
    # Polar isometry identity; exact via SPD on invariant signed permutation.
    assert a>b>=0
    assert a*a*(a*a+b*b) >= (a*a-b*b)**2


def main():
    rng=Random(231)
    count=0
    for m in range(7):
        for j in range(14):
            G=[rng.randrange(1<<i) for i in range(m)]
            L=[rng.randrange(1<<i) for i in range(m)]
            A=[x^y for x,y in zip(L,transpose(L))]
            test_gauge(G,A,rng.randrange(1<<m))
            count+=1
    for m in range(2,16,2):
        G=[sum(((i^j)&1)<<j for j in range(i)) for i in range(m)]
        H=[sum(int(i%2==1 and j%2==0)<<j for j in range(m)) for i in range(m)]
        A=[g^h for g,h in zip(G,H)]
        assert A==transpose(A) and all(not(r>>i&1) for i,r in enumerate(A))
        r, rh, ra=fact(G)[0],fact(H)[0],fact(A)[0]
        assert (r,rh,ra)==(m-1,1,m-2)
        # The X/Z inversion phase is a bilinear pairing with full strict staircase rank.
        if m<=6:
            assert test_gauge(G,A,0)==(1,m-2,m-1)
    for m in (4,6,8):
        for a,b in ((1,0),(2,1),(10,1)):
            test_nonoptimal(m,a,b)
    print("PASS: %d exact random quadratic gauges, 7 sharp families, "
          "9 exact nonoptimal and optimal orbit witnesses"%count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
