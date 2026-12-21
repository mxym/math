#!/usr/bin/env python3
"""One-sided rational integration for the averaged Chen lower bound."""
from fractions import Fraction as Q

from finite import require

SCALE = 10**15
STEPS = 512


def below(x):
    return Q((x * SCALE).__floor__(), SCALE)


def above(x):
    return Q((x * SCALE).__ceil__(), SCALE)


def log_bounds(x):
    require(1 <= x <= 3, ("logarithm domain", x))
    y = (x-1)/(x+1)
    y2 = y*y
    p, total = y, 0
    for j in range(14):
        total += 2*p/(2*j+1)
        p *= y2
    return below(total), above(total+2*p/(29*(1-y2)))


def upper_integral(f_upper, a, b, bound_second):
    h = (b-a)/STEPS
    partial = sum(above(f_upper(a+h*Q(2*i+1, 2))) for i in range(STEPS))
    return above(h*partial+bound_second*(b-a)*h*h/24)


def constants():
    t, z, y = Q(49999, 100000), Q(94, 1000), Q(353, 1000)
    x = Q(22,100)
    s = t/z
    require(5 < s < 6 and 1 < (t-y)/z < 3, "linear sieve ranges")
    require(1 < (t-x)*5 and 5*t < 3, "switched linear sieve")
    require(Q(1,3) < y < (1-z)/2, "only one small factor")
    require(2 < s-2 < 4 and z > Q(9,100) and 1-2*y < Q(3,10),
            "midpoint bound intervals")
    lead = log_bounds((s-1)*(t/y-1))[0]
    loss = upper_integral(
        lambda v: log_bounds(v-1)[1]/v *
                  log_bounds((v+1)*(s-v-1)/(s-1))[1],
        Q(2), s-2, Q(100))
    direct = below((lead-loss)/t)
    switched = upper_integral(
        lambda u: log_bounds((1-y-u)/y)[1]/(u*(1-u)),
        z, 1-2*y, Q(10000))
    margin = below(direct - (1-x)*switched/(t-x))
    margin20 = below(direct - Q(4,5)*switched/(t-Q(1,5)))
    margin0 = below(direct-switched/t)
    print("direct lower", direct, "switched integral upper", switched)
    print("net lower at .22, .20, 0", margin, margin20, margin0)
    require(margin > Q(1,2000), margin)
    require(margin20 > Q(45,1000), margin20)
    require(margin0 > Q(29,100), margin0)


if __name__ == "__main__":
    constants()
