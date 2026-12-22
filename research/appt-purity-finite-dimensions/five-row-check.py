"""Exact row comparisons for five negative squares, Python 3.10+."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("hyperplane-uniform-check.py")))
Poly, check, certify = (base[s] for s in ("Poly", "check", "certify"))
x = Poly({(1, 0): 1})
X = x*x
H = 1+X


def positive(f, interval, depth=0):
    """Prove positivity of a univariate polynomial by coefficient tests."""
    if depth == 0:
        d = lcm(*(v.denominator for v in f.values()))
        f = Poly({k: int(v*d) for k, v in f.items()})
    if certify(f, interval)[2] > 0:
        return 1
    if depth >= 10:
        raise ArithmeticError(f"could not certify {interval}")
    a, b, c = interval
    return (positive(f, (2*a, a+b, 2*c), depth+1)
            +positive(f, (a+b, 2*b, 2*c), depth+1))


def complete(q, scale):
    a, b, c = q(1,0,0), q(0,1,0), q(0,0,1)
    d = q(1,1,0)-a-b
    e = q(1,0,1)-a-c
    f = q(0,1,1)-b-c
    # The completed upper bound has numerator A + D*M + B*M^2.
    return -c, -4*c*scale, e*e-4*c*a, 2*e*f-4*c*d, f*f-4*c*b


def simple():
    scale = 96*X

    def q(t, m, l):
        b = t-m
        g = t+X*m-(H-x)*l
        c = H*(m-l)
        r = x*l
        return ((96*X+48)*g*g+scale*(Q(1,2)*l*l-r*c-(H*H-1)*(m-l)**2+4*l*g)
                +X*(-24*g*r+3*r*r+32*b*r))

    return complete(q, scale)


def ranges():
    # Values of beta multiplied by H^2.
    return [((85,95,100), Q(".2")*H*H),
            ((95,172,100), Q(".2")*H*H),
            ((170,340,100), (Q(".06")*H+Q(".82"))*X),
            ((339,490,100), Q("1.44")*H)]


def check_simple(lo=Q("1.8"), hi=Q("2.21"), cost=Q(".026")):
    check(Q(".85")**2*Q(".58") < Q(".42"))
    check(1+Q("4.9")**2 >= 25)
    check((1+Q("3.39")**2)*Q(".08") < 1 < (1+Q("3.4")**2)*Q(".08"))
    cap = lambda h: (Q(".06")+Q(".82")*h)*(1-h)
    check(cap(1/(1+Q("1.7")**2)) > Q(".2") > cap(1/(1+Q("1.72")**2)))
    check(cap(Q(".58")) >= Q(".2"))
    minus_c, den, a, d, b = simple()
    boxes = 0
    for i, (interval, beta) in enumerate(ranges()):
        B = b if i else Q(".2")*den
        boxes += positive(minus_c, interval)
        boxes += positive(b if i else B-b, interval)
        boxes += positive(X*d-2*B, interval)
        if i < 3:
            boxes += positive(lo**2*den-a, interval)
        for v in (lo,hi):
            r = Q(".165")+Q(".0875")*v*v
            check(Q(".04")*r < cost)
            p = -cost*H*H+r*H-Q(".5")
            boxes += positive((v*v*den-a)*beta*beta-d*beta*p-B*p*p, interval)
    print(f"OK: universal row polynomial, {boxes} boxes")


if __name__ == "__main__":
    check_simple()
