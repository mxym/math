#!/usr/bin/env python3
"""Check the formal transforms of the continuous profiles by simplex moments."""
from fractions import Fraction as Q
from math import comb, factorial as fac

from finite import require


def integrate(a,h):
    # Integrate x^a exactly over [0,h].
    return h**(a+1)/(a+1)


def transforms(last):
    # At sum y of coordinates and order z^m a rank-r simplex gives
    # y^(m-1) / (r!(m-1)!) times the coefficient in log(1+z)^r.
    c = [[Q(0)]*(last+1) for _ in range(last+1)]
    c[0][0]=Q(1)
    for r in range(1,last+1):
        for m in range(r,last+1):
            c[r][m]=sum(Q((-1)**(i-1),i)*c[r-1][m-i] for i in range(1,m-r+2))
    for m in range(1,last+1):
        require(sum(c[r][m]/fac(r) for r in range(1,m+1))==int(m==1), ("free",m))
        require(sum((-1)**r*c[r][m]/fac(r) for r in range(1,m+1))==(-1)**m, ("signed",m))
    checks = 0
    for h in (Q(0),Q(1,38),Q(1,9),Q(37,76)):
        require(2-2*h>=Q(39,38),h)
        for m in range(1,last+1):
            # Sum marked contributions directly before eliminating the signed ranks.
            marked = Q(0)
            for i in range(1,m):
                b = m-i
                moment = sum((-1)**j*comb(b-1,j)*integrate(i+j,h) for j in range(b))
                coeff = sum((-1)**r*c[r][b]/fac(r) for r in range(1,b+1))
                marked += (-1)**i*moment*coeff/(fac(i)*fac(b-1))
            formal = Q((-1)**m,fac(m-1))-marked
            exact = Q((-1)**m,fac(m-1))*((1-h)+(1-(1-h)**m)/m)
            require(formal==exact, (h,m,formal,exact))
            checks += 1
    print("profile simplex power series PASS",checks)


if __name__=="__main__":
    transforms(25)
