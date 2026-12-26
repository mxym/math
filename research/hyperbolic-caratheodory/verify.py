"""Finite exact algebra checks for the two notes. Standard-library Python 3.

The geometric, topological and analytic arguments are in proof.md and
second-harmonics.md. This script does not replace them.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Run Python without -O so assertions are checked")


def derivative(mode, frequency):
    """Coefficients in the (cos, sin) basis of a single Fourier mode."""
    cosine, sine = mode
    return frequency * sine, -frequency * cosine


def operate(mode, frequency, coefficient=1):
    first = derivative(mode, frequency)
    third = derivative(derivative(first, frequency), frequency)
    return tuple(c * coefficient + d for c, d in zip(first, third))


def fourier_checks():
    modes = [((1, 0), 1, -2), ((0, 1), 2, -4)]
    F = [operate(m, u) for m, u, _ in modes]
    G = [operate(m, v) for m, _, v in modes]
    assert F == [(0, 0), (-6, 0)]
    assert G == [(0, -6), (60, 0)]
    for (m, u, v), f, g in zip(modes, F, G):
        assert operate(m, 2 * u, 4) == tuple(8 * j for j in f)
        assert operate(m, 2 * v, 4) == tuple(8 * j for j in g)
    assert [tuple(j + 10 * k for j, k in zip(g, f))
            for g, f in zip(G, F)] == [(0, -6), (0, 0)]
    # G/6 = 10 - 20s^2 - s with s = sin(theta).
    for s in [1, -1, -Q(1, 40)]:
        assert 10 - 20 * s**2 - s != 0
    print("Both Fourier operators, scaled operators and regularity verified")


# Jets indexed by exponents of x, y and epsilon. Retain spatial total
# degree through 3 and epsilon degree through 1.
def plus(*jets):
    result = {}
    for jet in jets:
        for key, c in jet.items():
            result[key] = result.get(key, 0) + c
    return {k: v for k, v in result.items() if v}


def scale(jet, scalar):
    return {key: c * scalar for key, c in jet.items() if c * scalar}


def multiply(*jets):
    result = {(0, 0, 0): 1}
    for jet in jets:
        new = {}
        for (a, b, c), first in result.items():
            for (i, j, k), second in jet.items():
                if a + b + i + j <= 3 and c + k <= 1:
                    key = a + i, b + j, c + k
                    new[key] = new.get(key, 0) + first * second
        result = plus(new)
    return result


def jet_checks():
    one, x, y = {(0, 0, 0): 1}, {(1, 0, 0): 1}, {(0, 1, 0): 1}
    epsilon = {(0, 0, 1): 1}
    du = plus(scale(x, 2), scale(multiply(x, x, x), -Q(2, 3)))
    dv = plus(scale(y, 2), scale(multiply(y, y, y), -Q(2, 3)))
    rows = [(0, 0), (1, 0), (0, 1), (1, 1),
            (2, 0), (0, 2), (2, 1), (1, 2), (3, 0), (0, 3)]
    # Basis tests cover all third-order jets of f by linearity.
    for i, j in rows:
        h = scale(multiply(epsilon, *([du] * i + [dv] * j)),
                  Q(1, 4 * factorial(i) * factorial(j)))
        a = plus(one, multiply(h, x, y))
        b = plus(x, scale(multiply(h, y), -1))
        c = plus(y, scale(multiply(h, x), -1))
        d = plus(multiply(x, y), h)
        columns = [multiply(t, r) for t, r in
                   [(a, a), (a, b), (a, c), (b, c),
                    (b, b), (c, c), (b, d), (c, d)]]
        for col, (p, q) in zip(columns, rows):
            assert {k: v for k, v in col.items() if k[2] == 0} == {(p, q, 0): 1}
        last = plus(multiply(a, d), scale(multiply(b, c), -1))
        assert last == multiply(h, plus(one, multiply(x, x)), plus(one, multiply(y, y)))
        assert all(k[2] == 1 for k in last)
        # Eight coordinate columns and a zero last column at epsilon=0.
        # Each minor derivative equals its last entry's derivative.
        assert last.get((3, 0, 1), 0) == Q((i, j) in [(1, 0), (3, 0)], 3)
        assert last.get((0, 3, 1), 0) == Q((i, j) in [(0, 1), (0, 3)], 3)
    print("First derivatives of both minors verified on ten jet basis vectors")


def uniform_bounds():
    epsilon = Q(1, 10**10)
    eta = 250 * epsilon
    delta = 2 + 4 + Q(2, 3) + Q(4, 3)
    assert delta == 8
    h_bound = sum(Q((2 * delta)**j + delta**j, 4 * factorial(j))
                  for j in range(4))
    assert h_bound < 250
    assert (1 + 4 * eta)**4 - 1 < Q(1, 2)
    assert 2 * eta + eta**2 <= 3 * eta
    assert (1 + 3 * eta)**7 < 2
    assert 4 * eta * ((1 + 3 * eta)**8 - 1) <= 192 * eta**2
    assert 192 * 250**2 * epsilon < Q(1, 11)
    print("Rational bounds verified through |epsilon| = 1/10^10")


def second_harmonics():
    cases = set()
    for a, b in product(range(-4, 5), repeat=2):
        if 16 - a * b < 8:
            assert a * b > 0
            cases.add(tuple(sorted((abs(a), abs(b)), reverse=True)))
    assert cases == {(4, 4), (4, 3), (3, 3)}
    roots = [(inside, unit) for inside in range(5)
             for unit in range(5 - inside)
             if 2 * inside + unit - 4 >= 3]
    assert roots == [(3, 1), (4, 0)]
    assert 4 * 4 - 3 * 3 == 7
    assert (4 + 3) % 7 == 0
    classes = {(x, y): {x + 1, y + 2}
               for x, y in combinations(range(1, 4), 2)}
    separated = [(a, b) for a, b in combinations(classes, 2)
                 if classes[a].isdisjoint(classes[b])]
    assert separated == [((1, 2), (2, 3))]
    # (cos(2t)-1, sin(2t)-2sin(t)) at pi/2 and 3pi/2 respectively.
    assert [(-1 - 1, 0 - 2 * sign) for sign in (1, -1)] == [(-2, -2), (-2, 2)]
    # Example 5.5, in units of pi/2.
    assert sum((2 * u - v) % 2 == (2 * u - 2 * v) % 2 == 0
               for u, v in product(range(4), repeat=2)) == 8
    print("Exceptional windings, seven classes and sharp example verified")


if __name__ == "__main__":
    fourier_checks()
    jet_checks()
    uniform_bounds()
    second_harmonics()
