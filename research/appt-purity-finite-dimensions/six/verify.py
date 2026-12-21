"""Exact spectral certificate for APPT purity in C^6 tensor C^n.

Also covers all m,n >= 6 with mn <= 134 via the same probes.
Run with Python 3.10 or newer. No external packages, input files, random
choices, floating point arithmetic or tolerance parameters are used.
See README.md for the reduction from physical APPT, completeness and attainment.
"""
from itertools import combinations, accumulate
from math import gcd

PROBES = ((1,1), (1,1,1,1,1,1), (7,5,5), (5,5,1), (2,2,1), (1,1,1,1),
          (3,3,1,1,1,1), (6,6,1,1,1,1), (25,25,1), (5,4,3), (17,16,6),
          (181,180,19))
PEAK = ((1,2), (36,1))
CENTRAL = ((15,2), (36,5))


def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def row(q, D=36):
    """Running sums of the eigenvalues of the partial transpose, ascending."""
    pairs = [x*y for x,y in combinations(q,2)]
    vals = sorted([x*x for x in q] + pairs + [-x for x in pairs]
                  + [0]*(D-len(q)**2))
    check(len(vals) == D)
    return [0] + list(accumulate(vals))


def dot(h, ray):
    return sum(h[k]*x for k,x in ray)


def join(a, b, la, lb):
    v = {k:la*x for k,x in a}
    for k,x in b:
        v[k] = v.get(k,0) + lb*x
    g = gcd(*v.values())
    return tuple((k,x//g) for k,x in sorted(v.items()))


def cut(rays, h, j):
    """Intersect the current cone with h >= 0, after j previous tests.

    Each ray has its strictly positive gap and slack positions in a bit mask.
    Indexing the zero positions by bitsets makes the adjacency test exact.
    """
    pos, neg, out = [], [], []
    zeros = [(1 << len(rays))-1 for _ in range(36+j)]
    for i,(r,mask) in enumerate(rays):
        bits = mask
        while bits:
            bit = bits & -bits
            zeros[bit.bit_length()-1] ^= 1 << i
            bits -= bit
        value = dot(h,r)
        if value > 0:
            pos.append((r,mask,value))
            out.append((r,mask | (1 << (36+j))))
        elif value == 0:
            out.append((r,mask))
        else:
            neg.append((r,mask,-value))

    all_bits = (1 << (36+j))-1
    for b,B,t in neg:
        for a,A,s in pos:
            support = A | B
            if support.bit_count() > j+2:
                continue  # the common face then has dimension at least three
            missing = all_bits ^ support
            inside = (1 << len(rays))-1
            while missing:
                bit = missing & -missing
                inside &= zeros[bit.bit_length()-1]
                missing -= bit
            if inside.bit_count() == 2:
                out.append((join(a,b,t,s),support))
    return out


def enumerate_rays(probes=PROBES):
    rays = [(((k,1),),1 << (k-1)) for k in range(1,37)]
    tests = []
    for j,q in enumerate(probes):
        h = row(q)
        rays = cut(rays,h,j)
        tests.append(h)
        check(len({mask for r,mask in rays}) == len(rays), j, "duplicate support")
        for r,mask in rays:
            values = [dot(h,r) for h in tests]
            check(min(values) >= 0 and all(v>0 for k,v in r), j, r)
            expected = sum(1 << (k-1) for k,v in r)
            expected += sum(1 << (36+i) for i,v in enumerate(values) if v)
            check(mask == expected, j, r)
        print("row",j+1,q,"rays",len(rays),flush=True)
    return [r for r,mask in rays]


def verify(rays):
    check(PEAK in rays and CENTRAL in rays)
    count = anchors = tails = 0
    for r in rays:
        z = [sum(v for k,v in r if k>=i) for i in range(1,37)]
        S, H = sum(z), sum(v*v for v in z)
        a,b = z[14:16]
        for D in (*range(36,135), 138, 144, 150):
            if D <= 134:
                p,q = D+8, (D+2)**2
                k = None
            else:
                k = (5*(D//6)+1)//2
                p,q = 25*D+24*k, (5*D+2*k)**2
            for x in range(D-35 if a != b else 1):
                y = D-36-x
                T = S+x*a+y*b
                Q = H+x*a*a+y*b*b
                gap = p*T*T - q*Q
                equality = (r == PEAK) if k is None else (r == CENTRAL and x+15 == k)
                check(gap >= 0 and ((gap == 0) == equality), D, r, x, gap)
                count += 1
                anchors += int(equality)
        if r == CENTRAL:
            continue  # optimize its integer multiplicity in the written proof
        # For D=156+u check all three coefficients of
        # 144(35D+12)K(D) - (35D+6)^2 (a+b)^2.
        h = a+b
        K = h*S-H+120*a*b
        g = 35*156+6
        c0 = 144*(g+6)*K - g*g*h*h
        c1 = 144*((g+6)*a*b+35*K) - 70*g*h*h
        c2 = 144*35*a*b - 35**2*h*h
        check(c0 > 0 and c1 >= 0 and c2 >= 0, r, c0,c1,c2)
        tails += 1
    check(anchors == 102, anchors)
    print("Finite comparisons, D=36..134,138,144,150:",count,"equality cases:",anchors)
    print("Uniform quadratic tests, n>=26:",tails)
    print("PASS: see README.md for the analytic steps.")


if __name__ == "__main__":
    verify(enumerate_rays())
