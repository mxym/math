"""Exact Rudin-Shapiro autocorrelation and height-one witness checks."""
from collections import defaultdict


def autocorrelation(a):
    out = defaultdict(int)
    for i, ai in enumerate(a):
        for j, aj in enumerate(a):
            out[i-j] += ai*aj
    return out


p = q = (1,)
for k in range(9):
    n = 1 << k
    assert len(p) == len(q) == n
    assert set(p) <= {-1, 1} and set(q) <= {-1, 1}
    u, v = autocorrelation(p), autocorrelation(q)
    assert all(u[d]+v[d] == (2*n if d == 0 else 0) for d in u.keys() | v.keys())
    p, q = p+q, p+tuple(-x for x in q)


def convolve(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai*bj
    return c


def exact_divide(a, b):
    assert b[-1] == 1
    r = list(a)
    for i in range(len(r)-1, len(b)-2, -1):
        lead = r[i]
        for j, bj in enumerate(b):
            r[i-len(b)+1+j] -= lead*bj
    return not any(r)


# X^3-1 contains both X-1 and X^2+X+1; their powers have
# height-one multiples by using successively disjoint translates.
for e in range(1, 8):
    divisor = [1]
    witness = [1]
    for j in range(e):
        divisor = convolve(divisor, [-1, 0, 0, 1])
        m = 3*2**j
        witness = convolve(witness, [-1]+[0]*(m-1)+[1])
    assert max(map(abs, witness)) == 1
    assert exact_divide(witness, divisor)

print("PASS: 9 exact Rudin-Shapiro autocorrelation identities and 7 repeated unit-root height-one witnesses")
