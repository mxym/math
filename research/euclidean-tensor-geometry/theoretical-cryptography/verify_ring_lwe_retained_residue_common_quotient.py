#!/usr/bin/env python3
"""Exact checks for abstract support diagrams and conditional-TV identities."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def mat(A,x,p):
    return tuple(sum(a*b for a,b in zip(row,x))%p for row in A)


def supports():
    rng=Random(820)
    ntests=0
    edges=0
    for p,N,D,J in [(2,3,2,1),(3,2,1,2),(4,3,2,2),(6,2,1,1),(6,3,2,2)]:
        for _ in range(20):
            A=tuple(tuple(rng.randrange(p) for i in range(N)) for j in range(D))
            B=tuple(tuple(rng.randrange(p) for i in range(N)) for j in range(J))
            xy={(mat(B,x,p),mat(A,x,p)) for x in product(range(p),repeat=N)}
            G={z for z,y in xy}
            H={y for z,y in xy}
            zero=(0,)*J
            H0={y for z,y in xy if z==zero}
            def coset(y):
                return min(tuple((a+b)%p for a,b in zip(y,t)) for t in H0)
            q={z:coset(y) for z,y in xy}
            assert all(coset(y)==q[z] for z,y in xy)
            assert xy=={(z,y) for z,y in product(G,H) if q[z]==coset(y)}
            assert {z for z,y in xy if y==(0,)*D}=={z for z in G if q[z]==coset((0,)*D)}
            edges+=len(xy)
            ntests+=1
    return ntests,edges


def normalize(w):
    return tuple(F(a,sum(w)) for a in w)


def tv(P,Q):
    return sum(abs(P.get(k,0)-Q.get(k,0)) for k in P.keys()|Q.keys())/2


def one_case(C,U,channel,q,tilt):
    Z=len(C)
    Y=len(q)*2
    # Outcome j belongs to t=j//2. Each two labels z share one fixed t.
    Q0={}
    P={}
    CZU={}
    PTU=defaultdict(F)
    marg_P=defaultdict(F)
    marg_Q0=defaultdict(F)
    Pu=defaultdict(F)
    for z,u in product(range(Z),range(U)):
        t=z//2
        w=C[z]*channel[z][u]
        CZU[z,u]=w
        PTU[u,t]+=w
        Pu[u]+=w
        for y in range(Y):
            if y//2!=t:
                continue
            b=q[t] if y%2==0 else 1-q[t]
            b0=b+(tilt[z] if y%2==0 else -tilt[z])
            assert F(9,11)*b<=b0<=F(11,9)*b
            Q0[z,u,y]=w*b
            P[z,u,y]=w*b0
            marg_P[u,y]+=w*b0
            marg_Q0[u,y]+=w*b
    preferred={u:max(range(Y//2),key=lambda t:PTU[u,t]) for u in range(U) if Pu[u]}
    B_true={}
    B_ideal={}
    choose={}
    for z,u,y in product(range(Z),range(U),range(Y)):
        if not Pu[u]:
            continue
        w=CZU[z,u]
        B_true[z,u,y]=w*marg_P[u,y]/Pu[u]
        B_ideal[z,u,y]=w*marg_Q0[u,y]/Pu[u]
        if y//2==preferred[u]:
            choose[z,u,y]=w*(q[y//2] if y%2==0 else 1-q[y//2])
    t1=1-sum(PTU[u,t] for u,t in preferred.items())
    t2=1-sum(PTU[u,t]**2/Pu[u] for u,t in product(preferred,range(Y//2)))
    actual=tv(P,Q0)
    assert tv(Q0,choose)==t1
    assert t1<=tv(P,choose)<=t1+actual
    assert tv(Q0,B_ideal)==t2
    assert t2<=tv(P,B_true)<=t2+2*actual
    exact=all(PTU[u,t]<=F(81,121)*Pu[u] for u,t in preferred.items())
    if exact:
        assert tv(P,B_true)==t2
    return exact


def main():
    rng=Random(34)
    count=0
    n=0
    for mode in range(3):
        for _ in range(100):
            C=normalize([1]*6 if mode==0 else [rng.randrange(1,13) for i in range(6)])
            channels=tuple(normalize([1]*3 if mode==0 else
                                     [rng.randrange(1,8) for j in range(3)]) for i in range(6))
            q=[F(rng.randrange(3,8),10) for j in range(3)]
            tilt=[F(rng.randrange(-4,5),100) for j in range(6)]
            count+=one_case(C,3,channels,q,tilt)
            n+=1
    assert 0<count<n
    print('PASS supplied support diagrams / compatible pairs =',*supports())
    print('PASS stochastic coarsenings / exact native-marginal cases =',n,count)


if __name__=='__main__':
    main()
