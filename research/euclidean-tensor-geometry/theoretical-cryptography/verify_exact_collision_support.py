#!/usr/bin/env python3
"""Exact forward collision probabilities for the stated constructions."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache


def mult(a,b,m):
    poly = {1:0b11,2:0b111,3:0b1011,4:0b10011,5:0b100101,
            6:0b1000011,7:0b10000011}[m]
    z = 0
    while b:
        if b&1:
            z ^= a
        b >>= 1
        a <<= 1
        if a>>m:
            a ^= poly
    return z


def orth(a,b):
    return (a&b).bit_count()%2 == 0


@lru_cache(maxsize=None)
def graphs(m,d):
    w = m-d
    out = [{x|(mult(x,a,w)<<d) for x in range(1,1<<d)}
           for a in range(1<<w)]
    assert set().union(*out)=={x for x in range(1,1<<m) if x&((1<<d)-1)}
    assert sum(map(len,out))==(1<<m)-(1<<w)
    return out


def dual_construction(n,k):
    blocks = []
    m, shift = n,0
    while m>=2*k:
        blocks.extend(({v<<shift for v in G},k,F(1)) for G in graphs(m,k))
        m,shift=m-k,shift+k
    if m==k:
        blocks.append(({v<<shift for v in range(1,1<<m)},k,F(1)))
    else:
        r = m-k
        kernels = [(G,r) for G in graphs(m,r)]
        kernels.append(({v<<r for v in range(1,1<<k)},k))
        for G,d in kernels:
            dual = {u<<shift for u in range(1,1<<m) if all(orth(u,v) for v in G)}
            assert len(dual)==(1<<(m-d))-1
            blocks.append((dual,m-d,F(2)**(d-k)))
    return blocks


def check(n,k):
    B = dual_construction(n,k)
    p = F(1,1<<k)
    A = [(U,b*(1-p)*F(2)**(d-n)) for U,d,b in B]
    zero = 1-sum(a for U,a in A)
    assert zero > 0
    for z in range(1,1<<n):
        assert sum(b for U,d,b in B if z in U)==1
        assert zero+sum(a for U,a in A if all(orth(z,u) for u in U))==p
    N = len(B)+1
    if n%k==0:
        assert N==F((1<<n)-1,(1<<k)-1)+1
        assert zero==F(1,1<<n)
        assert {a for U,a in A}=={F((1<<k)-1,1<<n)}
    else:
        r=n%k
        assert zero==F(2)**(r-k-n)
        assert N==sum(1<<(n-j*k) for j in range(1,n//k))+(1<<k)+2
    if n<=2*k:
        assert N==(1<<k)+2
    if k==2 and n%2==1:
        assert 3*N==(1<<n)+10
    return N, (1<<n)-1


def check_ternary():
    # n=3,k=2,d=1; no extension arithmetic needed for one input coordinate.
    p,q=F(1,9),3
    graphs = [set((x,x*a%q,x*b%q) for x in (1,2))
              for a,b in product(range(q),repeat=2)]
    graphs += [{(0,a,b) for a,b in product(range(q),repeat=2) if a or b}]
    points=[v for v in product(range(q),repeat=3) if any(v)]
    assert len(graphs)+1==11
    for v in points:
        assert sum(p-p*p for G in graphs if v in G)+p*p==p
    return len(points)


if __name__=="__main__":
    cases = [((n,k),check(n,k)) for n in range(2,9) for k in range(1,n)]
    print("PASS binary dimensions, exact dual/collision points, odd two-output:",
          len(cases),sum(v for _,(s,v) in cases),
          [(n,s) for (n,k),(s,v) in cases if k==2 and n%2==1])
    print("PASS ternary short rectangular exact collision points:",check_ternary())
