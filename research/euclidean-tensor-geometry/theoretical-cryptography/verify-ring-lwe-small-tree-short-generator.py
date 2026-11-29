#!/usr/bin/env python3
"""Finite checks for the known forward-tree simultaneous-generator bound."""
from itertools import product
from random import Random


def rank(rows,q):
    a=[list(r) for r in rows]
    if not a:
        return 0
    k=0
    for i in range(len(a[0])):
        p=next((j for j in range(k,len(a)) if a[j][i]%q),None)
        if p is None:
            continue
        a[k],a[p]=a[p],a[k]
        inv=pow(a[k][i]%q,-1,q)
        for j in range(k+1,len(a)):
            mul=a[j][i]*inv%q
            if mul:
                for h in range(i,len(a[0])):
                    a[j][h]=(a[j][h]-mul*a[k][h])%q
        k+=1
    return k


def mul(a,b,q):
    n=len(a)
    out=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            u=i+j
            out[u%n]+=x*y*(1 if u<n else -1)
    return tuple(x%q for x in out)


def codeword(A,x,q):
    return sum((mul(a,x,q) for a in A),())


def shift_vec(x,n,q):
    return sum(((-x[i+n-1]%q,)+x[i:i+n-1]
                for i in range(0,len(x),n)),())


def basis_vectors(A,q):
    n=len(A[0])
    return [codeword(A,tuple(int(i==j) for j in range(n)),q) for i in range(n)]


def structure_checks():
    rng=Random(11004)
    cases=0
    splits=0
    local_small=0
    for n,q,ell,cnt in ((2,3,2,70),(2,5,3,70),(4,3,2,150),(8,3,3,6)):
        R=tuple(product(range(q),repeat=n))
        N=ell*n
        f=1
        while pow(q,f,2*n)!=1:
            f*=2
        m=n//f
        for _ in range(cnt):
            A=tuple(rng.choice(R) for _ in range(ell))
            G=basis_vectors(A,q)
            r=rank(G,q)
            words={codeword(A,a,q) for a in R}
            assert len(words)==q**r
            all_inputs=list(range(N))
            rng.shuffle(all_inputs)
            w=0
            def cut(C):
                D=[i for i in range(N) if i not in C]
                return rank([tuple(g[i] for i in C) for g in G],q)+rank(
                            [tuple(g[i] for i in D) for g in G],q)-r
            def get_width(C):
                nonlocal w
                w=max(w,cut(C))
                if len(C)>1:
                    h=len(C)//2
                    get_width(C[:h])
                    get_width(C[h:])
            get_width(all_inputs)
            t=1+3*ell*m*w
            def chunks(C):
                if len(C)<=t:
                    return (set(C),)
                h=len(C)//2
                return chunks(C[:h])+chunks(C[h:])
            pieces=chunks(all_inputs)
            S=[a for a in words if any(all(i in P or x==0 for i,x in enumerate(a)) for P in pieces)]
            closure=[]
            for v in S:
                for _ in range(n):
                    closure.append(v)
                    v=shift_vec(v,n,q)
            assert rank(closure,q)==r
            local_small+=len(S)
            # Exact unit generators of each given image, including a degenerate image.
            def serves(v):
                L=[]
                for _ in range(n):
                    L.append(v)
                    v=shift_vec(v,n,q)
                return rank(L,q)==r
            gen=[v for v in words if serves(v)]
            assert gen and min(sum(x!=0 for x in v) for v in gen)<=m*t
            assert r%f==0 and len(gen)==(q**f-1)**(r//f)
            cases+=1
            splits+=len(pieces)
    return cases,splits,local_small


def structured():
    total=0
    for n,q in ((32,3),(64,3),(64,5),(128,7)):
        f=1
        while pow(q,f,2*n)!=1:
            f*=2
        a=(1,)+(0,)*(n-1)
        y=n//2
        b=tuple(int(j==y) for j in range(n))
        G=basis_vectors((a,b),q)
        # Pair each known input with its signed-permutation image.
        ind=[(i,n+(i+y)%n) for i in range(n)]
        for k in range(1,n):
            C=set(sum(ind[:k],()))
            assert rank([tuple(g[i] for i in sorted(C)) for g in G],q)==k
            assert rank([tuple(g[i] for i in range(2*n) if i not in C) for g in G],q)==n-k
            total+=1
        assert n>1+3*2*(n//f)
        assert sum(z!=0 for z in a+b)==2
    return total


if __name__=="__main__":
    print("PASS exact local-closure and uniform-fiber checks:",structure_checks())
    print("PASS nonvacuous structured grouped cuts:",structured())
