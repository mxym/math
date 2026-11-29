from fractions import Fraction as Q
from itertools import product
from math import comb, lcm
from random import Random


def eval_poly(poly, x):
    def mon(a):
        t = Q(1)
        for y, d in zip(x, a):
            t *= y ** d
        return t
    return sum(v * mon(a) for a, v in poly.items())


def shifted(poly, b, e):
    ans = {}
    for a, v in poly.items():
        for k in product(*(range(z + 1) for z in a)):
            u = v
            for i, j, z in zip(a, k, b):
                u *= comb(i, j) * z ** (i-j) * e ** j
            ans[k] = ans.get(k, Q(0)) + u
    return ans


rng = Random(51173)
mixes = monomials = parity_words = slot_tests = 0
for _ in range(140):
    dim = rng.randrange(1, 4)
    zero = (0,) * dim
    b = [Q(rng.randrange(-4, 5), 7) for _ in range(dim)]
    source = {}
    for __ in range(5):
        a = tuple(rng.randrange(3) for _ in range(dim))
        source[a] = Q(rng.randrange(-4, 5), 5)
    source[zero] = source.get(zero, Q(0)) + Q(1, 2) - eval_poly(source, b)
    for j in range(2, 50):
        eps = Q(1, 2**j)
        poly = shifted(source, b, eps)
        p0 = poly.pop(zero)
        s = sum(map(abs, poly.values()))
        if s < min(p0, 1-p0):
            break
    else:
        raise AssertionError("interior rescaling did not terminate")
    assert p0 == Q(1, 2)
    supplies = [2*abs(w) for w in poly.values() if w] + [p0-s, 1-p0-s]
    denominator = lcm(*(w.denominator for w in supplies))
    assert sum(w * denominator for w in supplies) == denominator
    assert all(w >= 0 and (w * denominator).denominator == 1 for w in supplies)
    slot_tests += len(supplies)
    y = [Q(rng.choice([-3, -2, -1, 1, 2, 3]), 5) for _ in range(dim)]
    mix = p0-s
    for a, w in poly.items():
        if not w:
            continue
        bias = [y[i] for i, k in enumerate(a) for __ in range(k)]
        positive = Q(0)
        for bits in product([-1, 1], repeat=len(bias)):
            prob, parity = Q(1), 1
            for k, v in zip(bits, bias):
                prob *= (1 + k*v) / 2
                parity *= k
            if parity * w > 0:
                positive += prob
            parity_words += 1
        mix += 2 * abs(w) * positive
        monomials += 1
    assert mix == eval_poly(source, [v + eps*u for v, u in zip(b, y)])
    mixes += 1

# Exactly integer-valued dominant-embedding trace example. Pair arithmetic
# represents a + b*s, for s^2=-1 in the spectral polynomial and s^2=2
# in the coefficient field. No complex floating point is used.
def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b, d):
    return (a[0]*b[0] + d*a[1]*b[1], a[1]*b[0] + a[0]*b[1])


def pow_pair(a, n, d):
    res = (1, 0)
    while n:
        if n & 1:
            res = mul(res, a, d)
        a = mul(a, a, d)
        n //= 2
    return res


coefs = [(1, 0)]
bases = [mul(a, b, -1)
         for a, b in product([(3, -4), (5, 0), (3, 4)],
                             [(5, -12), (13, 0), (5, 12)])]
assert len(set(bases)) == 9
assert all(x*x+y*y == 65**2 for x, y in bases)
for beta in bases:
    conf = [mul(beta, beta, -1), (-6*beta[0], -6*beta[1]), (1, 0)]
    nxt = [(0, 0)] * (len(coefs)+2)
    for i, a in enumerate(coefs):
        for j, b in enumerate(conf):
            nxt[i+j] = add(nxt[i+j], mul(a, b, -1))
    coefs = nxt
assert len(coefs) == 19 and all(b == 0 for _, b in coefs)
pol = [a for a, _ in coefs]


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def rem(p, q):
    p = p[:]
    while len(p) >= len(q):
        a = p[-1] / q[-1]
        r = len(p) - len(q)
        for i, b in enumerate(q):
            p[i+r] -= a*b
        trim(p)
    return p


p, q = list(map(Q, pol)), [Q(j*a) for j, a in enumerate(pol) if j]
while q:
    p, q = q, rem(p, q)
assert len(p) == 1


def trace_example(t):
    a = (4*pow_pair((3, 4), t, -1)[0], -5**t)
    b = (6*pow_pair((5, 12), t, -1)[0] + 2*13**t, -2*13**t)
    z = mul(mul(a, b, 2), pow_pair((3, 2), t, 2), 2)
    return 2*z[0]


seq = [trace_example(n) for n in range(73)]
assert all(sum(a * seq[n+j] for j, a in enumerate(pol)) == 0
           for n in range(len(seq)+1-len(pol)))

# Branches (trace, +1, -1) interleaved into one simple sequence:
# p(X^3)(X^3-1), again with no repeated root since p(1) != 0.
assert sum(pol) != 0 and pol[0] != 0
inter = [0] * (3*len(pol)+1)
for j, a in enumerate(pol):
    inter[3*j] -= a
    inter[3*j+3] += a
mixseq = [v for t in seq for v in (t, 1, -1)]
assert all(sum(a * mixseq[n+j] for j, a in enumerate(inter)) == 0
           for n in range(len(mixseq)+1-len(inter)))

print("Interior mixtures / nonzero monomials / parity words / exact slots:",
      mixes, monomials, parity_words, slot_tests)
print("Gaussian spectra / trace recurrence degree / samples / interleaved degree / samples:",
      len(bases), len(pol)-1, len(seq), len(inter)-1, len(mixseq))
