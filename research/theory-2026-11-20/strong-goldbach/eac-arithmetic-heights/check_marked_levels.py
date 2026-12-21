#!/usr/bin/env python3
"""Rational enclosures for the marked Rosser levels and four-prime thresholds."""
from fractions import Fraction as Q

from finite import require
from check_multiplier_chen import log_bounds, above, below
from check_low_multipliers import rank_caps

Z, D, THETA = Q(3,25), Q(554,1000), Q(7,32)
MESH, INNER = 20000, 5000


def level_at(x):
    return min((1+x)/2, 1-(THETA+3*x)/2, Q(5,3)-THETA-4*x)-Q(1,5000)


def integral_table():
    # Left and right bounds for the primitive of log(t-1)/t starting at 2.
    lo, hi = [Q(0)], [Q(0)]
    previous = 0
    for j in range(1, INNER+1):
        v = 2 + Q(j, INNER)
        left, right = log_bounds(v-1)
        lo.append(below(lo[-1]+previous/INNER))
        hi.append(above(hi[-1]+right/(INNER*v)))
        previous = left/v
    return lo, hi


def lower_sieve(lo):
    s = D/Z
    m = (s-4)*INNER
    require(4 < s < 5 and m <= INNER, s)
    a = log_bounds((s-1)/2)[0] + log_bounds(Q(2))[0]
    # Integrate the increasing primitive against 1/(t+1).
    for j in range(m.__floor__()):
        a += below(lo[j]/(3*INNER+j+1))
    return below(2*a/D)


def debit_table(hi):
    table = {Z: Q(0)}
    for j in range(int(Z*MESH), int(Q(23,100)*MESH)):
        u, v = Q(j,MESH), Q(j+1,MESH)
        d = min(level_at(u),level_at(v))
        require(2*d-u <= 1-Q(1,3000), (u,d))
        require(THETA+2*d+3*v <= 2-Q(1,3000), (v,d))
        require(THETA+Q(1,3)+d+4*v <= 2-Q(1,6000), (v,d))
        require(1 < (d-v)/Z and (d-u)/Z < 4, d)
        require(d-2*u < Q(1,2), u)
        index = max(0, (((d-u)/Z-3)*INNER).__ceil__())
        loss = above((1+hi[index])/(MESH*u*(d-v)))
        table[v] = table[u]+loss
    return table


def run(y, base, debit, ranks, minimum):
    require(Z+4*y >= 1 and y < Q(1,4), y)
    a = rank_caps(500000, lower=Z, mark=y)
    direct = base-debit[y]
    net = direct - (4*a[4] if ranks == 2 else 0)
    norm = sum(a[k] for k in range(2,2+ranks))
    ratio = net/norm
    print("y", y, "direct lower", direct, "A caps", a)
    print("net lower", net, "norm upper", norm)
    print("mean, second moment, absolute second moment (floored millionths)",
          *[(10**6*x).__floor__() for x in (ratio,ratio**2,net*ratio)])
    require(ratio > minimum, ratio)


if __name__ == "__main__":
    lo, hi = integral_table()
    base, debit = lower_sieve(lo), debit_table(hi)
    print("T0 lower",base)
    run(Q(11,50), base, debit, 3, Q(134,100))
    run(Q(57,250), base, debit, 2, Q(13,10))
