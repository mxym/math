#!/usr/bin/env python3
"""Exact replay for the stabilizer-seeded protected circuit."""
from itertools import product
from random import Random
from verify_factor_coherent_uniform_local_views import (
    Code, dot, bits, powerset_span, reroute, walks, xor_many,
)

if not __debug__:
    raise RuntimeError("run without -O")


def change_basis(A, B, dual, h, k):
    q=A.q
    A.B=B
    A.h,A.k=h,k
    A.enc=[sum(A.F.pair(i,b)<<j for j,b in enumerate(dual)) for i in range(q)]
    A.dec=[A.enc.index(i) for i in range(q)]
    A.G=[A.eval([0]*j+[b]) for j in range(1,h) for b in B]
    A.constant=[A.eval([b]) for b in B]
    return A


def make(mod):
    X,Z=Code(mod),Code(mod)
    F=X.F
    B=[1<<i for i in range(X.a)]
    Bstar=[next(y for y in range(X.q) if all(F.pair(x,y)==(i==j) for i,x in enumerate(B)))
           for j in range(X.a)]
    assert all(F.pair(x,y)==(i==j) for i,x in enumerate(B) for j,y in enumerate(Bstar))
    L=X.q-1
    b=(L-1)//3
    d=b+1
    k=(d-1)//2
    change_basis(X,B,Bstar,b+1,k)
    change_basis(Z,Bstar,B,L-b,k)
    assert X.constant==Z.constant
    assert X.B[0]==1 and F.tr[X.B[0]]==1
    assert all(dot(x,z)==0 for x in X.G for z in Z.G+Z.constant)
    assert all(dot(x,z)==0 for x in X.G+X.constant for z in Z.G)
    return X,Z,d


def phase_checks(X):
    F=X.F
    e=X.h-1
    L=X.q-1
    triples=0
    # Independently test the full field-multilinear identity on monomial
    # bases, enough for all polynomial triples in the prescribed space.
    for i,j,l in product(range(e+1),repeat=3):
        p=xor_many(F.M[F.M[r[i]][r[j]]][r[l]] for r in X.pows)
        assert p==(i==j==l==0)
        triples+=1
    a=X.a
    ts={(i,j,l) for i,j,l in product(range(a),repeat=3)
        if F.tr[F.M[F.M[X.B[i]][X.B[j]]][X.B[l]]]}
    point=0
    for u,v,w in product(range(X.q),repeat=3):
        value=sum((u>>i&1)&(v>>j&1)&(w>>l&1) for i,j,l in ts)&1
        assert value==F.tr[F.M[F.M[X.dec[u]][X.dec[v]]][X.dec[w]]]
        if max(u,v,w)<=1:
            assert value==u*v*w
        point+=1
    # Seven-parity controlled-controlled-Z realization in Clifford+T.
    for x,y,z in product(range(2),repeat=3):
        assert (x+y+z-(x^y)-(x^z)-(y^z)+(x^y^z)-4*x*y*z)%8==0
    return triples,point


def hadamard_byproducts(q):
    cases=0
    for x,z,u,t in product(range(q),range(q),range(q),range(2)):
        x1=(x&~1)|(z&1)
        z1=(z&~1)|(x&1)
        v=((u^x)&~1)|t
        y=v^x1
        observed=dot(u,z)^(((u^x)&1)*t)^dot(y,z1)
        expected=(u&1)*(y&1)^((x&1)*(z&1))
        assert (y&~1)==(u&~1) and observed==expected
        cases+=1
    return cases


def route_check(X,Z,d,rng):
    total=detours=decoded=0
    for A,B in ((X,Z),(Z,X)):
        C=None
        if A.q==8:
            C=powerset_span(B.G)
            D=powerset_span(A.G+A.constant)
            assert len(D)*len(C)==1<<A.n
            assert min(x.bit_count() for x in D if x)>=d
            assert min(x.bit_count() for x in C if x)>=d
        for r in A.constant:
            t=r&-r
            c=next(u for u in B.G if u&t)^t
            old=walks(0,c)+walks(c,r^t)[1:]
            path,count=reroute(B,t,old)
            assert count>0 and path[0]==0 and path[-1]==(r^t)
            assert all((u^v).bit_count()==1 for u,v in zip(path,path[1:]))
            assert all(B.center(u,t) is None for u in path)
            if C is not None:
                for s in path:
                    assert all((x^(t if dot(x,s) else 0)).bit_count()>A.k for x in D if x)
                    assert all((y^(s if y&t else 0)).bit_count()>A.k for y in C if y)
            total+=len(path); detours+=count
        for _ in range(10):
            P=[rng.randrange(B.q) for _ in range(B.h)]
            v=B.eval(P)
            for i in rng.sample(range(B.n),B.k-1):
                v^=1<<i
            assert B.decode(v,B.k-1)==P
            decoded+=1
    return total,detours,decoded


def main():
    rng=Random(447371)
    for mod in (11,37):
        X,Z,d=make(mod)
        phase=phase_checks(X)
        H=hadamard_byproducts(X.q)
        route=route_check(X,Z,d,rng)
        print("q=%d d=%d k=%d phase=%s H=%d routes=%s" %(X.q,d,X.k,phase,H,route))
    print("PASS")


if __name__=="__main__":
    main()
