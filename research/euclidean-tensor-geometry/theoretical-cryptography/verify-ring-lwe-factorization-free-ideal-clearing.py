#!/usr/bin/env python3
"""Small exact arithmetic tests for ideal-label clearing, not an instance tool."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def inv(a):
    n = len(a)
    a = [list(map(F, row)) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        k = next(k for k in range(i, n) if a[k][i])
        a[i], a[k] = a[k], a[i]
        d = a[i][i]
        a[i] = [x/d for x in a[i]]
        for j in range(n):
            if j != i:
                d = a[j][i]
                a[j] = [x-d*y for x,y in zip(a[j],a[i])]
    return [r[n:] for r in a]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


class Toy:
    def __init__(self, poly, O, I, C):
        self.n = n = len(poly)
        self.poly = poly
        self.O, self.I, self.C = O, I, C
        self.std = tuple(tuple(F(i==j) for i in range(n)) for j in range(n))
        self.trace_row = tuple(sum(self.mul(x,z)[j]
                                   for j,z in enumerate(self.std))
                               for x in self.std)

    def mul(self, x, y):
        n = self.n
        z = [0]*(2*n-1)
        for i,a in enumerate(x):
            for j,b in enumerate(y):
                z[i+j] += a*b
        for k in range(2*n-2, n-1, -1):
            for j,d in enumerate(self.poly):
                z[k-n+j] -= z[k]*d
        return tuple(z[:n])

    def trace(self,x):
        return dot(x,self.trace_row)

    def dual(self,B):
        m = [[self.trace(self.mul(b,s)) for s in self.std] for b in B]
        return tuple(zip(*inv(m)))

    def table(self,U,V,W,q):
        n=self.n
        w = inv(tuple(zip(*W)))
        tab = []
        for u in U:
            tmp = []
            for v in V:
                z = [dot(r,self.mul(u,v)) for r in w]
                assert all(a.denominator==1 for a in z), z
                tmp.append(tuple(int(a)%q for a in z))
            tab.append(tmp)

        def apply(x,y):
            a = [0]*n
            for i,c in enumerate(x):
                if c:
                    for j,d in enumerate(y):
                        if d:
                            for k,r in enumerate(tab[i][j]):
                                a[k] += c*d*r
            return tuple(v%q for v in a)

        return apply


def quadratic(f,b):
    g = f//b
    return Toy((1,0), ((1,0),(0,f)), ((b,0),(0,f)), ((1,0),(0,g)))


def cubic():
    return Toy((8,0,1), ((1,0,0),(0,1,0),(0,0,1)),
               ((2,0,0),(0,1,0),(0,0,1)),
               ((1,0,0),(0,1,0),(0,F(1,2),F(1,2))))


def check(T,q,bad_index,expected=None):
    n=T.n
    base = list(product(range(q), repeat=n))
    zero = base[0]
    one = (1,)+(0,)*(n-1)
    add = lambda x,y: tuple((a+b)%q for a,b in zip(x,y))
    sub = lambda x,y: tuple((a-b)%q for a,b in zip(x,y))
    L = (len(base)-1).bit_length()
    A = T.table(T.O,T.O,T.O,q)
    ON=T.dual(T.O)
    IN=T.dual(T.I)
    AI=T.table(T.O,T.I,T.I,q)
    AC=T.table(T.O,T.C,T.C,q)
    IC=T.table(T.I,T.C,T.O,q)
    AP=T.table(T.O,IN,IN,q)
    AQ=T.table(T.O,ON,ON,q)
    CP=T.table(T.C,ON,IN,q)
    IP=T.table(T.I,IN,ON,q)
    axes = [tuple(map(int,x)) for x in T.std]

    def pow_(b,k):
        r=one
        while k:
            if k&1:
                r=A(r,b)
            b=A(b,b)
            k//=2
        return r

    # Try every scalar, independently auditing exactness and uniqueness of (3).
    cnt=0
    P={}
    for a in base:
        b=pow_(a,L)
        bb=A(b,b)
        ss=[c for c in base if A(bb,c)==b]
        assert ss
        es={A(b,c) for c in ss}
        assert len(es)==1
        e0=es.pop()
        assert A(e0,e0)==e0 and A(e0,b)==b
        d=A(pow_(a,L-1),ss[0])
        assert A(a,d)==e0
        P[a]=(e0,d)
        cnt+=len(ss)

    e=t=h=zero
    for x,y in product(axes,repeat=2):
        a=IC(x,y)
        p,d=P[a]
        g=A(sub(one,e),p)
        e=add(e,g)
        t=add(t,AI(g,x))
        h=add(h,AC(A(g,d),y))
    assert A(e,e)==e and IC(t,h)==e
    assert (e==one)==(gcd(q,bad_index)==1)
    if expected is not None:
        assert e==expected
    sizes=0
    for f in base:
        if A(f,f)!=f:
            continue
        ff={A(f,a) for a in base}
        fm={AI(f,x) for x in base}
        cyclic=any({AI(a,g) for a in ff}==fm for g in fm)
        assert cyclic==(A(f,e)==f and len(ff)==len(fm))
        assert cyclic==(A(f,e)==f)
        sizes+=1

    es={A(e,a) for a in base}
    xs={AI(e,x) for x in base}
    ys={AP(e,y) for y in base}
    zs={AQ(e,z) for z in base}
    sx = {x: A(e,IC(x,h)) for x in xs}
    sy = {y: IP(t,y) for y in ys}
    assert set(sx.values())==es and set(sy.values())==zs
    assert len(xs)==len(es)==len(ys)==len(zs)
    for x in xs:
        assert AI(sx[x],t)==x
        for y in ys:
            assert AQ(sx[x],sy[y])==IP(x,y)
    for y in ys:
        assert AP(e,CP(h,sy[y]))==y
    pairs=len(xs)*len(ys)
    return cnt,sizes,pairs


def main():
    rows = []
    for f in range(1,8):
        for b in range(1,f+1):
            if f%b==0:
                for q in range(2,8):
                    rows.append(check(quadratic(f,b),q,b))
    rows.append(check(cubic(),2,2,(0,0,1)))
    rows.append(check(cubic(),3,2,(1,0,0)))
    rows.append(check(cubic(),4,2,(0,0,1)))
    print(f"PASS {len(rows)} synthetic quotients; congruence witnesses, idempotent checks, paired rows: "
          + str(tuple(sum(c) for c in zip(*rows))))


if __name__=="__main__":
    main()
