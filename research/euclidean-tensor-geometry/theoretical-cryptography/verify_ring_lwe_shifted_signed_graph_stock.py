"""Finite algebraic replay for supplied shifted sparse Gaussian charts.

No sampler, observations, unknown data, or protocol. Python 3 standard library.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import factorial, gcd


def value(forms, x):
    return sum(w * (x[i] if j is None else x[i] - s*x[j])**2
               for i, j, s, w in forms)


def layer(forms, c, box, h):
    n = len(c)
    attained = {}
    count = 0
    for x in product(*box):
        u = tuple(F(x[j])-c[j] for j in range(n))
        t = max(map(abs, u))
        if t <= 2*n*h:
            continue
        vals = [t/2] + sorted(set(abs(i) for i in u if abs(i) > t/2))
        j = next(j for j in range(1, len(vals)) if vals[j]-vals[j-1] > h)
        nu = tuple((1 if a > 0 else -1) if abs(a) >= vals[j] else 0 for a in u)
        v = tuple(a-h*b for a, b in zip(u, nu))
        assert value(forms, u)-value(forms, v) >= h*h*value(forms, nu) > 0
        sel = tuple(i for i in range(n) if nu[i])
        assert min(abs(v[i]) for i in sel) > max(
            (abs(v[i]) for i in range(n) if not nu[i]), default=F(0))
        assert (v, sel) not in attained
        attained[v, sel] = 1
        count += 1
    assert max(Counter(v for v, sel in attained).values(), default=0) <= n
    return count


def calibrate(labels, c, K):
    # Bags {0,1},{1,2}. Huge strong edges, negative and positive.
    first = {(x,y): K*(x-c[0]+y-c[1])**2 + (x-c[0])**2
             for x,y in product(labels[0], labels[1])}
    second = {(y,z): (K+2)*(y-c[1]-z+c[2])**2
              for y,z in product(labels[1], labels[2])}
    msg = {y: min(second[y,z] for z in labels[2]) for y in labels[1]}
    M = min(first[x,y]+msg[y] for x,y in first)
    for x,y,z in product(*labels):
        r1, r2 = first[x,y]+msg[y]-M, second[y,z]-msg[y]
        assert min(r1,r2) >= 0
        assert r1+r2 == first[x,y]+second[y,z]-M
    return len(first)*len(labels[2])


def mixed_energy():
    # Two balanced strong components, one frustrated via pinned vertex.
    strong = ((0,1,-1,F(2**65)), (2,3,1,F(321)), (4,None,1,F(2**24)))
    f = F(1, 2**100)
    weak = ((1,2,1,3*f), (3,4,-1,5*f), (0,None,1,2*f))
    def original(u,v):
        return (v[0], u[0]-v[0], v[1], u[1]+v[1], u[2])
    A,B,C = 5*f,3*f,8*f
    det = A*C-B*B
    assert det > 0
    var1,var2,var12 = C/(2*det),A/(2*det),-B/(2*det)
    count = 0
    for u in product((F(-2,3), F(0), F(3,7)), repeat=3):
        w0 = value(weak, original(u,(0,0)))
        l1, l2 = -3*f*u[0], -3*f*u[0]+5*f*(u[1]+u[2])
        z1, z2 = -(C*l1-B*l2)/det, -(-B*l1+A*l2)/det
        d = -(l1*z1+l2*z2)
        assert 0 <= d <= w0
        for v in product((F(-1,3), F(0), F(7,11)), repeat=2):
            xx = original(u,v)
            assert value(strong,xx) == value(strong,original(u,(0,0)))
            assert value(weak,xx) == w0+2*(l1*v[0]+l2*v[1]) \
                +A*v[0]**2+2*B*v[0]*v[1]+C*v[1]**2
            q,r = v[0]-z1,v[1]-z2
            assert value(weak,xx) == w0-d+A*q*q+2*B*q*r+C*r*r
            count += 1
        c2 = 2*(l1*l1*var1+2*l1*l2*var12+l2*l2*var2)
        assert c2 == d
        # Ahead of the scalar substitution at alpha = 1 or pi.
        for j in range(1,9):
            ev = F(2**(2*j), factorial(2*j))*prod_odd(j)*(d/2)**j
            assert ev == d**j/factorial(j)
            count += 1
    return count


def prod_odd(n):
    x = 1
    for j in range(1,n+1):
        x *= 2*j-1
    return x


def ring_rows():
    cases = 0
    for n in (2,4,8,16,32):
        x = [F((7*i+1)%17-8, i%5+1) for i in range(n)]
        for k in range(1,n):
            U = [(-1 if i<k else 1)*x[(i-k)%n] for i in range(n)]
            for a,b in product((-17,-3,1,2,2**40+1),repeat=2):
                s = -(1 if a*b>0 else -1)
                norm = sum((a*i+b*j)**2 for i,j in zip(x,U))
                ds = (abs(a)-abs(b))**2 * sum(i*i for i in x) \
                    + abs(a*b)*sum((i-s*j)**2 for i,j in zip(x,U))
                assert norm == ds
                if gcd(a,b) == 1 and k%2:
                    N = a**n+b**n
                    inv_k = pow(k,-1,2*n)
                    y = -a*pow(b,-1,N)%N
                    z = pow(y,inv_k,N)
                    assert (pow(z,n,N)+1)%N == 0
                    assert (a+b*pow(z,k,N))%N == 0
                cases += 1
    return cases


def budgets():
    count = 0
    for n,m,P in product((1,2,9,200),(1,3,500),(1,34,143)):
        K = 512*(m+1)*(n+P+40)
        assert F(K,16*m) > P+n+40
        h0 = K*(n+1)
        u0 = 16*m*(2*n*h0)**2
        h1 = K*(u0+n+P+40)
        assert h0*h0 > K*(n+2)
        assert h1*h1 > K*(u0+n+P+39)
        count += 1
    return count


if __name__ == '__main__':
    a = layer(((0,1,-1,F(5)), (1,2,1,F(3)), (2,0,1,F(4))),
              (F(1,3),F(-2,7),F(2,5)), [range(-9,10)]*3, 1)
    a += layer(((0,1,-1,F(3)),(1,2,1,F(2))), (F(0),F(2,7),F(1,2)),
               [(0,), range(-16,17),range(-16,17)], 2)
    b = sum(calibrate((range(-2,3), B, range(-3,3)),
                      (F(1,2),F(-1,3),F(4,9)), K)
            for K in (4,2**100) for B in (range(-3,4),(1,),(-2,)))
    print('PASS shifted relative layers / local calibration / Schur & Taylor / ring / budgets:',
          a,b,mixed_energy(),ring_rows(),budgets())
