#!/usr/bin/env python3
"""Exact orbit and direct finite-field constraint checks for Gold ortho-integrals."""
from collections import Counter
from itertools import combinations
from math import gcd

MOD=(0,0,0x7,0xb,0x13,0x25,0x43,0x83,0x11d,0x211)

def orbit(n,e):
    m=(1<<n)-1
    return {(e<<t)%m for t in range(n)}

def orbits(n,k):
    assert 2*k<=n
    m=(1<<n)-1
    exps=[((1<<i)-(1<<k)-1)%m for i in range(n)]
    C=[orbit(n,e) for e in exps]
    if 2*k==n:
        assert all(len(c)==n for c in C)
        assert all(C[i]==C[i+k] for i in range(k))
        assert len(set(frozenset(x) for x in C))==k
    else:
        assert C[0]==C[k] and len(C[0])==n
        assert all(len(c)==(n//2 if n==2*k+2 and i==n-1 else n) for i,c in enumerate(C))
        assert len(set(frozenset(x) for x in C))==n-1
    E={(e<<(n-j))%m for i,e in enumerate(exps) for j in range(n) if i!=j}
    pred=(n//2)*(n-1) if 2*k==n else n*n-2*n+2-(n//2-1 if n==2*k+2 else 0)
    assert len(E)==pred
    return len(E)

def field(n):
    q=1<<n; p=MOD[n]
    def mul(x,y):
        z=0
        while y:
            if y&1:
                z^=x
            y>>=1
            x<<=1
            if x&q:
                x^=p
        return z
    def pw(x,e):
        a=1
        for _ in range(e.bit_length()):
            if e&1:
                a=mul(a,x)
            x=mul(x,x)
            e>>=1
        return a
    def tr(x):
        v=0
        for _ in range(n):
            v^=x
            x=mul(x,x)
        assert v in (0,1)
        return v
    assert all(pw(x,q-1)==1 for x in range(1,q))
    w=next(w for w in range(1,q) if len({pw(w,e) for e in range(q-1)})==q-1)
    G=[pw(w,e) for e in range(q-1)]
    return mul,pw,tr,G

def rank(ms):
    C={}
    for h in ms:
        while h:
            i=h.bit_length()-1
            if i not in C:
                C[i]=h
                break
            h^=C[i]
    return len(C)

def direct(n):
    mul,pw,tr,G=field(n)
    q=1<<n
    pairs=list(combinations(range(n),2))
    trace_mask=[sum(tr(mul(y,1<<j))<<j for j in range(n)) for y in range(q)]
    counts=Counter()
    for k in range(1,n):
        e=(1<<k)+1; u=min(k,n-k)
        nullity=(n//2)*len(pairs) if k*2==n else gcd(k,n)
        E=orbits(n,u)
        def constraints(xs):
            for x in xs:
                z=trace_mask[pw(x,(-e)%(q-1))]
                for l in range(n):
                    h=0
                    for ij,(i,j) in enumerate(pairs):
                        coeff=(x>>i&1) if j==l else (x>>j&1) if i==l else 0
                        if coeff:
                            h^=z<<(n*ij)
                    yield h
        r=n*len(pairs)-nullity
        assert rank(constraints(G))==r
        for start in (0,1,q//2):
            inds=[G[(start+a)%(q-1)] for a in range(E)]
            assert rank(constraints(inds))==r, (n,k,E,start)
        # Verify all proposed elementary Gold coefficient solutions directly.
        if 2*k!=n:
            for c in range(q):
                if pw(c,1<<k)!=c:
                    continue
                for x in G:
                    v=pw(x,(-e)%(q-1))
                    for l in range(n):
                        y=1<<l
                        b=mul(c,mul(x,pw(y,1<<k))^mul(pw(x,1<<k),y))
                        assert tr(mul(v,b))==0
        counts[(n,k)]=nullity
    return dict(counts)

if __name__=='__main__':
    nn=64
    sets=sum(1 for n in range(2,nn+1) for k in range(1,n//2+1) if orbits(n,k)>0)
    print('PASS binary orbit lengths, equality, and exact sizes:',sets,flush=True)
    all_rows={}
    for n in range(2,10):
        all_rows.update(direct(n))
    print('PASS independent GF(2)-linear systems, full and 3 shifted geometric cuts:',len(all_rows),all_rows,flush=True)
