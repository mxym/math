#!/usr/bin/env python3
"""Exact finite examples for prescribed lattice grids. No cryptographic inputs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def take_blocks(x,sizes):
    i = 0
    for p in sizes:
        yield x[i:i+p-1]
        i += p-1
    assert i == len(x)


def chart(xs):
    return tuple(y-a[-1] for a in xs for y in a[:-1])


def do_round(x,sizes,d,qprime,h,thresholds):
    v = pow(d,-1,h)
    ell = (d*v-1)//h
    assert gcd(d,ell) == 1
    t = [tuple(F(ell*i,d) for i in tail)+(0,) for tail in take_blocks(x,sizes)]
    w = chart(tuple((y+F(z,d))//1 for y in xp) for xp,z in zip(t,thresholds))
    fs = tuple(h*(F(ell*i,d)-j) for i,j in zip(x,w))
    y = tuple(F(i,d)+f for i,f in zip(x,fs))
    assert all(a.denominator == 1 and (a-v*b)%h == 0 for a,b in zip(y,x))
    assert all((d*qprime*f)%h == 0 for f in fs)
    return tuple(int(a)%qprime for a in y), fs


def grid_case(sizes,d,b,h):
    n = sum(p-1 for p in sizes)
    q = d*b
    assert gcd(q,h) == 1
    trays = tuple(product(range(d),repeat=len(sizes)))
    expected,observed = Counter(),Counter()
    for w in product(range(d),repeat=sum(sizes)):
        i,zs = 0,[]
        for p in sizes:
            zs.append(tuple(F(t,d) for t in w[i:i+p]))
            i += p
        expected[tuple(h*a for a in chart(zs))] += 1
    count = 0
    for x in product(range(q),repeat=n):
        mean = [F(0)]*n
        for z in trays:
            y,f = do_round(x,sizes,d,b,h,z)
            observed[y,f] += 1
            for i in range(n):
                mean[i] += f[i]
            cp = tuple(v+q*((-1)**i) for i,v in enumerate(x))
            assert do_round(cp,sizes,d,b,h,z) == (y,f)
            dp = tuple(v+d*((-1)**i) for i,v in enumerate(x))
            assert do_round(dp,sizes,d,b,h,z) == (
                tuple((v+(-1)**i)%b for i,v in enumerate(y)),f)
            count += 1
        assert not any(mean)
    assert len(observed) == b**n * len(expected)
    for y in product(range(b),repeat=n):
        for f,e in expected.items():
            assert observed[y,f] == e
    return count


def exact_scalars():
    count = 0
    for d in range(2,45):
        plain = tuple(F(a,d)-F(d-1,2*d) for a in range(d))
        assert sum(plain) == 0
        assert sum(a*a for a in plain)/d == (1-F(1,d*d))/12
        assert 3*sum(F(1,4)<=F(a,d)<=F(3,4) for a in range(d)) >= d
        c,r = Counter(a-b for a in plain for b in plain),Counter()
        for a in range(d):
            r[F(-a,d)] += d-a
            r[1-F(a,d)] += a
        assert +r == c
        assert sum(x*x*m for x,m in c.items())/(d*d) == (1-F(1,d*d))/6
        count += 1
    return count


def exact_bit_partitions():
    count = 0
    for d in range(2,13):
        for cuts in ((1,), (1,d//2), (1,d//2,d-1)):
            S = sorted(set(F(c,d) for c in cuts if 0<c<d))
            ends = [0]+S+[1]
            assert sum((b-a)*d for a,b in zip(ends,ends[1:])) == d
            for T in range(0,8):
                D = 1<<T
                k = sum(any(F(j,D)<s<F(j+1,D) for s in S) for j in range(D))
                assert k <= len(S)
                count += 1
    return count


if __name__ == "__main__":
    cases = (
        ((3,),2,3,5), ((3,),3,2,5), ((3,),4,3,5), ((3,),5,2,3),
        ((3,3),2,2,3), ((3,3),3,2,5), ((5,),2,2,1), ((5,),3,2,5)
    )
    counts = (sum(grid_case(*trial) for trial in cases),exact_scalars(),exact_bit_partitions())
    assert counts == (18344,43,264), counts
    print("PASS finite rounding: exact joint draws, scalar laws, bit partitions",counts)
