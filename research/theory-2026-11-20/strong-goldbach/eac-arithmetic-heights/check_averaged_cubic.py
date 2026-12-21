#!/usr/bin/env python3
"""Outward rational bounds for the averaged cubic and rank-five estimates."""
from math import factorial, isqrt
from check_damped_endpoint import Q, PI, SCALE, e_low, e_up, ein_bounds, j_upper, require


def root_up(a):
    return Q(isqrt(int(a*SCALE*SCALE))+1, SCALE)


def sieve():
    y = Q(686, 10000)
    a = 1/(1-1/e_low(Q(32, 100)/y-Q(16, 10)))
    b = 1/(1-1/e_low(Q(14, 100)/y-Q(16, 10)))
    require(a<Q(1049,1000) and b<Q(281,100), (a,b))
    require(2*(ein_bounds(Q(23,10))[1]-ein_bounds(-Q(7,10))[0])<Q(107,10), "first tilt")
    require(1+1/e_low(Q(69,100)) < e_low(Q(41,100)), "continuations")
    early = 1/e_low(Q(70,100)/y-Q(43,10))
    low = 2/e_low(Q(139,100)*14-Q(107,10)-Q(56,100))
    mid = 2/e_low(Q(13,10)*21-Q(121,10)-Q(65,100))
    end = 2/e_low(29-18)
    require(early+low+mid+end < Q(34,10000), "positive mass")
    require(a+b*(early+low+mid+end)<Q(106,100), "sieve constant")


def factor(v, radius):
    # Average of exp(-(1+iv)t) for 0<=t<=1/8.
    x = v/8
    cl = sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(14))
    num = (1-1/e_up(Q(1,8)))**2 + 2*(1-cl)/e_low(Q(1,8))
    return min(Q(1), 8*root_up(num/(1+v*v))+radius/16)


def integral():
    mesh = 64
    accum = 0
    for j in range(44*mesh):
        radius = Q(1, 2*mesh)
        v = (2*j+1)*radius
        t = j_upper(v, trapezoid=True) + radius
        t = Q((t*10**7).__ceil__(), 10**7)
        term = e_up(2*t)*factor(v,radius)/(1+Q(j,mesh)**2)**2
        accum += (term*10**10).__ceil__()
    small = Q(accum, mesh*10**10)/(PI*e_low(Q(14,100)))
    T = 14*PI
    j0 = Q(372,100)+4/PI*Q(1946,1000)+Q(184,100)/T-Q(1,5)
    tail = 16*e_up(2*j0-Q(14,100))/(PI*T**4*(4-8/PI))
    total = (small+tail)*Q(106,100)
    slope = (total+Q(15,16))*Q(8,7)
    print("upper millionths on compact range, tail, integral, slope",
          [(t*10**6).__ceil__() for t in (small,tail,total,slope)])
    require(slope < Q(499,100), "averaged cubic")


def rank_five():
    h = Q(6,100)
    c = Q(499,100)*h
    a = (2-c)/8
    gain = 8*(a**2/2-a**3/3)
    low = (1-Q(611,100)*(3*h**2-2*h**3)-(3*(1-h)**2-Q(1,2))*c+gain/2)/6-Q(1,18)
    print("rank (2,3), lower millionths", int(low*10**6))
    require(low > Q(61,10000), "five factors")
    require(2+Q(611,100)*h*h/(2*(1-h))<Q(201171,100000), "upper cubic")


if __name__ == "__main__":
    sieve()
    rank_five()
    integral()
