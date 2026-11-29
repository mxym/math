#!/usr/bin/env python3
"""Exact grammar span and parse-tree sum-of-squares checks."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

def add(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
@lru_cache(maxsize=20000)
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,s)) for s in zip(*B)) for r in A)
def kr(A,B):
    return tuple(tuple(A[i][j]*B[k][l]
                       for j in range(len(A[0])) for l in range(len(B[0])))
                 for i in range(len(A)) for k in range(len(B)))
def zero(d):return ((0,)*d,)*d
def matset_rank(A):
    M=[list(F(x) for r in a for x in r) for a in A]
    d=0
    if not M:return d
    for j in range(len(M[0])):
        k=next((k for k in range(d,len(M)) if M[k][j]),None)
        if k is None:continue
        M[d],M[k]=M[k],M[d]
        c=M[d][j]
        M[d]=[x/c for x in M[d]]
        for k in range(d+1,len(M)):
            c=M[k][j]
            M[k]=[x-c*y for x,y in zip(M[k],M[d])]
        d+=1
        if d==len(M):break
    return d
def adopt(sets,y,z):return {mul(b,a) for a,b in product(sets[y],sets[z])}
def explicit_finite_semigroup():
    rng=Random(723)
    I=((1,0),(0,1))
    SW=((0,-1),(1,0))
    N=((0,1),(0,0))
    M=((1,0),(0,0))
    letters=[I,SW,N,M,zero(2)]
    Nvars=3
    H=1+Nvars*4
    cases=levels=ranks=decays=0
    for t in range(70):
        terminals=[{a for a in letters if rng.randrange(4)==0} for x in range(Nvars)]
        pairs=[{(y,z) for y,z in product(range(Nvars),repeat=2) if rng.randrange(5)==0}
               for x in range(Nvars)]
        E=[terminals]
        for h in range(2*H):
            E.append([U.union(*(adopt(E[-1],y,z) for y,z in pairs[x]))
                     for x,U in enumerate(terminals)])
        assert E[H]==E[-1]
        W=E[H]
        for h in range(H+1):
            # Independently generate the literal allowed interval.
            if h==0:
                A=E[H]
            else:
                @lru_cache(None)
                def window(x,lo,hi):
                    if lo==0:return E[hi][x]
                    return set().union(*({mul(b,a) for a,b in product(window(y,lo-1,hi-1),E[hi-1][z])}
                                        |{mul(b,a) for a,b in product(E[hi-1][y],window(z,lo-1,hi-1))}
                                         for y,z in pairs[x]))
                A=[window(x,h,H+h) for x in range(Nvars)]
            for x in range(Nvars):
                assert A[x]<=W[x] and matset_rank(A[x])==matset_rank(W[x])
                ranks+=1
            levels+=1
            V=E[H]
            Wn=[set().union(*({mul(b,a) for a,b in product(W[y],V[z])}
                            | {mul(b,a) for a,b in product(V[y],W[z])}
                            for y,z in pairs[x]))
                for x in range(Nvars)]
            if h==H:assert [matset_rank(x) for x in Wn]==[matset_rank(x) for x in W]
            decays+=Wn!=W
            W=Wn
        cases+=1
    return cases,levels,ranks,decays

def direct_tree_tensors():
    rng=Random(111)
    checkpoints=trees=observations=0
    for t in range(60):
        n=2
        def rand_mat():return tuple(tuple(rng.randrange(-2,3) for _ in range(2)) for i in range(2))
        terminals=[[rand_mat()] for i in range(n)]
        pairs=[[(rng.randrange(n),rng.randrange(n))] for i in range(n)]
        observed=[rng.randrange(-2,3) for _ in range(2)]
        seed=tuple((rng.randrange(-2,3),) for _ in range(2))
        T=terminals
        B=[[kr(x,x) for x in z][0] for z in terminals]
        log=[]
        rs=((observed[0],observed[1]),)
        for h in range(4):
            for x in range(n):
                D=zero(4)
                for A in T[x]:D=add(D,kr(A,A))
                assert D==B[x]
                score=sum(mul(mul(rs,A),seed)[0][0]**2 for A in T[x])
                assert score==mul(mul(kr(rs,rs),B[x]),kr(seed,seed))[0][0]
                observations+=1;trees+=len(T[x])
            log.append((T,B))
            B=[add(kr(terminals[x][0],terminals[x][0]),
                   mul(B[pairs[x][0][1]],B[pairs[x][0][0]]))
               for x in range(n)]
            T=[terminals[x]+[mul(b,a) for a,b in product(T[pairs[x][0][0]],T[pairs[x][0][1]])]
               for x in range(n)]
        for lo,hi in ((1,2),(1,3),(2,3)):
            A=sub(log[hi][1][0],log[lo-1][1][0])
            left=mul(mul(kr(rs,rs),A),kr(seed,seed))[0][0]
            direct=sum(mul(mul(rs,M),seed)[0][0]**2 for M in log[hi][0][0])
            direct-=sum(mul(mul(rs,M),seed)[0][0]**2 for M in log[lo-1][0][0])
            assert left==direct and left>=0
            checkpoints+=1
    return checkpoints,trees,observations

if __name__=="__main__":
    print("Finite semigroup panels / height windows / ranks / descending changes:",*explicit_finite_semigroup())
    print("Exact interval sums / derivation matrices / weighted readouts:",*direct_tree_tensors())
