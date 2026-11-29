#!/usr/bin/env python3
"""Exact tree-instrument tolerances and singleton interpolation."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def zero(n):
    return tuple(tuple(Q(0) for _ in range(n)) for _ in range(n))


def add(A,B):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))


def scale(a,A):
    return tuple(tuple(a*x for x in r) for r in A)


def trans(A):
    return tuple(zip(*A))


def mm(A,B):
    Bt=trans(B)
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in Bt) for r in A)


def tensor(A,B):
    return tuple(tuple(x*y for x in r for y in s) for r in A for s in B)


def psd(A):
    if not A:
        return True
    if A[0][0]<0:
        return False
    if A[0][0]==0:
        return not any(A[0]) and psd(tuple(r[1:] for r in A[1:]))
    w=A[0]
    return psd(tuple(tuple(A[i][j]-w[i]*w[j]/w[0] for j in range(1,len(A)))
                     for i in range(1,len(A))))


def le(A,B):
    return psd(add(B,scale(-1,A)))


def apply(A,ks):
    n=len(ks[0])
    s=zero(n)
    for K in ks:
        s=add(s,mm(mm(K,A),trans(K)))
    return s


def total(d,n):
    A=zero(n)
    for u in d.values():
        A=add(A,u)
    return A


def agg(V,C,mode):
    n,desc=V
    out={}
    for a,w,ks in desc:
        for seq in product(*(D.items() for D in C)):
            if mode==0:
                b=w
                for l,u in seq:
                    b^=l
            else:
                # Multiply in S_3; separate injectivity survives
                # noncommutativity and fixed insertion of local label.
                b=w
                for l,u in seq:
                    b=tuple(b[i] for i in l)
            p=((Q(1),),)
            for _,U in seq:
                p=tensor(p,U)
            out[b]=add(out.get(b,zero(n)),apply(p,ks))
    return out


def walk(T,tau,mode):
    V,Ts=T
    n,_=V
    ans=[walk(S,tau,mode) for S in Ts]
    exact=agg(V,[x[0] for x in ans],mode)
    approx=agg(V,[x[1] for x in ans],mode)
    sigma=total(exact,n)
    e=tau*(1+sum(x[2] for x in ans))
    approx={b:R for b,R in approx.items() if not le(R,scale(tau,sigma))}
    counts=1+sum(x[2] for x in ans)
    for b,R in exact.items():
        P=approx.get(b,zero(n))
        assert le(P,R) and le(add(R,scale(-1,P)),scale(e,sigma))
    assert len(approx)<n/tau
    return exact,approx,counts


def draw(rng,depth,mode,spike=False):
    n=rng.randrange(1,3)
    children=[draw(rng,depth-1,mode) for _ in range(rng.randrange(1,3))] if depth else []
    dim=1
    for (k,_),_ in children:
        dim*=k
    desc=[]
    for a in range(rng.randrange(2,4)):
        if mode==0:
            b=rng.randrange(0,16)
        else:
            b=tuple(rng.sample(range(3),3))
        ks=[]
        for _ in range(rng.randrange(1,3)):
            k=tuple(tuple(Q(rng.randrange(-3,4),rng.choice((1,2,3)))*
                          (Q(2)**(120*(-1 if i else 1)) if spike else 1)
                          for j in range(dim)) for i in range(n))
            ks.append(k)
        desc.append((a,b,ks))
    return (n,desc),children


def positive(A,v):
    return sum(v[i]*A[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))


def exact_replicas(A,target,n):
    C=[0]*(n+1)
    for x in range(1<<n):
        if tuple((x&r).bit_count()&1 for r in A)==target:
            C[x.bit_count()]+=1
    # Product law with (3/5,4/5) amplitudes. Expand replica assignments
    # explicitly for n=3, then recover the signed-weight coefficients.
    data=[]
    p=Q(9,25)
    for t in range(1,n+2):
        total=0
        for bits in range(1<<(n*t)):
            x=bits&((1<<n)-1)
            if any(((bits>>(i*n))&((1<<n)-1))!=x for i in range(1,t)):
                continue
            if tuple((x&r).bit_count()&1 for r in A)!=target:
                continue
            j=bits.bit_count()
            total+=p**j*(1-p)**(t*n-j)
        z=(p/(1-p))**t
        data.append([z**j for j in range(n+1)]+[total/(1-p)**(n*t)])
    for i in range(n+1):
        k=next(k for k in range(i,n+1) if data[k][i])
        data[k],data[i]=data[i],data[k]
        t=data[i][i]; data[i]=[x/t for x in data[i]]
        for k,row in enumerate(data):
            if k==i:
                continue
            data[k]=[a-row[i]*b for a,b in zip(row,data[i])]
    assert [row[-1] for row in data]==C


def main():
    rng=Random(613279)
    cases=0; root_checks=0
    for mode in range(2):
        for i in range(26):
            T=draw(rng,i%4,mode,spike=(i%3==0))
            tau=Q(1,rng.randrange(20,70))
            exact,approx,count=walk(T,tau,mode)
            n=T[0][0]
            sigma=total(exact,n)
            v=tuple(Q(rng.randrange(-3,4),1<<160) for _ in range(n))
            z=positive(sigma,v)
            if z:
                for b,R in exact.items():
                    r=positive(approx.get(b,zero(n)),v)
                    p=positive(R,v)
                    assert 0<=p-r<=tau*count*z
                    root_checks+=1
            cases+=1
    for i in range(16):
        A=[rng.randrange(1,8) for _ in range(3)]
        target=tuple(rng.randrange(2) for _ in range(3))
        exact_replicas(A,target,3)
    print("PASS trees=%d, normalized root labels=%d, replica interpolations=16"
          %(cases,root_checks))


if __name__=="__main__":
    main()
