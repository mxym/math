#!/usr/bin/env python3
"""Normal-mode finite checks of functional Gaussian path elimination."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

if not __debug__: raise RuntimeError("Run without -O")

def parity(x):
    return x.bit_count() & 1

def span(bas):
    ans=[0]
    for v in bas: ans += [w^v for w in ans]
    return ans

def rank(rows):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    return len(B)

def ker(rows,n):
    B={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in B: B[k]=x; break
            x^=B[k]
    ans=[]
    for j in range(n):
        if j in B: continue
        x=1<<j
        for i in sorted(B):
            x|=parity(B[i]&x)<<i
        assert not any((a&x).bit_count()&1 for a in rows)
        ans.append(x)
    assert len(ans)+len(B)==n
    return ans

def pull(b,x):
    a=0
    for j,v in enumerate(b):
        if x>>j&1:a^=v
    return a

def vanish(T,V):
    return not any(T(*p) for p in combinations(V,3))

def get_rows(T,V,v):
    return [sum(T(v,x,y)<<j for j,y in enumerate(V)) for x in V]

def extend(b,n,src=None):
    B=b[:]
    src=([1<<i for i in range(n)] if src is None else src)
    L=[]
    for v in src:
        if rank(B+[v])>len(B):
            B.append(v)
            L.append(v)
    return L

def bfun(f,u,v):
    return f(u)^f(v)^f(u^v)^f(0)

def tfun(f,u,v,w):
    return bfun(f,u,v)^f(w)^f(w^u)^f(w^v)^f(w^u^v)

def fiber_checks():
    rng=Random(199037)
    solved=gauss=leftover=0
    for _ in range(190):
        n=rng.randrange(2,10)
        z=rng.randrange(0,n+1)
        while True:
            L=[rng.randrange(1,1<<n) for _ in range(n)]
            if rank(L)==n: break
        axes=[1<<j for j in range(n)]
        Z=L[:z]
        masks=[]
        for j in range(4):
            for p in combinations(range(n),j):
                c=sum(1<<i for i in p)
                if j==3 and (c&((1<<z)-1)).bit_count()>1: continue
                if rng.getrandbits(1): masks.append(c)
        f0=[sum(a&m==m for m in masks)&1 for a in range(1<<n)]
        fx={pull(L,a):v for a,v in enumerate(f0)}
        f=fx.__getitem__
        for u,v in combinations(Z,2):
            assert all(tfun(f,u,v,w)==0 for w in axes)
        B=[sum(bfun(f,u,v)<<j for j,v in enumerate(Z)) for u in Z]
        R=[pull(Z,a) for a in ker(B,z)]
        E=extend(R,n,Z)
        r=len(E)//2
        assert len(E)==2*r
        Crows=[sum(tfun(f,u,y,w)<<j for j,y in enumerate(axes)) for u in R for w in axes]
        C=ker(Crows,n)
        braid=lambda y:sum(bfun(f,u,y)<<i for i,u in enumerate(R))
        for u in Z: assert braid(u)==0
        Y=[]
        for y in C:
            if rank([braid(v) for v in Y+[y]])>len(Y): Y.append(y)
        k=len(Y)
        assert rank(Z+Y)==z+k
        X=extend(Z+Y,n)
        Rspan,Espan=span(R),span(E)
        q=lambda z:f(z)^f(0)
        char=lambda b:1-2*b
        G=sum(char(q(e)) for e in Espan)
        assert abs(G)==1<<r
        V=sum(char(v) for v in fx.values())
        qR=sum(q(u)<<i for i,u in enumerate(R))
        fold=0
        for x in span(X):
            ell=lambda u:bfun(f,u,x)
            target=qR^sum(ell(u)<<i for i,u in enumerate(R))
            ys=[y for y in span(Y) if braid(y)==target]
            assert len(ys)<=1
            if not ys: continue
            b=x^ys[0]
            e0=[e for e in Espan if all(bfun(f,e,w)==bfun(f,b,w) for w in E)]
            assert len(e0)==1
            fold+=char(f(b)^q(e0[0]))
        assert V==(G<<len(R))*fold
        solved+=k
        gauss+=r
        leftover+=len(R)-k
    assert solved and gauss and leftover
    return solved,gauss,leftover

def quantum(d,xi):
    # Explicit ordered circuit. State entries are exact integer numerators:
    # a Hadamard replaces denominator by the old denominator times sqrt(2).
    amp={0:1}
    steps=0
    def h(k):
        nonlocal amp,steps
        bit=1<<k
        a2=defaultdict(int)
        for i,a in amp.items():
            low=i&~bit
            a2[low]+=a
            a2[low|bit]+=a*(1 if low==i else -1)
        amp={i:a for i,a in a2.items() if a}
        steps+=1
    def cnot(i,j):
        nonlocal amp
        amp={x^(((x>>i)&1)<<j):a for x,a in amp.items()}
    def ccz(i,j,k):
        nonlocal amp
        B=(1<<i)|(1<<j)|(1<<k)
        amp={x:a if x&B!=B else -a for x,a in amp.items()}
    def tof(i,j,k):
        h(k); ccz(i,j,k); h(k)
    flag=9*d
    for i in range(5*d): h(i)
    h(flag)
    for j in range(d):
        a,b,c,e1,e2=range(5*j,5*j+5)
        y1,y2,y3,w=[5*d+k*d+j for k in range(4)]
        tof(a,b,y1)
        cnot(a,b)
        tof(b,c,y2)
        cnot(a,b)
        tof(e1,e2,y3)
        tof(y1,y2,w)
    for i,j in product(range(d),repeat=2):
        if xi[i]>>j&1: ccz(flag,8*d+i,7*d+j)
    h(flag)
    assert steps==13*d+2
    assert sum(a*a for a in amp.values())==1<<steps
    assert all(not (x>>flag&1) for x in amp)
    return len(amp)

def pre_post():
    s0=s1=0
    for x in range(1<<5):
        a,b,c,d,e=[x>>i&1 for i in range(5)]
        g=(a*b)+(((a^b)*c)<<1)+((d*e)<<2)
        for y in range(8):
            y1,y2,y3=[y>>i&1 for i in range(3)]
            for u in range(8):
                s1+=1-2*(parity(u&(y^g))^(y1*y2*y3))
                for w,v in product(range(2),repeat=2):
                    s0+=1-2*(parity(u&(y^g))^(v*(w^(y1*y2)))^(w*y3))
    assert s0==(1<<9) and s1==(1<<8)
    return 2

def subspaces(n):
    # Independent breadth-first span sets in each dimension.
    S={frozenset([0])}
    while S:
        yield from S
        S={a|frozenset(x^v for x in a) for a in S for v in range(1<<n) if v not in a}

def geometry():
    def f5(x):
        a,u,b,v,c=[x>>i&1 for i in range(5)]
        return (a*((u*b)^(v*c)))^(u*b)
    def f3(x):
        return int(x==7)
    totals=[]
    for n,f in [(5,f5),(3,f3)]:
        count=0
        V=[1<<j for j in range(n)]
        assert not ker([sum(tfun(f,u,v,w)<<j for j,u in enumerate(V))
                        for v,w in combinations(V,2)],n)
        for W in subspaces(n):
            if any(tfun(f,u,v,w) for u,v in combinations(W,2) for w in V):
                continue
            if n==3 or any(u&1 for u in W):
                assert len(W)<=2
                assert all(bfun(f,u,v)==0 for u,v in combinations(W,2))
            else:
                assert rank([sum(bfun(f,u,v)<<j for j,v in enumerate(W)) for u in W])<=2
            count+=1
        totals.append(count)
    return totals

if __name__=="__main__":
    print("PASS",fiber_checks(),"solved/Gauss/remaining ranks;",
          [quantum(1,[1]),quantum(2,[3,2]),quantum(2,[2,3])],"exact circuit support sizes;",
          pre_post(),"scalar normalization checks;",geometry(),"isotropic projection counts")
