#!/usr/bin/env python3
"""Replay the bounded search and check the arithmetic in the height argument."""
from argparse import ArgumentParser
from math import isqrt
from pathlib import Path

from finite import require

HERE = Path(__file__).resolve().parent


def primes(last):
    flags = bytearray([1]) * (last+1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(last)+1):
        if flags[p]:
            flags[p*p::p] = bytes(1+(last-p*p)//p)
    pos = flags.find(b"\1", 3)
    while pos >= 0:
        yield pos
        pos = flags.find(b"\1", pos+1)


def strip(n, p):
    while n % p == 0:
        n //= p
    return n


def arithmetic():
    left = [strip(strip(56*p+1, 3), 13) for p in primes(58) if p > 13]
    require(left == [953,355,1289,125,193,691,2297,803,2633,2969], left)
    for h in range(2, 102, 2):
        for v in range(3, 102, 2):
            u = h*v+1
            for e in range(6):
                a = (h*(h*u+1)+v**e)*v*v
                require(a == u*(u-1)**2+(u-1)*v+v**(e+2), "cube")
                require((3*u-2)**3-27*a == 9*u-8-27*(u-1)*v-27*v**(e+2),
                        "depressed cube")
                if v**e < h:
                    require((u-1)**3 < a < u**3, "gap")
    print("two-prime boundary and cubic checks PASS")


def height_margins():
    from z3 import Real, Solver, Or, If, unsat
    H,X,Y,Z = (Real(t) for t in "HXYZ")
    # Units of 1/100000 in the proof.
    base = [H>0, X>0, Y>0, Z+H==100000, X<Z, Y<Z]

    def exclude(name, case, bad):
        solver = Solver()
        solver.add(*(base + case + [bad]))
        require(solver.check() == unsat, name)

    exclude("first cancellation", [H<=Z+If(X>Y,X,Y)+12, 4*Z<=100001], True)
    base.append(H<=If(X>Y,X,Y)+100)
    exclude("second cancellation", [], 3*Z<=100001)
    two = [2*Z<=H+X+1, 2*X<=H+Y+1]
    exclude("f=2", two, Or(X<=49800, Y<=49500, Y+2*Z<=H+X+1, 3*Y<=100001))
    case = [Z<=H+X+1, 2*X<=H+Y+1]
    near = case+[X>=Y-1000]
    exclude("close", near, Or(Y<=33000,X<=32000,H<=30000,X>Y+1000,
                               3*X<=H+Y+1, 2*Y+Z<=H+X+1))
    for m in range(2,7):
        for n in range(2,6):
            if n != m:
                exclude("close exponent", near, (m*Y-n*X<1) & (n*X-m*Y<1))
    exclude("separated", case+[X<Y-1000], Or(Y+Z<=H+X+1,3*Y<=100001))
    cube = [Y<=H+1,H+Y<=X,X<=H+Y+1,100000<=2*H+X+1,X<=2*Y+100]
    exclude("cube", cube, Or(Y<=24000, 5*Y>=3*X-1, 7*Y<=3*X))
    print("rational linear height margins PASS")


def replay(B, log):
    from gmpy2 import iroot
    rows = [[0]*4 for _ in range(3)]

    def floor_root(a, n):
        x = int(iroot(a,n)[0])
        if not x**n <= a < (x+1)**n:
            raise ArithmeticError(("inexact interval",a,n,x))
        return x

    def check(u, v, g, a):
        if u%2==0 or v%2==0 or min(u,v)<3 or u==v:
            return
        h,r = divmod(a-1,v)
        if r or h%2 or not v<h<=B:
            return
        t = rows[min(2,g-1)]
        t[2] += 1
        pure = strip(h*u+1,v)
        f = 1
        while f<=g and (max(u,v)+1)**f <= pure:
            c = floor_root(pure,f)
            if c**f == pure:
                t[3] += 1
                require(strip(strip(h*c+1,v),u)!=1, ("candidate",u,v,c,h))
            f += 1

    for v in primes(min(B-1,3000000)):
        if v<=2000000:
            rows[0][0] += 1
            m = 7
            while v**m < (B*v+1)**3:
                rows[0][1] += 1
                u = floor_root(v**m,3)+1
                check(u,v,1,u)
                m += 1
        rows[1][0] += 1
        for n in range(1,8):
            m = 2
            while v**(2*m)<=4*(B*v+1)**n:
                rows[1][1] += 1
                u = floor_root(v**m,n) | 1
                check(u,v,2,u*u)
                m += 1

    def intervals(g):
        pairs = set()
        for f in range(1,g+1):
            for i in range(2*g+2):
                n = g*(f+1)+1-i*f
                if n>0:
                    pairs.add((n,f+1))
        return [(n,min(b for a,b in pairs if a==n)) for n in sorted({a for a,b in pairs})]

    table = {g:intervals(g) for g in range(3,(B*B).bit_length()+1) if 3**g<=B*B}
    for u in primes(floor_root(B*B,3)):
        rows[2][0] += 1
        if u>1000000:
            for n,m0 in ((7,4),(10,7)):
                t = u**n
                for m in range(m0,n):
                    rows[2][1] += 1
                    check(u,floor_root(t,m) | 1,3,u**3)
            continue
        g = 3
        while u**g<=B*B:
            a = u**g
            lo = max(2,(a-1)//B-1)
            for n,m in table[g]:
                t = u**n
                while lo**m<t:
                    if m!=n:
                        rows[2][1] += 1
                        check(u,floor_root(t,m) | 1,g,a)
                    m += 1
            g += 1

    lines = (HERE/log).read_text().splitlines()
    require(lines[0]==f"h <= {B}" and len(lines)==4,"header")
    for i,t in enumerate(rows):
        op = "=" if i<2 else ">="
        a,b,c,d = t
        require(lines[i+1]==f"g {op} {i+1} bases {a} intervals {b} integral_h {c} "
                f"powers {d} unresolved 0", (i,t))
    print("interval replay PASS",B,rows)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--margins",action="store_true")
    args = parser.parse_args()
    arithmetic()
    if args.margins:
        height_margins()
    replay(1000,"three_multipliers_1000.txt")
    if args.full:
        replay(10**12,"three_multipliers_12.txt")
