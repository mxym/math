"""Pure exact arithmetic checks on fixed polynomial-orbit certificates."""
from fractions import Fraction
from math import prod


def value(coeffs, x):
    out = 0
    for c in reversed(coeffs):
        out = out * x + c
    return out


dictionary = (
    (1, 1, 1), (1, 1), (3, 2), (2, -2, 1),
    (-3, -2, 1), (0, -7, 0, 2), (1, 0, 0, 1),
)
good = nonpositive = 0
for coeffs in dictionary:
    d = len(coeffs) - 1
    b = coeffs[-1]
    delta = Fraction(sum(abs(c) for c in coeffs[:-1]), b)
    for a in (2, 3, 7):
        for t in range(1, 81):
            for j in range(6):
                x = a**j * t
                p = value(coeffs, x)
                if p <= 0:
                    nonpositive += 1
                    continue
                assert b * max(0, x - delta)**d <= p <= b * (x + delta)**d
                good += 1

certs = (
    (2, 2, dictionary[:3], ((0, 0, 2, 7), (0, 2, 1, 73),
                            (1, 0, 3, 3), (1, 3, 2, 17))),
    (2, 2, dictionary[:3], ((2, 0, 2, 7), (0, 2, 1, 73),
                            (1, 0, 3, 3), (1, 3, 2, 17))),
    (3, 1, ((2, 1), (2, -2, 1)), ((0, 0, 1, 3), (1, 1, 4, 5))),
    (2, 2, ((0, 1), (1, 3, 1)), ((0, 0, 7, 2), (1, 0, 3, 11),
                                 (1, 1, 2, 29))),
    (2, 3, ((0, 1),), ((0, 0, 8, 3),)),
)
caps = 0
for a, t, polys, witnesses in certs:
    C = max((sum(abs(c) for c in q[:-1]) + q[-1] - 1) // q[-1] for q in polys)
    K1 = 1
    while a**K1 < 2*C+2:
        K1 += 1
    dtop = max(len(q) - 1 for q in polys)
    N = prod(p**e for _, _, e, p in witnesses)
    L = N.bit_length()
    D = sum((len(polys[i])-1)*e for i, _, e, _ in witnesses)
    J = sum((len(polys[i])-1)*j*e for i, j, e, _ in witnesses)
    assert 1 <= D <= dtop*L and 0 <= J <= (1+dtop*K1)*L
    scale = a**J * prod(polys[i][-1]**e for i, _, e, _ in witnesses)
    assert max(0, t-C)**D * scale <= N <= (t+C)**D * scale
    for i, j, _, p in witnesses:
        assert value(polys[i], a**j*t) == p and 1 <= a**j*t <= N+C
        assert p >= 2 and all(p % k for k in range(2,p) if k*k <= p)
        caps += 1

# Rational affine special case: 3, 7, 19, 55, 163.
a, c, t = 3, -2, 4
qs = [Fraction(a**j*t-c,a-1) for j in range(5)]
assert qs == [3, 7, 19, 55, 163]
assert all(y == a*x+c for x,y in zip(qs,qs[1:]))
N = int(qs[0]**3 * qs[2] * qs[4]**2)
M, J = 6, 10
scaled = Fraction((a-1)**M*N,a**J)
assert max(0,t-abs(c))**M <= scaled <= (t+abs(c))**M

print("PASS: positive root inequalities =",good,"nonpositive skipped =",nonpositive)
print("PASS: exact aggregate certificates =",len(certs),"observation bounds =",caps)
print("PASS: rational negative-shift affine fixture")
