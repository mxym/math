"""Rational certificates for the rank-19 criterion. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

graphs = run_path(str(Path(__file__).with_name("four-nine-check.py")))
check = graphs["check"]


def cubic():
    beta, h = Q(".39"), Q(".461")
    check(h*h >= Q(".212") and (2*beta)**2 >= Q(".606"))
    check((4*h/(1+h)-1)*h <= Q(".121") and Q(".066")*Q("1.212") <= Q(".08"))
    check(2*Q(".066")-Q(".066")**2 <= Q(".128"))
    check(-Q(".5")+beta*(Q(".25")+2) > 0)
    for d in [0, Q(".128")]:
        e2 = Q(".132")-d
        b = Q(".08")-e2/2+Q(".121")*d
        b += beta*(Q(".033")+e2/4-3*d/4+2*e2+(Q(".606")-d)/8)
        bound = 1-3*d/2-b
        x = Q(".87")
        check(bound > Q(".71")*(1-d))
        check(bound > x**3 and (bound-x**3)**2 > (1-d-x*x)**3)
    check(h < Q(".8")*x*x)
    for t in [Q(".13"), Q(".102")]:
        check(2*t-Q(29,4)*t*t > Q(".128"))
    check((1-Q(".102"))**2*Q(7,18)+Q(25,4)*Q(".102")**2 < Q(".394"))
    t = Q(".089")
    check(2*t-Q(25,4)*t*t > Q(".128"))
    check((1-t)**2*Q(".43")+Q(21,4)*t*t < Q(".402"))


def lower_spectral(r, s):
    a, b = Q(r-1), Q(r)
    for i in range(24):
        x = (a+b)/2
        if (x*x+x-s)*(x-r+1) <= s*s:
            a = x
        else:
            b = x
    return a


def rank(k):
    r = (1+isqrt(1+8*k))//2
    s = k-r*(r-1)//2
    check(0 < s < r)
    l = lower_spectral(r, s)
    c = l*l/(4*k)
    delta = 1-2*c-l/(2*k)
    check(c >= Q(".394") and 0 <= delta <= Q(".066"))
    d = 2*delta-delta*delta
    if k == 24:
        check(c > Q(".402"))
        ell = Q("6.2151")
        count = 0
        for g in graphs["partitions"](k):
            graphs["positive_pivots"](g, ell)
            count += 1
        print(f"k=24, {count} strict partitions checked")
        L = Q(5)
    else:
        # A^2 + A has row sums at most 2k.
        ell = Q(isqrt((8*k+1)*10**12)+1, 2*10**6)-Q(1,2)
        check(ell*ell+ell >= 2*k)
        L = Q(21,4)
    t = next(Q(j,10000) for j in range(1,891)
             if 2*Q(j,10000)-(1+L)*Q(j,10000)**2 > d)
    check(2*Q(".102")-(1+L)*Q(".102")**2 > d)
    m = L*t*t
    u = c*(ell-2*c)
    a = u*(1-t)**2+2*c*(1+ell)*m
    b = 2*u*t*(1-t)-4*c*(1+ell)*m
    f = u*t*t-m*(ell-2*c*(1+ell))
    check(a > 0 and 4*a*f > b*b)
    print(f"k={k}, t*={t}, positive quadratic")


if __name__ == "__main__":
    cubic()
    for k in [14,16,19,23,24,25,26,30,31,32,33,39,40,41,49,50]:
        rank(k)
    print("OK: rank 19 and above, also 14 and 16")
