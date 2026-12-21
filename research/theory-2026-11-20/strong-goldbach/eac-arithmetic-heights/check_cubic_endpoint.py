#!/usr/bin/env python3
"""Upper enclosures for the cubic endpoint estimate, all arithmetic rational."""
from fractions import Fraction as Q
from math import factorial
from finite import require

pi_lo, pi_hi = Q(314, 100), Q(22, 7)


def exp_hi(x):
    require(0 <= x <= 8, x)
    return sum(x**k/factorial(k) for k in range(33)) + x**33/factorial(33)/(1-x/34)


def lower_exp(x):
    return sum(x**k/factorial(k) for k in range(35))


def i2(x):
    return 2*(x-x**3/18+x**5/600-x**7/35280+x**9/3265920)


def exp_int_hi(x):
    return sum(x**j/(j*factorial(j)) for j in range(1, 21)) + x**21/(21*factorial(21))/(1-x/22)


def constants():
    # gamma > H_100 - log(101) > .57
    require(lower_exp(sum(Q(1, k) for k in range(1, 101))-Q(57, 100)) > 101, "gamma")
    require(2*exp_int_hi(Q(1)) < Q(27, 10), "Selberg product")
    require(4*exp_int_hi(Q(3)) < 34, "stopped product")
    require(lower_exp(Q(48, 10)) > 110, "tail probability")
    require(lower_exp(Q(7, 10)) > 2, "log 2")
    require(lower_exp(Q(14)) > 10**5, "stopped tail")
    require(i2(pi_hi) < Q(372, 100), "sine integral")
    m = 32
    small = Q(0)
    for j in range(1, m+1):
        x = pi_hi*j/m
        y = pi_lo*(j-1)/(2*m)
        small += (1-y*y/6+y**4/120)**4*exp_hi(2*i2(x))
    small /= 12*m*lower_exp(Q(114, 100))
    tail = (16*exp_hi(Q(66, 10))/(12*pi_lo**5)
            * (Q(3, 8)*Q(7, 3)*pi_hi+Q(9, 16)))
    result = Q(102, 100)*(small+tail)
    print("cubic estimate in millionths, upward",
          [(x*10**6).__ceil__() for x in (small, tail, result)])
    require(result < Q(33, 2), "endpoint integral")


if __name__ == "__main__":
    constants()
