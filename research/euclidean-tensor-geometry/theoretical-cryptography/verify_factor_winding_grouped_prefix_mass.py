#!/usr/bin/env python3
"""Exact Gaussian-integer check of grouped maps and double tree contractions."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")
zero=(0,0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def cj(a):
    return a[0],-a[1]


def total(xs):
    a=zero
    for x in xs:
        a=add(a,x)
    return a


rng=Random(20261129)
choices=[zero,zero,zero,(1,0),(-1,0),(0,1),(0,-1)]


def build(sites,flags,dim):
    if len(sites)==1:
        q=sites[0]
        raw=[[rng.choice(choices) for _ in range(dim)] for _ in range(4 if flags[q] else 2)]
        if flags[q]:
            # Encode output alphabet 0,+1,-1 as 0,1,2 internally.
            # Raw integers 0..3 correspond to ket first, bra second.
            local=[[add(raw[0][k],raw[3][k]) for k in range(dim)],raw[2],raw[1]]
        else:
            local=raw
        return dim,q,local
    sep=rng.randrange(1,len(sites))
    L,R=(build(I,flags,rng.randrange(1,4)) for I in (sites[:sep],sites[sep:]))
    t=[[[rng.choice(choices) for j in range(R[0])] for i in range(L[0])] for _ in range(dim)]
    return dim,L,R,t


def vec(T,assignment):
    if len(T)==3:
        return T[2][assignment[T[1]]]
    d,L,R,E=T
    a,b=vec(L,assignment),vec(R,assignment)
    return [total(mul(mul(x,y),E[k][i][j]) for i,x in enumerate(a) for j,y in enumerate(b)) for k in range(d)]


def grams(T,assignment):
    if len(T)==3:
        d,q,A=T
        vals=(assignment[q],) if q in assignment else range(len(A))
        return [[total(mul(A[v][i],cj(A[v][j])) for v in vals) for j in range(d)] for i in range(d)]
    d,L,R,E=T
    A,B=grams(L,assignment),grams(R,assignment)
    inds=list(product(range(L[0]),range(R[0])))
    return [[total(mul(mul(E[k][i][j],cj(E[l][ii][jj])),mul(A[i][ii],B[j][jj]))
                   for (i,j),(ii,jj) in product(inds,repeat=2))
             for l in range(d)] for k in range(d)]


def mag(a):
    return a[0]**2+a[1]**2


def grab(T,order,alph,threshold,cap):
    out={}
    visits=0
    by_depth=[0]*(len(order)+1)
    def rec(pre):
        nonlocal visits
        visits+=1
        m,imag=grams(T,dict(zip(order,pre)))[0][0]
        assert imag==0
        if m<threshold or m==0:
            return False
        by_depth[len(pre)]+=1
        if len(pre)==len(order):
            a=vec(T,dict(zip(order,pre)))[0]
            assert mag(a)==m
            out[pre]=a
            return len(out)>cap
        for v in range(alph[order[len(pre)]]):
            if rec(pre+(v,)):
                return True
        return False
    overflow=rec(())
    return out,overflow,visits,by_depth


count=0
for rep in range(80):
    n=rng.randrange(1,6)
    flags=[rng.randrange(2) for _ in range(n)]
    order1=list(range(n))
    rng.shuffle(order1)
    T=build(order1,flags,1)
    order=list(range(n))
    rng.shuffle(order)
    alph=[3 if flags[q] else 2 for q in range(n)]
    allvec={a:vec(T,dict(zip(order,a)))[0] for a in product(*(range(alph[q]) for q in order))}
    expected={a:z for a,z in allvec.items() if z!=zero}
    expected_mass={}
    for a,z in allvec.items():
        for d in range(n+1):
            expected_mass[a[:d]]=expected_mass.get(a[:d],0)+mag(z)
    for pre,p in expected_mass.items():
        assert grams(T,dict(zip(order,pre)))[0][0]==(p,0)
        count+=1
    for cap in (0,3,len(expected)):
        out,overflow,visits,width=grab(T,order,alph,1,cap)
        assert overflow==(len(expected)>cap)
        assert out==dict(list(expected.items())[:min(len(expected),cap+1)])
        assert visits<=1+3*n*(cap+1)+3
    for threshold in (1,3,7):
        got,overflow,_,width=grab(T,order,alph,threshold,len(expected))
        assert not overflow and got=={a:z for a,z in expected.items() if mag(z)>=threshold}
        assert all(x<=expected_mass[()]//threshold for x in width)

# A local test distinguishing coherent summation from an incoherent mass merge.
a=(0,1)
b=(0,-1)
assert add(a,b)==zero and mag(a)+mag(b)==2
print(80,"independent small grouped trees;",count,"exact prefix masses and searches; PASS")
