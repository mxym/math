"""Standard-library exact Laurent-polynomial checks for the equality cases.

Each Laurent coefficient is a pair of rational numbers, real and imaginary.
Frequencies k denote exp(i*k*t). No grid or floating-point test is used.
The spherical lemma and the global counts are proved in proof.md.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run without -O so assertions are checked")


def add(*terms):
    out = {}
    for p in terms:
        for k, (x, y) in p.items():
            a, b = out.get(k, (0, 0))
            out[k] = a + x, b + y
    return {k: v for k, v in out.items() if v != (0, 0)}


def mul(*terms):
    out = {0: (Q(1), Q(0))}
    for p in terms:
        if isinstance(p, (int, Q)):
            p = {0: (Q(p), Q(0))}
        out = add(*({j + k: (a * x - b * y, a * y + b * x)}
                   for j, (a, b) in out.items() for k, (x, y) in p.items()))
    return out


def cos(k):
    return {k: (Q(1, 2), 0), -k: (Q(1, 2), 0)}


def sin(k):
    return {k: (0, -Q(1, 2)), -k: (0, Q(1, 2))}


def derivative(vector):
    return [{k: (-k * y, k * x) for k, (x, y) in p.items() if k} for p in vector]


def dot(v, w):
    return add(*(mul(x, y) for x, y in zip(v, w)))


def cross(v, w):
    return [add(mul(v[i], w[j]), mul(-1, v[j], w[i]))
            for i, j in [(1, 2), (2, 0), (0, 1)]]


def check_curve(n, m):
    a, b = Q(1, 8), Q(1, 100)
    s, c = sin(m), cos(m)
    curve = [cos(n), sin(n), mul(a, s)]
    v = derivative(curve)
    w = derivative(v)
    V = dot(v, v)
    normal = [add(mul(V, y), mul(-1, dot(v, w), x)) for x, y in zip(v, w)]
    assert V == add(mul(n**2), mul(a**2 * m**2, c, c))
    assert dot(cross(v, w), cross(v, w)) == add(
        mul(n**4, V), mul(n**2 * a**2 * m**4, s, s))
    assert dot(cross(v, w), derivative(w)) == mul(a * n**3 * m * (n**2 - m**2), c)
    radial = [cos(n), sin(n), {}]
    azimuthal = [mul(-1, sin(n)), cos(n), {}]
    assert dot(normal, radial) == mul(-n**2, V)
    assert dot(normal, azimuthal) == mul(n * a**2 * m**3, c, s)
    assert normal[2] == mul(-n**2 * a * m**2, s)
    correction = a**2 * m**4 / n**3 + a**4 * m**6 / (2 * n**5)
    assert correction < n
    print("Velocity, curvature, torsion and normal checks passed for", (n, m))
    if (n, m) == (2, 1):
        perturbed = [
            add(cos(2), mul(b / 5, cos(5)), mul(-b, cos(1))),
            add(sin(2), mul(b / 5, sin(5)), mul(b, sin(1))),
            mul(a, add(sin(1), mul(b / 8, sin(4)), mul(b / 4, sin(2))))]
        assert derivative(perturbed) == [mul(add(mul(1), mul(b, cos(3))), p) for p in v]
        assert -2 * a**2 * 4 + a**4 / 4 < 0
        assert 2 * Q(6, 5)**2 < 4
        assert 1 - 4 * b**2 > Q(9, 10)**2
        assert 8 * b < 2 * Q(9, 10) - Q(2, 5)
        print("Speed factor and strict embedding inequalities verified")


if __name__ == "__main__":
    check_curve(1, 2)
    check_curve(2, 1)
