"""Exact polynomial and endpoint checks for cubic-center.md. Python 3 standard library."""

from fractions import Fraction as Q


def check_pair():
    # After clearing denominators, degree <= 10 in each of a,b.
    # Thirteen distinct nodes per variable suffice by polynomial interpolation.
    for a in range(13):
        for b in range(13):
            x, y, u, v = a*a, b*b, (a-b)**2, a*b
            den = (1+x)*(1+y)
            gap = x*(1+3*x*x)*(1+y)**3 + y*(1+3*y*y)*(1+x)**3
            gap -= v*(den**3 + (den-v*(2+x+y))**3)
            first = v**4 - 3*v**3 + 3*v**2 - 2*v + 3
            second = v*(3*v**4 - 6*v**3 - 3*v**2 + 10*v + 12)
            third = (1+v)*(3*v**5 - 9*v**4 + 28*v**2 - 7*v + 1)
            assert gap == u*(first*u*u + second*u + third)
    assert 49 < 103 and 81 < 120


def phi(x):
    return x*x*(1-x)*(1+x*x)/(1+x)**2


def derivative_numerator(poly, power):
    # d/dx [P/(1+x)^power] has numerator (1+x)P' - power*P.
    return [(i-power)*c + (i+1)*d for i, (c, d) in
            enumerate(zip(poly, poly[1:]+[0]))]


def check_simplex():
    # Clearing denominators in each identity gives degree <= 7.
    for i in range(11):
        x = Q(i, 11)
        r = (1-x)/(1+x)
        assert phi(x) == x*x*(1-x)*(1+r**3)/2 + x**3*r**3
        assert 5*x/36-phi(x) == x*(2*x-1)*(3*x-1)*(6*x*x-x+5)/(36*(1+x)**2)
        q = 3*x**4 - 25*x**3 + 46*x*x - 37*x + 33
        assert Q(5, 36)-phi(x)-2*phi((1-x)/2) == x*(3*x-1)**2*q/(36*(3-x)**2*(1+x)**2)
    p = [0, 0, 1, -1, 1, -1]
    for i in [2, 3]:
        p = derivative_numerator(p, i)
    assert sum(c*Q(1, 3)**i for i, c in enumerate(p)) < 0
    assert derivative_numerator(p, 4) == [-18, 54, -60, -60, -30, -6]


def check_bounds():
    for r in [2, 3]:
        k, j = r*(r-1)//2, r*(r+1)//2
        assert k*Q(1, r)**3 + j*Q(k, r*j)**3 == Q(5, 36)
        assert j*(Q(1, r)-Q(1, 6)) == 1
    assert Q(9, 80)+Q(27, 1024) < Q(5, 36)
    assert Q(27, 256) < Q(5, 36)
    assert Q(2, 3)**10 < Q(1, 3)
    for r in (3, 4):
        v, d = Q(r-1, 2*r), Q(r-1, 2)
        assert v/r + d**3/(1+d)**4*(1-v)**2 <= Q(5, 36)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_pair()
    check_simplex()
    check_bounds()
    print("Centered cubic: pair and simplex identities, derivatives and endpoints verified.")
