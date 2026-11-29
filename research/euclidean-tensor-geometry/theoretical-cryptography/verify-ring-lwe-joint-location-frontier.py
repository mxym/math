#!/usr/bin/env python3
"""Pure finite checks for the comparison of supplied synthetic ring families."""
from itertools import product
from random import Random


def mul(a,b,q):
    d=len(a)
    v=[0]*d
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[(i+j)%d]+=x*y*(1 if i+j<d else -1)
    return tuple(x%q for x in v)


def bar(a,q):
    return (a[0],)+tuple((-x)%q for x in a[:0:-1])


def shift(a,q):
    return ((-a[-1])%q,)+a[:-1]


def orbit(a,q):
    O=[]
    for _ in range(2*len(a)):
        O.append(a)
        a=shift(a,q)
    return tuple(O)


def mat(A,x,q):
    return tuple(sum(a*b for a,b in zip(row,x))%q for row in A)


def rank(A,q):
    A=[list(row) for row in A]
    r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]%q),None)
        if i is None:
            continue
        A[r],A[i]=A[i],A[r]
        v=pow(A[r][j]%q,-1,q)
        for i in range(r+1,len(A)):
            c=A[i][j]*v%q
            for k in range(j,len(A[0])):
                A[i][k]=(A[i][k]-c*A[r][k])%q
        r+=1
    return r


def signed_scores():
    count=0
    for d,q in ((1,3),(2,3),(2,5),(4,3),(4,5),(8,3)):
        V=tuple(product(range(q),repeat=d))[1:]
        terms={v:set() for v in V}
        for a in V:
            O=orbit(bar(a,q),q)
            assert len(set(O))==2*d
            for j,v in enumerate(O):
                terms[v].add((a,j))
                count+=1
        union=set()
        for v in V:
            assert len(terms[v])==2*d and not union.intersection(terms[v])
            union.update(terms[v])
            assert (bar(v,q),0) in terms[v]
            assert (bar(tuple(-x%q for x in v),q),d) in terms[v]
    return count


def normalizers():
    seen=preserving=0
    rng=Random(91030)
    for d,q in ((2,3),(2,5),(4,3),(4,5)):
        V=tuple(product(range(q),repeat=d))[1:]
        O={v:set(orbit(v,q)) for v in V}
        E=tuple(tuple(int(i==j) for i in range(d)) for j in range(d))
        J=set(D for D in range(1,2*d,2))
        def form(u,j):
            basis=orbit(u,q)
            return tuple(zip(*(basis[(j*i)%(2*d)] for i in range(d))))
        explicit={form(u,j) for u in V for j in J
                        if rank(form(u,j),q)==d}
        if d==2:
            mats=(tuple(tuple(flat[d*i:d*(i+1)]) for i in range(d))
                   for flat in product(range(q),repeat=d*d))
        else:
            mats=iter(explicit | {tuple(tuple(rng.randrange(q) for _ in range(d))
                                            for _ in range(d)) for _ in range(333)})
        got=set()
        for M in mats:
            if rank(M,q)!=d:
                continue
            yes=all(mat(M,shift(v,q),q) in O[mat(M,v,q)] for v in V)
            assert yes==(M in explicit)
            seen+=1
            if yes:
                got.add(M)
                preserving+=1
        assert got==explicit
    return seen,preserving


if __name__=="__main__":
    print("PASS signed score supports and raw harmonic duals:",signed_scores())
    print("PASS orbit-preserver versus affine unit substitution:",normalizers())
