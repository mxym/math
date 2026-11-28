from collections import defaultdict
from fractions import Fraction as F
from math import comb, exp, fsum, log, pi, sqrt
from itertools import product


def binom(n, p):
    return [comb(n, i) * p**i * (1-p)**(n-i) for i in range(n+1)]


def convolve(a, b):
    c = defaultdict(F)
    for x, p in a.items():
        for y, q in b.items():
            c[tuple(s+t for s, t in zip(x, y))] += p*q
    return dict(c)


def quotient(z):
    return z[0] % 2, z[1] % 3, z[2]


panels = points = energies = 0
for n, m, a in product(range(2, 6), range(4, 7), (F(1, 3), F(1, 5))):
    b = F(2, 5)
    full = {(0, 0, 0): F(1)}
    for step, p, repetitions in (((2, 0, 0), a, n), ((0, 3, 0), b, m)):
        for _ in range(repetitions):
            full = convolve(full, {(0, 0, 0): 1-p, step: p})
    shifts = {(0, 0, 0): F(1)}
    for step, p in (((5, -2, 1), F(1, 9)), ((-1, 4, 2), F(2, 11))):
        shifts = convolve(shifts, {(0, 0, 0): 1-p, step: p})
    joint = convolve(full, shifts)
    q = defaultdict(F)
    for z, p in joint.items():
        q[quotient(z)] += p
    assert dict(q) == {quotient(z): p for z, p in shifts.items()}
    bx, by = binom(n, a), binom(m, b)
    for s in (2, 3, 4):
        assert sum(p**s for p in joint.values()) == (
            sum(p**s for p in q.values()) * sum(p**s for p in bx) * sum(p**s for p in by)
        )
        energies += 1
    assert max(joint.values()) == max(q.values()) * max(bx) * max(by)
    cx, cy, vx, vy = 2*n*a, 3*m*b, 4*n*a*(1-a), 9*m*b*(1-b)
    second = sum(p*((x-cx)**2/vx+(y-cy)**2/vy) for (x, y, z), p in joint.items())
    assert second == 2+sum(p*(x*x/vx+y*y/vy) for (x, y, z), p in shifts.items())
    panels += 1
    points += len(joint)

# These numerical panels check the continuous Gaussian constants, not error estimates.
# Exact panels above check the quotient identities including nonzero physical shifts.
def entropy(prob, s):
    if s is None:
        return -log(max(prob))
    if s == 1:
        return -fsum(x*log(x) for x in prob if x > 0)
    return log(fsum(x**s for x in prob))/(1-s)


def gauss(s):
    if s is None:
        return log(2*pi)/2
    if s == 1:
        return (log(2*pi)+1)/2
    return log(2*pi)/2+log(s)/(2*(s-1))


def values(n, p):
    # Stable generation around a mode, working only with ratios of neighbours.
    mode = int((n+1)*p)
    b = [0.]*(n+1)
    b[mode] = 1.
    for i in range(mode, 0, -1):
        b[i-1] = b[i]*i*(1-p)/((n-i+1)*p)
    for i in range(mode, n):
        b[i+1] = b[i]*(n-i)*p/((i+1)*(1-p))
    z = fsum(b)
    return [x/z for x in b]


scales = 0
for n, m in ((128, 1024), (256, 4096), (512, 16384)):
    a, b = .25, .5
    px, py = values(n, a), values(m, b)
    log_d = .5*log(n*a*(1-a)*m*b*(1-b))
    for s in (.25, .5, 1, 2, 4, None):
        assert abs(entropy(px, s)+entropy(py, s)-log_d-2*gauss(s)) < .04
        scales += 1

# For orders 1+1/k verify positivity of a growing exact lower bound
# on the log of the all-success term, using log(m)<sqrt(m).
divergences = 0
for k in range(1, 21):
    last = F(0)
    for t in range(4*(k+1), 4*(k+1)+5):
        m = t*t
        lower = F(m*m, k)*(F(m-1, 2)-(k+1)*t)
        assert lower > last
        last = lower
        divergences += 1

print('entropy panels / joint masses / exact powers / scale sanity / divergence bounds:',
      panels, points, energies, scales, divergences)
