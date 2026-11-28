#!/usr/bin/env python3
"""Generated finite checks for nonvanishing local Fourier products."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random


def pts(p,d):
    return list(product(range(p),repeat=d))


def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p


def add(a,b,p):
    return tuple((x+y)%p for x,y in zip(a,b))


def sub(a,b,p):
    return tuple((x-y)%p for x,y in zip(a,b))


def seqmat(cols,y,p):
    return tuple(dot(v,y,p) for v in zip(*cols))


def root(p,j):
    a=[Q(0)]*p
    a[j%p]=Q(1)
    return tuple(x-a[-1] for x in a[:-1])


def plus(p,A,B):
    return tuple(a+b for a,b in zip(A,B))


def times(p,A,B):
    v=[Q(0)]*p
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            v[(i+j)%p]+=a*b
    return tuple(x-v[-1] for x in v[:-1])


def sca(c,A):
    return tuple(c*x for x in A)


def conj(p,A):
    u=tuple(Q(0) for _ in A)
    for i,a in enumerate(A):
        u=plus(p,u,sca(a,root(p,-i)))
    return u


def trans(p,law,r):
    ps=pts(p,r)
    out={}
    for a in ps:
        val=tuple(Q(0) for _ in range(p-1))
        for y,w in law.items():
            val=plus(p,val,sca(w,root(p,dot(a,y,p))))
        out[a]=val
    return out


def inverse(p,f,r):
    ps=pts(p,r)
    out={}
    for a in ps:
        v=tuple(Q(0) for _ in range(p-1))
        for x,z in f.items():
            v=plus(p,v,times(p,z,root(p,-dot(a,x,p))))
        assert all(x==0 for x in v[1:])
        out[a]=v[0]/len(ps)
    assert min(out.values())>=0 and sum(out.values())==1
    return out


def projection(cols,x,p):
    return tuple(dot(c,x,p) for c in cols)


def spec(p,fs,b,a):
    v=root(p,dot(b,a,p))
    for cols,law,hat in fs:
        v=times(p,v,hat[projection(cols,a,p)])
    return v


def dense(p,fs,b):
    P={b:Q(1)}
    for cols,law,hat in fs:
        Qp=defaultdict(Q)
        for u,s in P.items():
            for x,t in law.items():
                Qp[add(u,seqmat(cols,x,p),p)]+=s*t
        P=Qp
    return dict((u,s) for u,s in P.items() if s)


def restricted(p,d,cols,diff):
    O={tuple(j*v%p for v in diff) for j in range(p)}
    for C in cols:
        O.update(seqmat(C,a,p) for a in pts(p,len(C)))
    pairs=[sub(a,b,p) for a,b in combinations(O,2)]
    W={(0,)*d}
    while pairs:
        w=[]
        orig=len(pairs)
        for j in range(d):
            # Minimize the conditional collision count x p.
            def count(b):
                return sum(1 if any(v[j+1:]) else p*(dot(v[:j+1],w+[b],p)==0)
                           for v in pairs)
            w.append(min(range(p),key=count))
        pairs=[v for v in pairs if not dot(v,w,p)]
        assert len(pairs)*p<=orig
        W={add(x,tuple(t*j%p for t in w),p) for x in W for j in range(p)}
    assert len({tuple(dot(x,a,p) for a in W) for x in O})==len(O)
    assert len(W)<=p*p*max(1,len(O)**2)
    return W


def phase_table(p,r,rng,real=False,plain=False):
    e=Q(1,5*p**r)
    f={}
    for x in pts(p,r):
        j=next((j for j,k in enumerate(x) if k),None)
        if j is None:
            f[x]=root(p,0)
            continue
        k=x[j]
        y=tuple(k1*pow(k,-1,p)%p for k1 in x)
        if y!=x:
            continue
        h=0 if real or plain else rng.randrange(p)
        s=1 if plain or not real else rng.choice((-1,1))
        for n in range(1,p):
            f[tuple(v*n%p for v in x)]=sca(e*s,root(p,n*h))
    return inverse(p,f,r),f


def inputs(p,d,r,rng,mode):
    S=pts(p,d)
    C=[]
    while len(C)<r:
        c=rng.choice(S)
        if c==(0,)*d:
            continue
        if not C or c not in {seqmat(C,j,p) for j in pts(p,len(C))}:
            C.append(c)
    if mode:
        law,hat=phase_table(p,r,rng,real=(mode==1),plain=(mode==3))
    else:
        n=p**r
        probabilities=[rng.randrange(1,8) for _ in range(n)]
        probabilities[0]+=sum(probabilities)
        law={x:Q(v,sum(probabilities)) for x,v in zip(pts(p,r),probabilities)}
        hat=trans(p,law,r)
    assert hat==trans(p,law,r) and all(any(x) for x in hat.values())
    return C,law,hat


def convolution_trials():
    rng=Random(181)
    found=0
    calls=0
    for p,d in ((2,5),(3,4),(5,3)):
        S=pts(p,d)
        for rep in range(36):
            mode=rep%4
            F=[inputs(p,d,rng.choice((1,2)),rng,mode) for _ in range(rng.randrange(1,4))]
            G=[inputs(p,d,rng.choice((1,2)),rng,mode) for _ in range(rng.randrange(1,4))]
            b=rng.choice(S)
            c=rng.choice(S)
            if rep%9==0:
                G=F[::-1]
                c=b
            elif rep%7==0:
                G=[(A,*phase_table(p,len(A),rng,plain=True)) for A,_,_ in F]
                c=b
            sf={x:spec(p,F,b,x) for x in S}
            sg={x:spec(p,G,c,x) for x in S}
            unequal={x for x in S if sf[x]!=sg[x]}
            assert bool(unequal)==(dense(p,F,b)!=dense(p,G,c))
            T=p+sum(p**len(C) for C,law,hat in F+G)
            W=restricted(p,d,[C for C,law,hat in F+G],sub(b,c,p))
            k=(p-1)*max(len(C) for C,law,hat in F+G)
            ball={x for x in S if sum(y!=0 for y in x)<=k}
            if unequal:
                assert len(unequal)*T>=len(S) and unequal&(W|ball)
                found+=1
                if mode==3 or (mode==1 and p%2):
                    assert unequal&W or b!=c
            mag={x for x in S if times(p,sf[x],conj(p,sf[x]))!=times(p,sg[x],conj(p,sg[x]))}
            assert bool(mag)==bool(mag&W)
            calls+=len(W)
    return found,calls


def prime_phase_degree():
    rng=Random(9)
    n=0
    for p,d in ((2,8),(3,5)):
        S=pts(p,d)
        deg=2*(p-1)
        for rep in range(120):
            tables=[(rng.choice(S),rng.choice(S),
                     dict((a,rng.randrange(p)) for a in pts(p,2)))
                    for _ in range(1+rep%5)]
            U={x for x in S if sum(h[dot(x,u,p),dot(x,v,p)] for u,v,h in tables)%p}
            if U:
                assert len(U)*p*p>=len(S)
                assert any(sum(y!=0 for y in x)<=deg for x in U)
                n+=1
    return n


if __name__=="__main__":
    print("PASS full rational convolution, sparse restrictions and exact characters",convolution_trials())
    print("PASS prime-field low-degree phase density fixtures",prime_phase_degree())
