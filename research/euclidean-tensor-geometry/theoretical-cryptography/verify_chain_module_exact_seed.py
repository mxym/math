#!/usr/bin/env python3
"""Exact small forward-law checks for the mixed-length chain-ring seed."""
from collections import Counter
from itertools import product
from functools import lru_cache


def fx(a,b,m):
    p = {1:0b11,2:0b111,3:0b1011}[m]
    v = 0
    while b:
        if b&1:
            v ^= a
        b >>= 1
        a <<= 1
        if a>>m:
            a ^= p
    return v


def fp(a,t,m):
    for _ in range(t):
        a = fx(a,a,m)
    return a


@lru_cache(maxsize=None)
def residues(k,n,t):
    if k<n:
        return tuple(tuple(a[i*k+j] for j in range(k) for i in range(n))
                     for a in residues(n,k,t))
    out = []
    for a in product(range(1<<k),repeat=t):
        c = []
        for j in range(n):
            v = 0
            for s,z in enumerate(a):
                v ^= fx(z,fp(1<<j,s,k),k)
            c.append(v)
        M = tuple(c[j]>>i&1 for i in range(k) for j in range(n))
        out.append(M)
    assert len(set(out))==2**(t*k)
    return tuple(out)


def add4(a,b,dual):
    return a^b if dual else (a+b)%4


def mul4(a,b,dual):
    if not dual:
        return a*b%4
    return (a&b&1) | ((((a>>1)*(b&1))^((b>>1)*(a&1)))<<1)


def dot(a,v,dual):
    r,s = 0,0
    for b,x in zip(a,v):
        r = add4(r,mul4(b,x&3,dual),dual)
        s ^= (b&1)*(x>>2)
    return r | (s<<2)


def evaluate(A,v,k,n,dual):
    return tuple(dot(A[i*n:i*n+n],v,dual) for i in range(k))


def check_rect(k,n,dual):
    D0,D1 = residues(k,n,min(2,k,n)),residues(k,n,1)
    matrices = [tuple(a+2*b for a,b in zip(A,B)) for A in D0 for B in D1]
    assert len(set(matrices))==len(matrices)==2**(max(k,n)*(min(k,n,2)+1))
    count = 0
    for v in product(range(8),repeat=n):
        J = {dot(a,v,dual) for a in product(range(4),repeat=n)}
        image = Counter(evaluate(A,v,k,n,dual) for A in matrices)
        assert len(image)==len(J)**k
        assert all(all(y in J for y in z) for z in image)
        assert set(image.values())=={len(matrices)//len(image)}
        count += 1
    # For n>=k these are exactly the measured rows of the lower bound.
    if n>=k and k==2:
        row = Counter(A[:n]+tuple(x&1 for x in A[n:2*n]) for A in matrices)
        assert len(row)==4**n*2**n and set(row.values())=={1}
    return count,len(matrices)


def check_toeplitz():
    k=n=2
    mats = [(a,b,c,a) for a,b,c in product(range(4),repeat=3)]
    for dual in (False,True):
        for v in product(range(4),repeat=2):
            J = {dot(a,v,dual) for a in product(range(4),repeat=2)}
            H = Counter(evaluate(A,v,k,n,dual) for A in mats)
            assert len(H)==len(J)**k and len(set(H.values()))==1
        # v consists of one generator from each distinct cyclic component.
        v = (1,4)
        H = {evaluate(A,v,k,n,dual) for A in mats}
        assert len(H)==32<64
    return 32


if __name__ == "__main__":
    total = 0
    for dual in (False,True):
        for k,n in [(2,2),(3,2),(2,3)]:
            count,size=check_rect(k,n,dual)
            total += count*size
            print("PASS", "dual numbers" if dual else "Z4",
                  "k,n,inputs,seeds:",k,n,count,size)
    print("PASS exact forward images, noncyclic Toeplitz support:",total,check_toeplitz())
