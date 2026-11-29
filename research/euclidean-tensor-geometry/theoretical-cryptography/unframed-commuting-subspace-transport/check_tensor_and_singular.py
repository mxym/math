from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def times(a, c):
    return tuple(x*c for x in a)


def mul(a, b, d, reduction):
    z = [Q(0)]*(2*d-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    for i in range(len(z)-1, d-1, -1):
        for j, v in enumerate(reduction):
            z[i-d+j] += z[i]*v
    return tuple(z[:d])


def solve(cols, rhs):
    a = [list(row)+[v] for row, v in zip(zip(*cols), rhs)]
    for j in range(len(a)):
        p = next(i for i in range(j, len(a)) if a[i][j])
        a[p], a[j] = a[j], a[p]
        z = a[j][j]
        a[j] = [v/z for v in a[j]]
        for i in range(len(a)):
            if i != j:
                w = a[i][j]
                a[i] = [x-w*y for x, y in zip(a[i], a[j])]
    return tuple(x[-1] for x in a)


# K = Q[cuberoot(2)]; the six balanced off-diagonal coordinates are
# implemented as ker(mu) in the actual nonsplit nine-dimensional tensor.
E = [tuple(Q(i == j) for j in range(3)) for i in range(3)]
one, x, x2 = E
def km(a, b):
    return mul(a, b, 3, (2, 0, 0))


def tens(a, b):
    return tuple(x*y for x in a for y in b)


I = [add(tens(E[i], E[j]), times(tens(one, km(E[i], E[j])), -1))
     for i in (1, 2) for j in range(3)]
tests = actions = scalar_units = 0
for c in product(range(-2, 3), repeat=3):
    if not any(c):
        continue
    c = tuple(map(Q, c))
    d = solve([km(c, e) for e in E], one)
    assert km(c, d) == one
    images = [tens(km(c, a), km(d, b)) for a in E for b in E]
    ok = True
    for v in I:
        w = (Q(0),)*9
        for coef, image in zip(v, images):
            w = add(w, times(image, coef))
        mu = (Q(0),)*3
        for k, (a, b) in enumerate(product(E, repeat=2)):
            mu = add(mu, times(km(a, b), w[k]))
        assert not any(mu)
        ok &= w == v
        actions += 1
    assert ok == (not any(c[1:]))
    scalar_units += ok
    tests += 1

# Q[X]/((X^2-2)^3): exact rational semisimple section and all
# nonzero cubic-nilpotent log terms.
F = [tuple(Q(i == j) for j in range(6)) for i in range(6)]
def rm(a, b):
    return mul(a, b, 6, (8, 0, -12, 0, 6, 0))


nil = add(F[2], times(F[0], -2))
nil2 = rm(nil, nil)
assert any(nil2) and not any(rm(nil, nil2))
ss = rm(F[1], add(F[0], add(times(nil, Q(-1, 4)), times(nil2, Q(3, 32)))))
assert rm(ss, ss) == times(F[0], 2)
diff = add(ss, times(F[1], -1))
assert any(diff) and not any(rm(rm(diff, diff), diff))
nb = [nil, rm(nil, ss), nil2, rm(nil2, ss)]
rng = Random(64190)


def nlog(z):
    return add(z, times(rm(z, z), Q(-1, 2)))


def exp0(z):
    return add(z, times(rm(z, z), Q(1, 2)))


def rand_nil():
    z = (Q(0),)*6
    for a in nb:
        z = add(z, times(a, Q(rng.randrange(-3, 4), 5)))
    return z


logs = 0
for _ in range(200):
    a, b = rand_nil(), rand_nil()
    assert exp0(nlog(a)) == a and exp0(nlog(b)) == b
    assert nlog(add(a, add(b, rm(a, b)))) == add(nlog(a), nlog(b))
    assert not any(rm(rm(a, b), a))
    logs += 1

# Singular coalescence: three commuting matrices, each a 2x2 scalar
# plus multiple of the same nilpotent block on three independent slots.
def block_act(g, row):
    ans = []
    for (a, b), (x, y) in zip(g, row):
        ans.append((a*x+b*y, a*y))
    return ans


def bpow_act(g, n, row):
    for _ in range(n):
        row = block_act(g, row)
    return row


singular = zero_images = 0
for _ in range(40):
    A = [[(rng.randrange(3), rng.randrange(-1, 2)) for _ in range(3)] for _ in range(3)]
    U = [(rng.randrange(-3, 4), rng.randrange(-3, 4)) for _ in range(3)]
    for ns in product((0, 1, 5, 6, 7), repeat=3):
        high = [i for i, n in enumerate(ns) if n >= 6]
        w = [all(A[i][j][0] != 0 for i in high) for j in range(3)]
        direct = U[:]
        for n, g in zip(ns, A):
            direct = bpow_act(g, n, direct)
        prefix = U[:]
        for n, g in zip(ns, A):
            prefix = bpow_act(g, min(n, 6), prefix)
        assert all(on or v == (0, 0) for on, v in zip(w, prefix))
        for i in high:
            b = [(a, h) if w[j] else (1, 0)
                 for j, (a, h) in enumerate(A[i])]
            prefix = bpow_act(b, ns[i]-6, prefix)
        assert prefix == direct
        singular += 1
        zero_images += not any(x or y for x, y in direct)

# Fixed endpoint positive stochastic cover embedding, compared exactly
# before constructing any matrices by its projective eigenratio.
def panels():
    primes = [3, 5, 7, 11, 13, 17]
    P, h = prod(primes), len(primes)
    N = 1 + 8*h*P
    a = []
    for p in primes:
        e = 2 * P//p * ((-pow(2 * P//p, -1, p)) % p)
        assert 0 < e < 2*P and not (N+e) % p
        assert all((N+e) % q != 0 for q in primes if q != p)
        assert (N+e) % 2 == 1
        a.append(Q(N, N+e))
    allp = prod(a)
    r0 = 1/(2*allp)
    cases = sets = assertions = solutions = 0
    for _ in range(125):
        groups = [set(rng.sample(range(h), 3)) for _ in range(rng.randrange(3, 8))]
        vals = [prod(a[i] for i in g) for g in groups]
        cases += 1
        sets += len(groups)
        assert all(Q(1, 2) < x < 1 and (1-x)/2 > 0 for x in [r0]+vals)
        for bits in product(range(2), repeat=len(vals)):
            base = prod(v**n for v, n in zip(vals, bits))
            cover = all(sum(n for n, C in zip(bits, groups) if j in C) == 1 for j in range(h))
            for c in (0, 1, 2):
                ratio = r0**c * base
                # e_+ + ratio*e_- lies in span(3,1).
                eq = (1+ratio)-3*(1-ratio) == 0
                assert eq == (c == 1 and cover)
                assertions += 1
                solutions += eq
    return cases, sets, assertions, solutions


print("Nonsplit field units / off-diagonal actions / scalar units / cubic logs:",
      tests, actions, scalar_units, logs)
print("Singular exponent panels / zero image panels:", singular, zero_images)
print("Fixed-endpoint panels / sets / ratio checks / exact covers:", *panels())
