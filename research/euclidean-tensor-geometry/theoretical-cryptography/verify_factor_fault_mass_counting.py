#!/usr/bin/env python3
"""Literal gate verification of the physical squared-mass reduction."""
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")

def build(n,Q):
    C=[];h=0;raw=[];tags=[]
    e=1+n+len(Q)
    def H(i):
        nonlocal h
        h+=1
        C.append(("H",i))
        return h-1
    H(0) # probe, always mask bit 0
    for i in range(1,n+1):
        raw.append(H(i));H(i)
    for j in range(len(Q)):H(1+n+j)
    for j,P in enumerate(Q):
        q=1+n+j
        for t in sorted(P):
            R=[i+1 for i in range(n) if t>>i&1]
            if len(R)<2:
                C.append(("D",0,q,*R))
                continue
            r,s=R
            H(e);C.append(("D",0,r,e));b=H(e)
            C.append(("D",e,q,s))
            H(e);C.append(("D",0,r,e));H(e)
            tags.append((b,r-1))
            e+=1
    H(0)
    return C,h,raw,tags

def eval_system(Q,r):
    return all(not sum(r&t==t for t in P)%2 for P in Q)

def exact(C,w):
    A={0:1};h=0
    for g in C:
        if g[0]=="H":
            A=V.had(A,g[1],w>>h&1)
            h+=1
        else:
            A={y:c*t for x,c in A.items() for y,t in [V.monomial(x,g)]}
    m=sum(c*c*V.sgn(y&1) for y,c in A.items())
    assert m%(1<<h)==0
    return m//(1<<h)

def predicted(Q,w,raw,tags):
    r=sum((w>>a&1)<<i for i,a in enumerate(raw))
    s=(w&1)^sum((w>>b&1)*(r>>j&1) for b,j in tags)
    return V.sgn(s&1) if eval_system(Q,r) else 0

def fwht(A):
    L=list(A);k=1
    while k<len(L):
        for s in range(0,len(L),2*k):
            for i in range(s,s+k):
                a,b=L[i],L[i+k]
                L[i]=a+b;L[i+k]=a-b
        k*=2
    return L

def full():
    fullcases=[(2,[{3}]),(2,[{0,1},{2}]),(0,[{0}]),(1,[])]
    ntests=0
    for n,Q in fullcases:
        C,h,raw,tags=build(n,Q)
        K=1<<h
        A=[exact(C,w) for w in range(K)]
        assert A==[predicted(Q,w,raw,tags) for w in range(K)]
        ntests+=K
        W=fwht(A)
        assert set(W[::2])=={0}
        count=sum(eval_system(Q,r) for r in range(1<<n))
        assert F(sum(g*g for g in A),K)==F(count,1<<n)
        assert F(sum(a*a for a in W[1::2]),K*K)==F(count,1<<n)
    return ntests

def samples():
    rng=Random(208003)
    checked=zero=0
    for _ in range(125):
        n=rng.randrange(1,6);m=rng.randrange(1,5)
        terms=[z for z in range(1<<n) if z.bit_count()<=2]
        Q=[{t for t in terms if rng.randrange(5)==0} for j in range(m)]
        C,h,raw,tags=build(n,Q)
        for w in [0]+[rng.randrange(1<<h) for _ in range(11)]:
            assert exact(C,w)==predicted(Q,w,raw,tags)
            checked+=1
        if all(0 not in P for P in Q):
            assert exact(C,0)==1
            zero+=1
    return checked,zero

def branch_prog(n,d,v,λ,steps):
    # Each emitted update is (input condition or None, source bit, target bit).
    # Allow noninvertible strategy via fresh-zero target blocks in the caller.
    C=[];H=0;raw=[]
    def had(i):
        nonlocal H
        C.append(("H",i));H+=1
    had(0)
    for i in range(n):
        raw.append(H);had(i+1);had(i+1)
    q=n+1
    had(q)
    shift=n+2
    init=[("C",0,shift+j) for j in range(d) if v>>j&1]
    def update(t):
        r,i,j=t
        if r is None:
            C.append(("C",shift+i,shift+j));return
        had(shift+j)
        C.append(("D",r+1,shift+i,shift+j))
        had(shift+j)
    C.extend(init)
    for t in steps:update(t)
    C.extend(("D",q,shift+j) for j in range(d) if λ>>j&1)
    for t in reversed(steps):update(t)
    C.extend(reversed(init))
    had(0)
    return C,H,raw

def programs():
    rng=Random(208082)
    total=fourier=0
    for j in range(80):
        n=rng.randrange(1,5)
        width=rng.randrange(2,5)
        v=1<<rng.randrange(width)
        if j%2:
            # Nonpermutation transition, fresh output block.
            k=rng.randrange(1,4);d=(k+1)*width
            λ=rng.randrange(1,1<<width)<<(k*width)
            steps=[]
            for a in range(k):
                for z in range(width):
                    b0,b1=rng.randrange(width),rng.randrange(width)
                    test=rng.randrange(n)
                    i=a*width+z
                    p=(a+1)*width+b0
                    q=(a+1)*width+b1
                    steps.append((None,i,p))
                    if p!=q:steps.extend([(test,i,p),(test,i,q)])
        else:
            d=width
            λ=rng.randrange(1,1<<d)
            steps=[(None,*rng.sample(range(d),2)) if i%3==0
                   else (rng.randrange(n),*rng.sample(range(d),2))
                   for i in range(rng.randrange(1,13))]
        C,H,raw=branch_prog(n,d,v,λ,steps)
        def target(r):
            t=v
            for a,i,b in steps:
                if a is None or r>>a&1:
                    t^=(t>>i&1)<<b
            return (t&λ).bit_count()%2==0
        for w in [0]+[rng.randrange(1<<H) for _ in range(23)]:
            r=sum((w>>a&1)<<i for i,a in enumerate(raw))
            y=exact(C,w)
            assert y*y==target(r)
            assert exact(C,w^1)==-y
            total+=1
        if H<=12:
            K=1<<H
            W=fwht([exact(C,w) for w in range(K)])
            mean=F(sum(a*a for a in W[1::2]),K*K)
            assert not any(W[::2]) and mean==F(sum(target(r) for r in range(1<<n)),1<<n)
            fourier+=1
    return total,fourier

if __name__=="__main__":
    print("PASS fully enumerated mask outputs/FWHT:",full(),"; varied masks/noiseless +1:",samples(),"; branching-program masks/exhaustive cases:",programs())
