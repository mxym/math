"""Exact Q(sqrt(2)) replay of weighted residual and paired prefix contraction."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from random import Random

Z = F(0), F(0)
O = F(1), F(0)
SIG = F(0), F(1, 2)  # 1/sqrt(2)

def add(x, y):
    return x[0] + y[0], x[1] + y[1]

def mul(x, y):
    a,b = x
    c,d = y
    return a*c + 2*b*d, a*d + b*c

def scale(s, x):
    return s*x[0], s*x[1]

def sumk(xs):
    z = Z
    for x in xs:
        z = add(z, x)
    return z

def sqrt_dyadic(p):
    if not p:
        return Z
    assert p.numerator == 1 and p.denominator.bit_count() == 1
    k = p.denominator.bit_length()-1
    return ((F(1, 2**(k//2)), F(0)) if k % 2 == 0
            else (F(0), F(1, 2**((k+1)//2))))

def dag(rng, n, width):
    return (tuple(tuple((F(rng.randrange(3), 2),
                         rng.randrange(width), rng.randrange(width))
                         for _ in range(width)) for _ in range(n)),
            tuple(rng.choice((-1,1)) for _ in range(width)))

def edge(d, i, j, b):
    p, t0, t1 = d[0][i][j]
    return (p, t1) if b else (1-p, t0)

def amp(d, bits):
    j, p = 0, F(1)
    for i,b in enumerate(bits):
        a,j = edge(d,i,j,b)
        p *= a
    return scale(d[1][j], sqrt_dyadic(p))

def paired(d,e,n,fixed):
    @lru_cache(None)
    def back(i,j,h):
        if i == n:
            return scale(d[1][j]*e[1][h], O)
        s = Z
        choices = (fixed[i],) if i in fixed else ((0,0),(1,1))
        for a,b in choices:
            p,j2 = edge(d,i,j,a)
            q,h2 = edge(e,i,h,b)
            s = add(s,mul(sqrt_dyadic(p*q),back(i+1,j2,h2)))
        return s
    return back(0,0,0)

def dense(d,e,n,active,U):
    spectator = [i for i in range(n) if i not in active]
    pats = list(product((0,1), repeat=len(active)))
    total, estate, pooled = Z, F(0), Z
    overlap = Z
    for y in product((0,1), repeat=len(spectator)):
        def coord(p):
            c = [0]*n
            for i,b in zip(spectator,y):
                c[i] = b
            for i,b in zip(active,p):
                c[i] = b
            return c
        a = [amp(d,coord(p)) for p in pats]
        b = [amp(e,coord(p)) for p in pats]
        mass = sumk(mul(x,x) for x in a+b)
        assert mass[1] == 0
        mass = mass[0]
        estate += mass/2
        if not mass:
            continue
        v = [sumk(mul(u,x) for u,x in zip(row,b)) for row in U]
        err = [add(x, scale(-1,y)) for x,y in zip(a,v)]
        local = sumk(mul(x,x) for x in err)
        total = add(total,local)
        pooled = add(pooled, scale(mass/2,scale(2/mass,local)))
        overlap = add(overlap, sumk(mul(x,y) for x,y in zip(a,v)))
    assert estate == 1 and total == pooled
    dyn = sumk(mul(U[i][j],paired(d,e,n,dict(zip(active,zip(a,b)))))
               for i,a in enumerate(pats) for j,b in enumerate(pats))
    assert dyn == overlap
    assert total == add(scale(2,O),scale(-2,dyn))

def perm(U):
    return [[O if row == U[col] else Z for col in range(len(U))]
            for row in range(len(U))]

def main():
    rng = Random(21342)
    for _ in range(24):
        n = rng.randrange(3,7)
        d,e = dag(rng,n,rng.randrange(1,4)), dag(rng,n,rng.randrange(1,4))
        dense(d,e,n,(),[[O]])
        dense(d,e,n,[rng.randrange(n)],[[SIG,SIG],[SIG,scale(-1,SIG)]])
        dense(d,e,n,rng.sample(range(n),2),perm([0,1,3,2]))
        dense(d,e,n,rng.sample(range(n),3),perm([0,1,2,3,4,5,7,6]))
    for r in range(1,1025):
        T = 1 << ((2*(r+32)-1).bit_length())
        s = (T.bit_length()-1)+8
        assert r+s < T
        alpha = F(1,576*T*T)
        for u in [F(0),F(1,32),F(31,32),F(1)]:
            D = F(4,T*(1 << s))*u
            assert D == 9*u*alpha
            assert D <= alpha if u <= F(1,32) else D >= 4*alpha
    print("Exact block-mass identity, phase-sensitive residual, and paired prefix contraction: 96 checks")
    print("Exact full-history selector scaling and defect thresholds: 1024 length checks")

if __name__ == "__main__":
    main()
