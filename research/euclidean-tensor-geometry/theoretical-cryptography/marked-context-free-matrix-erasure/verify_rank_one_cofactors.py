#!/usr/bin/env python3
"""Independent exact controls for endpoint normalization and cofactors."""
from itertools import product
from random import Random

def mul(A,B,q,n):
    return tuple(sum(A[i*n+k]*B[k*n+j] for k in range(n))%q
                 for i in range(n) for j in range(n))

def apply(A,v,q,n):
    return tuple(sum(A[i*n+j]*v[j] for j in range(n))%q for i in range(n))

def wr(A,n,q):
    work=[list(A[i*n:(i+1)*n]) for i in range(n)]
    k=0
    for j in range(n):
        i=next((i for i in range(k,n) if work[i][j]),None)
        if i is None:
            continue
        work[k],work[i]=work[i],work[k]
        a=pow(work[k][j],-1,q)
        work[k]=[x*a%q for x in work[k]]
        for i in range(k+1,n):
            a=work[i][j]
            work[i]=[(x-a*y)%q for x,y in zip(work[i],work[k])]
        k+=1
    return k

def dot(u,v,q):
    return sum(a*b for a,b in zip(u,v))%q

def outer(u,v,q):
    return tuple(a*b%q for a in u for b in v)

def normal(M,q):
    a=next((c for c in M if c),None)
    return tuple(c*pow(a,-1,q)%q for c in M) if a is not None else M

def split1(M,q):
    a=next(i for i in range(4) if M[i])
    i,j=divmod(a,2)
    u=tuple(M[k*2+j] for k in range(2))
    v=tuple(M[i*2+k]*pow(M[a],-1,q)%q for k in range(2))
    assert outer(u,v,q)==M
    return u,v

def basis4(mats,q):
    out=[]
    space={(0,0,0,0)}
    for A in mats:
        if A not in space:
            out.append(A)
            space={tuple((x+t*y)%q for x,y in zip(B,A))
                   for B in space for t in range(q)}
    return out

rng=Random(19890302)
counts=[]
for q in (2,3):
    all2=list(product(range(q),repeat=4))
    all1=[A for A in all2 if wr(A,2,q)==1]
    fact={A:split1(A,q) for A in all1}
    inv=[A for A in all2 if wr(A,2,q)==2]
    pair_count=0
    erased_count=0
    for a,b in product(all1,repeat=2):
        u,v=fact[a]
        x,y=fact[b]
        L,R=rng.choice(inv),rng.choice(inv)
        LB=apply(L,u,q,2)
        RB=tuple(sum(y[i]*R[2*i+j] for i in range(2))%q for j in range(2))
        Y=outer(LB,RB,q)
        middle=rng.sample(all2,min(len(all2),6))
        B=basis4(middle,q)
        exact=set()
        for M in middle:
            t=dot(v,apply(M,x,q,2),q)
            actual=mul(mul(mul(mul(L,a,q,2),M,q,2),b,q,2),R,q,2)
            assert actual==tuple(t*c%q for c in Y)
            if any(actual):
                exact.add(normal(actual,q))
            pair_count+=1
        companion={normal(Y,q) for M in B if dot(v,apply(M,x,q,2),q)}
        assert exact==companion
        erased_count+=len(middle)-len(B)
    assert erased_count>0
    counts.append((q,len(all1),pair_count,erased_count))
print("rank-one panels:", *counts)

def wedge2(A,q):
    pairs=((0,1),(0,2),(1,2))
    at=lambda i,j:A[3*i+j]
    return tuple((at(i,u)*at(j,v)-at(i,v)*at(j,u))%q
                 for i,j in pairs for u,v in pairs)

all3=list(product(range(2),repeat=9))
ranks=[0]*4
for A in all3:
    r=wr(A,3,2)
    ranks[r]+=1
    assert wr(wedge2(A,2),3,2)==r*(r-1)//2
for _ in range(2304):
    A=rng.choice(all3)
    B=rng.choice(all3)
    assert wedge2(mul(A,B,2,3),2)==mul(wedge2(A,2),wedge2(B,2),2,3)
stable_count=0
unstable_count=0
for A in all3:
    X=mul(A,A,2,3)
    if wr(A,3,2)==wr(X,3,2):
        stable_count+=1
        seen=set()
        while X not in seen and X!=A:
            seen.add(X)
            X=mul(X,A,2,3)
        assert X==A
    else:
        unstable_count+=1
        seen=set()
        while X not in seen:
            assert X!=A
            seen.add(X)
            X=mul(X,A,2,3)
print("cofactors and stable powers:", ranks, 2304, stable_count, unstable_count)

def code(w):
    return (3**len(w),sum(v*3**i for i,v in enumerate(w)))
ws=[w for i in range(7) for w in product((1,2),repeat=i)]
assert len(set(map(code,ws)))==len(ws)
for x,y in product(ws,repeat=2):
    a,b=code(x)
    c,d=code(y)
    assert code(x+y)==(a*c,b+a*d)
print("equality-guard encoding:", len(ws), len(ws)**2)
