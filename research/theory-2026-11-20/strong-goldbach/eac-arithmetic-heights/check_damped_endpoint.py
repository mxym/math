#!/usr/bin/env python3
"""Rational upper enclosure of the damped endpoint integral and stopping constants."""
from fractions import Fraction as Q
from math import factorial, isqrt
from finite import require

SCALE = 10**16
PI = Q(314, 100)


def e_low(t):
    require(t >= 0, t)
    return sum(t**i/factorial(i) for i in range(50))


def e_up(t):
    require(0 <= t <= 16, t)
    return e_low(t) + t**50/factorial(50)/(1-t/51)


def ein_bounds(t):
    # Integral from 0 to 1 of (exp(tx)-1)/x
    v = sum(t**i/(i*factorial(i)) for i in range(1, 21))
    err = abs(t)**21/(21*factorial(21))/(1-abs(t)/22)
    return v-err, v+err


def check_sieve():
    def diff(a, b):
        return 2*(ein_bounds(Q(a))[1]-ein_bounds(Q(b))[0])
    require(diff(0, -1) < Q(160, 100), "negative factors")
    require(diff(1, -1) < Q(43, 10), "positive factors")
    require(diff(Q(5, 2), Q(-1, 2)) < Q(121, 10), "first stops")
    require(diff(3, 0) < 17, "late stops")
    require(1+1/e_low(Q(1, 2)) < e_low(Q(48, 100)), "damped remainder")
    y = Q(6001, 100000)
    a = 1/(1-1/e_low(Q(30, 100)/y-Q(16, 10)))
    b = 1/(1-1/e_low(Q(14, 100)/y-Q(16, 10)))
    require(a < Q(1036, 1000) and b < 2, (a, b))
    early = 1/e_low(2*Q(39, 100)/y-Q(43, 10))
    stops = 2/e_low(Q(13, 10)*16-Q(121, 10)-Q(65, 100))
    later = 2/e_low(30-18)
    require(early+stops+later < Q(1, 1000), "stopping sum")


def j_upper(v, trapezoid=False):
    m = 512 + (12*(1+v*v)).__ceil__()
    # Step exp((-1+i*v)/m), real and imaginary parts rounded down.
    x, y = Q(-1, m), v/m
    require((x*x+y*y)*10000 <= 1, "Taylor radius")
    a, b, c, d = Q(1), Q(0), Q(1), Q(0)
    for k in range(1, 9):
        c, d = (c*x-d*y)/k, (c*y+d*x)/k
        a, b = a+c, b+d
    r, s = int(a*SCALE), int(b*SCALE)
    h, w = SCALE, 0
    total = 0
    for k in range(1, m+1):
        h, w = (h*r-w*s)//SCALE, (h*s+w*r)//SCALE
        dist = isqrt((SCALE-h)**2+w*w)+1
        total += (dist+k-1)//k + 6
    if trapezoid:
        square = 1+v*v
        root_up = Q(isqrt(int(square*SCALE*SCALE))+1, SCALE)
        return Q(total, SCALE) + root_up/(2*m) + square**2/(12*m*m)
    return Q(total, SCALE) + (1+v*v)/(4*m)


def check_integral():
    mesh = 32
    accum = 0
    for j in range(44*mesh):
        v = Q(2*j+1, 2*mesh)
        jhi = j_upper(v) + Q(1, 2*mesh)
        t = Q((jhi*10**7).__ceil__(), 10**7)
        term = e_up(2*t)/(1+Q(j, mesh)**2)**2
        accum += (term*10**10).__ceil__()
    small = Q(accum, mesh*10**10)/(PI*e_low(Q(14, 100)))
    require(e_low(Q(1946, 1000)) > 7, "log 7")
    j0 = Q(372, 100)+4/PI*Q(1946, 1000)+Q(184, 100)/(14*PI)-Q(1, 5)
    tail = e_up(2*j0-Q(14, 100))/(PI*(14*PI)**3*(3-8/PI))
    total = (small+tail)*Q(104, 100)
    print("integral parts and total, upper millionths",
          [(t*10**6).__ceil__() for t in (small, tail, total)])
    require(total < Q(511, 100), "damped endpoint")


if __name__ == "__main__":
    check_sieve()
    check_integral()
