"""Exact finite algebra checks for proof.md. Standard-library Python 3.

These checks complement the geometric proof. They do not formally verify
the arguments for local convexity, smoothing or existence of perturbations.
"""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked")


# Real even trigonometric polynomials in w=t/(2N) via coefficients of
# exp(i*k*w). The interval is 0 <= w <= pi. All nonconstant cosines
# integrate to zero there. Reflections w -> pi-w have sign (-1)^k.
def add(*polynomials):
    out = {}
    for p in polynomials:
        for k, v in p.items():
            out[k] = out.get(k, Q(0)) + v
    return {k: v for k, v in out.items() if v}


def mul(*polynomials):
    out = {0: Q(1)}
    for p in polynomials:
        if isinstance(p, (int, Q)):
            p = {0: Q(p)}
        out = add(*({k + j: u * v} for (k, u), (j, v)
                    in product(out.items(), p.items())))
    return out


def cosine(k):
    assert k > 0
    return {k: Q(1, 2), -k: Q(1, 2)}


def average(p):
    assert all(p.get(-k, 0) == v for k, v in p.items())
    return p.get(0, Q(0))


def endpoint(p, end):
    return sum(v * (-1 if end and k % 2 else 1) for k, v in p.items())


def H(p, n):
    return {k: (1 - Q(k * k, 4 * n * n)) * v for k, v in p.items()}


def modes(n):
    one, C, slow = mul(1), cosine(2 * n), cosine(2)
    base = add(one, mul(-1, C))
    rhoT = mul(Q(16, 15), add(
        mul(add(one, mul(-Q(2, 5), slow)), base, base, base), mul(Q(1, 8))))
    xi = add(one, C, mul(-2, slow, C))
    sigma = add(mul(Q(9, 8), cosine(1)), mul(-Q(1, 8), cosine(3)))
    eta_over_a = mul(-1, sigma, C)
    assert average(rhoT) == Q(14, 5)
    assert average(mul(rhoT, C)) == -2
    assert average(mul(rhoT, C, slow)) == Q(2, 5)
    assert average(mul(rhoT, xi)) == 0
    assert average(mul(rhoT, eta_over_a)) == 0
    assert all(k % 2 == 0 for k in set(rhoT) | set(xi))
    assert all(k % 2 == 1 for k in eta_over_a)
    for end in [False, True]:
        assert endpoint(rhoT, end) == Q(2, 15)
        assert endpoint(xi, end) == 0
        assert endpoint(eta_over_a, end) == (1 if end else -1)
        assert endpoint(H(xi, n), end) == 1 + Q(2, n * n)
        assert endpoint(H(eta_over_a, n), end) == 0
    # l1 coefficient bounds simultaneously control every t.
    err = sum(abs(v) for k, v in H(xi, n).items() if k)
    corr = sum(abs(v) for v in H(eta_over_a, n).values())
    return err, corr


def one_boundary(m):
    # Each pair (j, k) describes an edge from P_j to Q_k.
    expected = {(j, (j + 1) % m) for j in range(m)}
    expected |= {((j + 1) % m, j) for j in range(m)}
    visited = set()
    j = 0
    while True:
        q = (j + 1) % m
        visited.add((j, q))
        j = (q + 1) % m
        visited.add((j, q))
        if j == 0:
            break
    assert visited == expected and len(visited) == 2 * m
    assert 2 * m - 4 * m + (m + 2) == 1 - 2 * ((m - 1) // 2)


if __name__ == "__main__":
    err, corr = modes(9)
    assert err + corr < 1  # a = 1/sqrt(3) < 1
    assert 1 - Q(2, 81) - Q(4, 9) - Q(9, 8 * 81) - Q(3, 2 * 9) > 0
    assert 2 * 3 - 2 * Q(14, 5) == Q(2, 5)  # width times sqrt(3)
    print("Exact integral, reflection, endpoint and positive-width checks passed")
    print("Uniform upper bound on |ell''+ell-1| in genus one:", err + corr)
    # Constants used for all genera. In the primitive estimate divide by pi
    # and use pi > 3. In the torsion estimate use 1/N <= 1/100,
    # a/N <= 1/200 and a/N^2 <= 1/20000.
    assert Q(16, 30) * (20 * (Q(7, 5) + Q(11, 5)) + Q(1, 12)) < 40
    assert 1 - Q(2, 10000) - Q(4, 100) - Q(9, 8 * 20000) - Q(3, 2 * 200) > 0
    for n in (3, 10, 100, 1001):
        modes(n)
    for m in range(3, 102, 2):
        one_boundary(m)
    print("General constants and sample odd-polygon boundary cycles passed")
