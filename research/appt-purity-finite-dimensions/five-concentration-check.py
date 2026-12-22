"""Rational scalar and polynomial checks for the rank-five concentration argument."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
rank = run_path(str(here/"rank-twelve-check.py"))
weight = run_path(str(here/"second-weight-check.py"))
row = run_path(str(here/"five-row-check.py"))
x, X, H, check = (row[s] for s in ("x","X","H","check"))
ell0, ell = Q("2.5615528"), Q("2.562")
c, alpha = ell0**2/20, ell0/10
p0 = Q(".5727806")
delta = 1-c-(c+alpha)**2/(1-c)
parts = list(rank["graphs"]["partitions"](5))
caps = {Q(v):Q(m) for v,m in [
    ("2.14",".5"), ("2.16",".55"), ("2.18",".6"),
    ("2.20",".65"), ("2.22",".70"), ("2.23",".75")]}


def cubic():
    check(2 < ell0 < 3 and (ell0**2+ell0-2)*(ell0-2) < 4)
    check(c > p0*p0 > Q(".3280776") and alpha < Q(".25616"))
    check(1-2*c-alpha < Q(".08769") and delta < Q(".164"))
    h, beta, a, z = map(Q, (".4325",".41","4.4",".833"))
    check(h*(1+4*c) > 1 and (4*h/(1+h)-1)*h < Q(".09"))
    check(4*beta*beta > 1-c and -Q(".5")+beta*(Q(".25")+a/2) > 0)
    for d in (Q(0),Q(".164")):
        D = Q(".08769")
        e2 = 2*D-d
        b = Q("1.25616")*D-e2/2+Q(".09")*d
        b += beta*(D/2+e2/4-3*d/4+(a*e2+(Q(".672")-d)/a)/2)
        bound = 1-3*d/2-b
        check(bound > Q(".71")*(1-d) and bound > z**3)
        check((bound-z**3)**2 > (1-d-z*z)**3)
    check(h < Q(".625")*z*z and h < Q(".52")*z)
    for G in parts:
        rank["graphs"]["positive_pivots"](G,ell)
    v = Q("1.65")
    for t in (Q(".101"), Q(".167")):
        check(2*t-(1+v*v)*t*t > delta)
    rank["pre"]["compare"](p0,v,Q(".101"),ell,Q("6.67"))
    check(Q(".77")**2 < Q(".375")/Q(".625"))
    check(1+1/(2*Q(".77")**2) < Q("1.85"))
    check(1+1/(4*(1-Q(".625")**2)) < Q("1.42"))
    check(1+Q(".77")**2-Q(".77") > Q(".82"))
    check(2/Q(".82") < v*v and Q("1.42")/Q(".82")**2 < v*v)


def marginal():
    # Multiply all three variables in the row bound by X.
    def q(t, j, l):
        M = H*j+(H*Q(".5")-1)*l
        T, L = X*t, X*l
        g = T+X*M-(H-x)*L
        r = x*L
        return ((96*X+48)*g*g
                +96*X*(Q(".5")*L*L-r*H*(M-L)-(H*H-1)*(M-L)*(M-L)+4*L*g)
                +X*(-24*g*r+3*r*r+32*(T-M)*r))

    c2, den, a, d, b = row["complete"](q,96*X*X*X)
    domain = (95,135,100)
    check(Q(".52")*(1+Q(".95")**2) < 1 < Q(".36")*(1+Q("1.35")**2))
    v, fac = Q("2.23"), Q(".81")
    tests = [c2,b,H*d-2*b,(v*v*den-a)*H*H-fac*d*H-fac*fac*b]
    count = sum(row["positive"](f,domain) for f in tests)
    check(Q(".75")*(1-Q(".52")) >= Q(".36"))
    check((1-(1-fac)*Q(".167"))**2*Q(18,49) > 1-2*c)
    return count


def corrected(m,v):
    X, z, J, test = weight["forms"](v*v,True,correction=1-m)
    a,b = m.numerator,m.denominator
    t = isqrt(10**6*b//a)+1
    check(t*t*m >= 10**6)
    return (weight["verify"](test(14*(b-a)*J,15*(b*J+4*a*z)),(850,t,1000))
            +weight["verify"](test(14*(X-1)*J,15*(X*J+4*z)),(t,1691,1000)))


def concentration():
    v, hi = Q("2.23"), Q(".1433")
    for t in (hi, Q(".167")):
        check(2*t-(1+v*v)*t*t > delta)
    check(1-2*(c-v*v*hi*hi)/(1-hi)**2 < Q(".385"))
    r = Q(".233")
    intervals = rank["omitted"](Q(0),hi,v,r,0,c,alpha)
    check((1-2*r*r)/(1+ell) > Q(".25"))
    check((1-Q(".385"))/2-r*r > Q(".25"))
    check(Q(".94")*Q(".06") > r*r)
    check(Q(".385")*(1+Q(".8")**2) < Q(".8")**2)
    return intervals


if __name__ == "__main__":
    cubic()
    n = marginal()
    b = sum(corrected(m,v) for v,m in caps.items())
    for inner in (False, True):
        test = weight["forms"](Q("2.14")**2,inner)[-1]
        b += weight["verify"](test(61,100,inner),(850,1691,1000))
    r = concentration()
    print(f"OK: {n} marginal intervals, {b} weight rectangles, {r} quartic intervals")
