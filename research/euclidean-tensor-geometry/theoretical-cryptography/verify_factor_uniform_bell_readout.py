#!/usr/bin/env python3
"""Exact tests of Bell mixture conditioning, Pauli phases, and triangular programs."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random
from verify_factor_product_magic_width import rr, act

ZERO=(0,0,0,0)
E=tuple(tuple((1 if k<4 else -1) if j==k%4 else 0 for j in range(4)) for k in range(8))
# Amplitudes multiplied by two, in integer ordering a + 2b.
PH=(E[0],(0,1,0,-1),E[2],ZERO)
W=(1,2,1,0)


def plus(V):
    s=[0]*4
    for v in V:
        for i in range(4): s[i]+=v[i]
    return tuple(s)


def mul(a,b):
    return plus(tuple(v*w*t for t in E[(j+k)%8])
                for j,v in enumerate(a) for k,w in enumerate(b) if v and w)


def cj(a):
    return plus(tuple(v*t for t in E[-j%8]) for j,v in enumerate(a) if v)


def sign(a,b):
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    w=a*a-2*b*b
    return ((w>0)-(w<0))*(1 if a>0 else -1)


def powset(v):
    A=[0]
    for x in v: A+=[x^y for y in A]
    return A


def dots(x,y):
    return (x&y).bit_count()%2


def source(m):
    return [(1<<(2*i),3<<(2*i)) for i in range(m)]


def allr(m):
    return product((0,1),repeat=m)


def row_image(A,v):
    return act(A,v)


def weights(m):
    D=[E[0]]
    V=[1]
    for _ in range(m):
        D=[mul(x,t) for t in PH for x in D]
        V=[x*t for t in W for x in V]
    return D,V


def normalize(m,A):
    S=source(m)
    D,V=weights(m)
    c=sum(1<<(2*i) for i in range(m))
    raw=Counter({x:v for x,v in enumerate(V) if v})
    gen=Counter()
    ranks=[]
    for r in allr(m):
        U=[v[a] for v,a in zip(S,r)]
        ranks.append(rr([row_image(A,u) for u in U]))
        gen.update(x^c for x in powset(U))
    assert gen==raw
    center=act(A,c)
    expect=Counter()
    for x,v in raw.items(): expect[act(A,x)]+=v
    d=len(A)
    gotuniform=len(expect)==1<<d and len(set(expect.values()))==1
    assert gotuniform==all(x==d for x in ranks)
    assert Fraction(expect[center],4**m)==sum(Fraction(1,(1<<m)*(1<<r)) for r in ranks)
    return D,V,gotuniform


def exact(m,A,b,f,z,k,D,V):
    out=ZERO
    mass=0
    sq=0
    total=0
    for x,v in enumerate(V):
        if not v or act(A,x)!=b: continue
        mass+=v
        if act(A,x^f)!=b: continue
        sq+=V[x^f]   # reindexing proof of the second-moment bound
        p=mul(mul(D[x],cj(D[x^f])),E[(2*k+4*dots(z,x))%8])
        out=plus((out,p))
        total+=1
    assert sq<=mass
    assert mass==1<<(2*m-len(A))
    a,t,b1,b2=out
    assert b1==0 and b2==-t
    heavy=sum((f>>(2*i))&3 in (1,3) for i in range(m))
    assert sign((1<<(4*m-2*len(A)-heavy))-a*a-2*t*t,-2*a*t)>=0
    return out


def affine_eval(m,A,b,f,z,k):
    if act(A,f): return ZERO
    choices=[]
    mask=0
    for i in range(m):
        t=(f>>(2*i))&3
        if t==0:
            choices.append((([1,0],1),([1,2],1)))  # two unit-mass raw lines
            mask|=1<<i
        else:
            l=[j for j in range(4) if W[j] and W[j^t]]
            assert len(l)==2
            choices.append(((l,0),))
    R=[]
    for d in product(*choices):
        U=[]
        ct=E[2*k]
        e=0
        v=0
        for i,(l,unflipped) in enumerate(d):
            x,y=l
            t=(f>>(2*i))&3
            v|=x<<(2*i)
            u=(x^y)<<(2*i)
            if unflipped:
                a,bits=E[0],E[0]
            else:
                a,bits=mul(PH[x],cj(PH[x^t])),mul(PH[y],cj(PH[y^t]))
            assert bits in (a,tuple(-q for q in a))
            ct=mul(ct,mul(a,E[4*dots(z,x<<(2*i))]))
            e|=((bits!=a)^bool(dots(z,u)))<<i
            U.append(u)
        # All unflipped lines use raw weight one per point, summing the two
        # orientations to the original multiplicities. Flipped coefficients
        # are the exact raw paired amplitudes, so no added normalization.
        cols=[act(A,u) for u in U]
        target=b^act(A,v)
        S=powset(cols)
        a0=sum(((-1)**dots(s,e)) for s,h in enumerate(S) if h==target)
        assert a0==0 or abs(a0)==1<<(m-rr(cols))
        R.append(tuple(a0*c for c in ct))
    return plus(R)


def suite(rng):
    total=0
    no=0
    for m in range(1,6):
        for _ in range(20):
            d=rng.randrange(m+1)
            A=[rng.randrange(1<<(2*m)) for i in range(d)]
            P,W0,ok=normalize(m,A)
            if not ok:
                no+=1
                continue
            b=rng.randrange(1<<d)
            for i in range(7):
                f,z=rng.randrange(1<<(2*m)),rng.randrange(1<<(2*m))
                k=((f&z).bit_count()+2*rng.randrange(2))%4
                assert exact(m,A,b,f,z,k,P,W0)==affine_eval(m,A,b,f,z,k)
                total+=1
    assert no
    # One independent unbiased XX on each pair selects the two light labels.
    m=5
    P,W0,ok=normalize(m,[1<<(2*i) for i in range(m)])
    f=sum(2<<(2*i) for i in range(m))
    val=exact(m,[1<<(2*i) for i in range(m)],0,f,f,m%4,P,W0)
    assert val==(1<<m,0,0,0)
    return total


def compile_program(n,ands,final):
    specs=[(0,1)]*n
    tests=[]
    zs=[1<<j for j in range(n)]
    for x,y in ands:
        X=zs[x]; Y=zs[y]
        i=len(specs)
        specs += [(Y,0),(Y,1)]
        zs.append(1<<i)
        tests.append(((1<<i)|(1<<(i+1))|X,0))
    tests.append((zs[final],1))
    m0=len(specs)
    specs+=tests
    return specs,sum(1<<(m0+j) for j in range(len(tests)))


def program(n,ands,fn):
    specs,O=compile_program(n,ands,fn)
    m=len(specs)
    A=[]; b=0
    for i,(s,t) in enumerate(specs):
        assert s>>i==0
        A.append((1<<(2*i))|sum(1<<(2*j+1) for j in range(i) if s>>j&1))
        b|=(1^t)<<i
    f=0; z=sum(1<<(2*i+1) for i in range(m) if O>>i&1)
    val=0
    for r in range(1<<m):
        out=0; x=0
        for i,(s,t) in enumerate(specs):
            active=t^dots(s,out)
            bit=active&(r>>i&1)
            out|=bit<<i
            x|=(1^active)<<(2*i)|bit<<(2*i+1)
        assert act(A,x)==b
        val+=(-1)**dots(O,out)
    count=0
    for r in range(1<<n):
        out=[r>>i&1 for i in range(n)]
        for i,j in ands: out.append(out[i]&out[j])
        count+=out[fn]
    assert Fraction(val,1<<m)==Fraction(count,1<<(n+len(ands)))
    if m<=7:
        P,W0,ok=normalize(m,A)
        assert ok
        num=exact(m,A,b,f,z,0,P,W0)
        assert Fraction(num[0],1<<m)==Fraction(count,1<<(n+len(ands)))
        assert num[1:]==(0,0,0)


def main():
    exacts=suite(Random(251))
    for n,G,t in [(1,[],0),(2,[(0,1)],2),(3,[(0,1),(3,2)],4),
                  (3,[(0,2),(0,1),(3,4)],5)]:
        program(n,G,t)
    print(f"PASS {exacts} arbitrary exact Pauli readouts; many light flips; four uniform counting programs")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
