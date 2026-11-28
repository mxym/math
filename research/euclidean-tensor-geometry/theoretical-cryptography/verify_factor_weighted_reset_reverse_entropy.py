#!/usr/bin/env python3
"""Integer/rational checks for the weighted reset calculation, no dependencies.

The general result is analytic. These are sign, coefficient and example checks,
not a sampling claim about the continuous parameter space.
"""
from fractions import Fraction as F


def require(value, what):
    if not value:
        raise RuntimeError(what)


def add(a, b):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def mul(a, b):
    c = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def scale(k, a):
    return [k*x for x in a]


def derivative(a):
    return [j*a[j] for j in range(1, len(a))]


def log_bounds(x, n=80):
    require(x>0, "log domain")
    y = (x-1)/(x+1)
    m = 2*sum(y**(2*j+1)/F(2*j+1) for j in range(n))
    e = 2*abs(y)**(2*n+1)/(F(2*n+1)*(1-y*y))
    return (m-e, m+e)


def affine(p, pi, lam):
    return [lam*a+(1-lam)*b for a,b in zip(p,pi)]


def kl_bounds(p, pi):
    q = [log_bounds(a/b) if a else (F(0),F(0)) for a,b in zip(p,pi)]
    return tuple(sum(a*v[j] for a,v in zip(p,q)) for j in range(2))


def ratio_bounds(p, pi, lam):
    a,b=kl_bounds(affine(p,pi,lam),pi)
    c,d=kl_bounds(p,pi)
    require(a>0 and c>0, "positive deficits")
    return (a/d,b/c)


def run():
    # The coefficient lists are ascending powers of t. The polynomial
    # identity has degree at most two in a and two in lam. The grid is
    # therefore enough to check the zero polynomial, not just its signs.
    for a in [F(1),F(3,2),F(2),F(4)]:
        for lam in [F(-1),F(-1,4),F(0),F(1,2),F(1)]:
            p=[1,a-1,-a]
            pl=[1,(a-1)*lam,-a*lam*lam]
            expr=add(mul(derivative(p),pl),scale(-1,mul(p,derivative(pl))))
            claimed=scale(1-lam,[a-1,-2*a*(1+lam),-a*(a-1)*lam,0])
            require(expr==claimed, "binary curvature derivative")
            require(sum(claimed)==-(1-lam)*(a+1)*(1+a*lam),
                    "endpoint polynomial value")

    pi=[F(1,2),F(1,3),F(1,6)]
    for lam in (F(-1,5),F(-1,10),F(1,2)):
        recompute=[]
        for j,w in enumerate(pi):
            p=[a/(1-w) if i!=j else F(0) for i,a in enumerate(pi)]
            bounds=ratio_bounds(p,pi,lam)
            recompute.append(bounds)
            W=1-w; M=lam+(1-lam)*W
            alternative=ratio_bounds([F(1),F(0)],[W,1-W],lam)
            require(bounds[0]<=alternative[1] and alternative[0]<=bounds[1],
                    "conditioning collapses to two coordinates")
            require(M>=0, "stochastic subset")
        require(recompute[2][1]<recompute[1][0]<recompute[1][1]<recompute[0][0],
                "strict subset-mass order")
        require(recompute[2][1]<lam**2, "strictly below local ratio")
        print("lambda",lam,"least-atom reverse coefficient",float(recompute[2][0]))
    print("PASS")


if __name__=="__main__":
    run()
