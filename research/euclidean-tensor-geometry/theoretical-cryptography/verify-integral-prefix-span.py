#!/usr/bin/env python3
"""Exact generated fixtures for universal integral prefix compression."""
from collections import deque
from fractions import Fraction as Q
from itertools import product
from math import log2, prod
from random import Random
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


def normal(rows,n):
    return hermite_normal_form(Matrix(rows).T if rows else Matrix(n,0,[]))


def prune(ws,vector,n,B):
    # All vectors are actual reachable prefixes. Start with a rational basis.
    images=[vector(w) for w in ws]
    M=Matrix(images).T
    r=list(M.rref()[1])
    sel=r[:]
    S=[images[j] for j in r]
    H=normal(S,n)
    for i,x in enumerate(images):
        H1=normal(S+[x],n)
        if H1!=H:
            H=H1
            S.append(x)
            sel.append(i)
    assert len(sel)<=len(r)*(1+log2(B))+1e-8
    assert H==normal(images,n)
    return [ws[i] for i in sel]


def finite_test(D,L,vector,dim,k):
    ws=[()]
    for j in range(D):
        ws=prune([w+(a,) for w in ws for a in range(L[j])],vector,dim(j+1),k**.5)
    return ws


def incidence(states,dim):
    return [int(s==t) for s,n in zip(states,dim) for t in range(n)]


def finite_cases():
    rng=Random(91)
    ret=0
    trials=0
    for depth in (3,4,5):
        for t in range(18):
            k=3
            L=[rng.randint(2,3) for _ in range(depth)]
            sizes=[[rng.randint(1,4) for _ in range(k)] for _ in range(depth+1)]
            maps=[[[[rng.randrange(sizes[i+1][j]) for _ in range(sizes[i][j])]
               for a in range(L[i])] for j in range(k)] for i in range(depth)]
            def state(w):
                x=[0]*k
                for i,a in enumerate(w):
                    x=[maps[i][j][a][s] for j,s in enumerate(x)]
                return x
            def vector(w):
                return incidence(state(w),sizes[len(w)])
            def dim(j):
                return sum(sizes[j])
            S=finite_test(depth,L,vector,dim,k)
            W=list(product(*(range(a) for a in L)))
            assert normal([vector(w) for w in S],dim(depth))==normal([vector(w) for w in W],dim(depth))
            ret+=len(S)
            # Recheck acceptance-bucket masking by an independent two-state machine.
            def mask(w):
                return sum((j+1)*a for j,a in enumerate(w))%2
            def masked(w):
                v=vector(w)
                z=[0]*len(v)
                return z+v if mask(w) else v+z
            M=finite_test(depth,L,masked,lambda j:2*dim(j),k)
            assert normal([vector(w) for w in M if mask(w)],dim(depth))==normal(
                         [vector(w) for w in W if mask(w)],dim(depth))
            trials+=1
    return trials,ret


def even_torsion():
    W=[(0,0,0),(1,1,0),(1,0,1),(0,1,1)]
    V=[incidence(w,(2,2,2)) for w in W]
    U=incidence((1,0,0),(2,2,2))
    assert Matrix(V).rank()==Matrix(V+[U]).rank()==4
    assert normal(V,6)!=normal(V+[U],6)
    assert all(sum(w)%2==0 for w in W) and sum((1,0,0))%2
    return 1


def all_words():
    rng=Random(627)
    total_words=0
    total_rank=0
    for run in range(8):
        k=2
        L=2
        sizes=[rng.randint(2,4) for _ in range(k)]
        maps=[[[rng.randrange(sizes[i]) for _ in range(sizes[i])]
               for a in range(L)] for i in range(k)]
        ind={(i,s,a):j for j,(i,s,a) in enumerate(
             (i,s,a) for i in range(k) for s in range(sizes[i]) for a in range(L))}
        T=sum(sizes)+len(ind)
        def vector(w):
            x=[0]*k
            c=[0]*len(ind)
            for a in w:
                for i,s in enumerate(x):
                    c[ind[i,s,a]]+=1
                    x[i]=maps[i][a][s]
            return incidence(x,sizes)+c
        C=[]
        Qw=deque([()])
        while Qw:
            w=Qw.popleft()
            if Matrix([vector(u) for u in C+[w]]).rank()>len(C):
                C.append(w)
                Qw.extend(w+(a,) for a in range(L))
        r=len(C)
        assert max(map(len,C))<=r-1
        H=normal([vector(u) for u in C],T)
        Qw=deque(u+(a,) for u in C for a in range(L))
        while Qw:
            w=Qw.popleft()
            F=normal([vector(u) for u in C+[w]],T)
            if F!=H:
                H=F
                C.append(w)
                Qw.extend(w+(a,) for a in range(L))
        assert len(C)<=r*(1+log2(k**.5+k*r))+1e-8
        assert all(normal([vector(u) for u in C]+[vector(w+(a,))],T)==H
                   for w in C for a in range(L))
        for _ in range(10):
            w=tuple(rng.randrange(L) for j in range(rng.randint(0,90)))
            assert normal([vector(u) for u in C+[w]],T)==H
        total_words+=len(C)
        total_rank+=r
    return total_words,total_rank


def mod2test_rank():
    rng=Random(8199)
    stats=[0,0]
    for rep in range(20):
        d=6
        ranks=(2,2,3)
        k=len(ranks)
        sizes=tuple(2**r for r in ranks)
        cols=[[rng.randrange(n) for j in range(d)] for n in sizes]
        # Signed nonzero Fourier factors of rational laws, plus positive twins.
        A=[]
        B=[]
        for n in sizes:
            e=Q(1,3*n)
            v=[Q(1)]+[e*rng.choice((-1,1)) for _ in range(n-1)]
            a=[sum(z*(-1)**((i&t).bit_count()%2) for i,z in enumerate(v))/n for t in range(n)]
            assert min(a)>0 and sum(a)==1
            A.append(v)
            B.append([Q(1)]+[e]*(n-1))
        if rep%6==0:
            B=A
        def state(w):
            c=[0]*k
            for i in range(k):
                for a,b in zip(w,cols[i]):
                    if a:
                        c[i]^=b
            return c
        def vec(w):
            return incidence(state(w),sizes)
        Ws=finite_test(d,[2]*d,vec,lambda j:sum(sizes),k)
        allw=list(product((0,1),repeat=d))
        def equal(w):
            y=state(w)
            return prod(A[i][s] for i,s in enumerate(y))==prod(B[i][s] for i,s in enumerate(y))
        assert all(map(equal,Ws))==all(map(equal,allw))
        stats[bool(all(map(equal,allw)))]+=1
    return tuple(stats)


if __name__=="__main__":
    print("PASS saturation-vs-rational torsion fixture",even_torsion())
    print("PASS variable-layer and known-mask integer spans",finite_cases())
    print("PASS all-word closure with weights and long fresh words",all_words())
    print("PASS fully given signed Fourier factor comparisons",mod2test_rank())
