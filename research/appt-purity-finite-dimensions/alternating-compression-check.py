"""Exact checks for adaptive row selection and the degree-seven polynomial."""
from fractions import Fraction as Q
from math import isqrt

b, M, C, s = Q(1,42), 2+Q(1,42), Q("1.423"), Q(".857")
n = 21


def check(value):
    if not value:
        raise ArithmeticError("comparison failed")


def lower_sqrt(x):
    return Q(isqrt(x.numerator*10**16//x.denominator),10**8)


def upper_sqrt(x):
    return lower_sqrt(x)+Q(1,10**8)


def row_sum():
    check(C*C > M and n*b < s < 1)
    total = 0
    for j in range(n):
        a = Q(".8795")-Q(".00023")*j-Q(".00003")*j*j
        d = s-(j+1)*b/2
        p = j*b*b/(4*d)
        e = b+p
        check(0 < e < s < a < 1)
        z = lower_sqrt(1-s/a)
        r = lower_sqrt(1-e/a)
        w = (1-z)/(1+z)
        check(1+C/a < ((1+w)/(1-w))**2)
        cost = s*(s+(j-1)*b)*j*b*b/(4*d*d)
        check(0 < r*(r+z)**2/(1+r)**2 < Q(".4"))
        amount = 1-a-p-cost/(1-s)-(1+2*w)*e*C/(4*a)
        check(amount > 0)
        total += amount*a*r*(r+z)**2/(1+w*C/(4*a))
    check(total > Q("1.332"))
    print(f"OK: {n} row comparisons, sum > 1.332")


def budget():
    c = (n+1)*b/2
    d = s-c
    v = (n-1)*b/(2*(s-b))
    p = (n-1)*b*b/(4*d)
    g = Q(1,2)+v/3+v*v/(4*(1-v))
    check(0 < v < 1 and s/d < Q("1.441"))
    check((s+2*b+p)*s*g/(s-b)**2 < Q(".701"))
    x, u = Q(".42"), Q(".41")
    check(1-x/(1-c) > u and 2*u*u < M-2*x)
    check(u*u*(M-2*x-u*u) < x*x)
    check(Q(".701")*(M-u*u)+Q(".039")*M/4 < Q("1.321"))
    print("OK: cumulative upper bound < 1.321")


def odd_power():
    t, D = Q(".0218"),Q(".00715")
    z = upper_sqrt(M/2-(s-b)**2)
    check((z+b/2)*((z*(z+b/2))**3-t) < D)
    check((6*t/7)**6*t/7 < D**6)
    L = (s-b/2)*((s*(s-b/2))**3-t)
    check(L > 0)
    for j,h in [(1,".0643"),(2,".1055")]:
        check(j*b/2*((M/2)**3+t)+D < Q(h)*(L+D))
    print("OK: degree 7, one and two largest Schmidt weights")


def finish():
    h, m, u = Q(".0643"),Q(".1055"),Q("1.32")
    c = 1/(1-m/2)
    rad = Q(4,3)*m*c**3*Q(27,256)
    check(1+2*m*c*c+m*m*c+2*upper_sqrt(rad) < (1-2*h)*u*u)
    R = Q(".772")
    check(0 < M-2*(1-b/2)**2 < M-2*(s-b/2)**2 < R*R)
    # The derivative in f is positive for 0 <= y <= u.
    check(2*(s-b/2)/R > u/2)
    check((1-s)*u < R)
    check(s+(1-s)*(1+u*u)/2 > b*c+u*R)
    print("OK: hyperplane estimate and strict final comparison")


if __name__ == "__main__":
    row_sum()
    budget()
    odd_power()
    finish()
