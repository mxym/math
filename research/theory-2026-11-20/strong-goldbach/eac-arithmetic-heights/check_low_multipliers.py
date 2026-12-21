#!/usr/bin/env python3
"""Finite inequalities at z=1/10 and y=23/100 for the two low multiplier ranks."""
from fractions import Fraction as Q
from check_multiplier_chen import log_bounds, upper_integral
from finite import require


def ceiling(a, b):
    return (a+b-1)//b


def rank_caps(m=100000, scale=10**14, lower=Q(1,10), mark=Q(23,100)):
    require(m % 100 == 0, m)
    z, y = int(m*lower), int(m*mark)
    require(z == m*lower and y == m*mark and 0 < z < y <= m//4, (z,y))
    # prev[j] bounds scale * I_{k-1}(j/m) from above.
    prev = [scale] * (m+1)
    out = {}
    for k in (2, 3, 4):
        cur = [0]*(m+1)
        v = 0
        for j in range(m//k, y-1, -1):
            v += ceiling(m*prev[m*j//(m-j)], j*(m-j))
            cur[j] = v
        single = sum(ceiling(m*prev[m*y//(m-j)], j*(m-j))
                     for j in range(z, y))
        out[k] = Q(2*v+single, 2*scale)
        prev = cur
    return out


def direct_floor():
    debit = upper_integral(
        lambda v: log_bounds(v-1)[1]*log_bounds((v+1)*(4-v)/4)[1]/v,
        Q(2), Q(3), Q(20))
    return 2*(log_bounds(Q(2))[0]+log_bounds(Q(54, 23))[0]-debit)


if __name__ == "__main__":
    d = direct_floor()
    a = rank_caps()
    net = d-4*a[4]
    print("D lower", d)
    print("caps", a)
    print("net lower", net, "A2+A3 upper", a[2]+a[3])
    print("ratio and squared ratio (rounded down in millionths)",
          *[(10**6*(net/(a[2]+a[3]))**e).__floor__() for e in (1, 2)])
    require(net > Q(28768, 10000), net)
    require(a[2]+a[3] < Q(24183, 10000), a)
    require(net > Q(11896, 10000)*(a[2]+a[3]), a)
    require(net**2 > Q(14152, 10000)*(a[2]+a[3])**2, a)
