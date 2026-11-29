from fractions import Fraction as F
from itertools import product
from math import prod


def grids(B, k):
    assert B >= 33 and B % 2
    return [range(B, 3*B+1, 2)] + [
        range(B**j-8*B, B**j+8*B+1, 2) for j in range(2, k+1)
    ]


def round_half_up(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def choose(B, D, x):
    d = B+2*round_half_up((B*x-B)/2)
    assert d in D[0]
    h, R = d, B
    assert abs(F(h, R)-x) <= F(1, B)
    for j, Dj in enumerate(D[1:], 2):
        t = round_half_up(B**j*(x/F(h, R)-1)/2)
        assert abs(t) <= 4*B
        d = B**j+2*t
        assert d in Dj
        h, R = h*d, R*B**j
        assert abs(F(h, R)-x) <= F(4, B**j)
    return h, R


cases = levels = 0
for B, k in product((33, 35, 47, 65), range(1, 6)):
    D = grids(B, k)
    H = prod(d for Dj in D for d in Dj)
    targets = {F(1)+F(2*i, 768) for i in range(769)}
    for i in range(B):
        # First-grid exact ties and their two nearby rational sides.
        x = 1+F(2*i+1, B)
        for j in (-1, 0, 1):
            targets.add(x+F(j, B**(k+2)))
    for x in sorted(targets):
        h, R = choose(B, D, x)
        assert H % h == 0
        assert R == B**(k*(k+1)//2)
        cases += 1
        levels += k
    # Integer upper bound on the bit length, rounding log B upward.
    assert 2*H.bit_length() <= 9*k*(k+5)*B*B.bit_length()

gaps = net_points = 0
for B, k in product((33, 35, 41), (1, 2)):
    D = grids(B, k)
    R = B**(k*(k+1)//2)
    net = sorted({prod(t) for t in product(*D)} & set(range(R, 3*R+1)))
    assert net[0] == R and net[-1] == 3*R
    # Every point between two consecutive net points is within half
    # their spacing of at least one of them. This checks all real x.
    assert 8*R >= B**k*max(y-x for x, y in zip(net, net[1:]))
    gaps += len(net)-1
    net_points += len(net)
print(f"Rational mantissas={cases}; checked refinement levels={levels}; "
      f"complete finite nets=6; net points={net_points}; gaps={gaps}")
