#!/usr/bin/env python3
"""Exact reduced arithmetic checks for FactorSingleCutCriticalHardness.md."""
from collections import Counter
from fractions import Fraction as F

# Exact a + b*z over Q(z), z = exp(i*pi/3), z*z = z - 1.
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
ZETA = (F(0), F(1))


def q(a):
    return F(a), F(0)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] + a[1] * b[1]


def conj(a):
    return a[0] + a[1], -a[1]


def abs2(a):
    p = mul(a, conj(a))
    assert p[1] == 0
    return p[0]


def real(a):
    return a[0] + a[1] / 2


def total(values):
    a = ZERO
    for b in values:
        a = add(a, b)
    return a


def mkmatrix(d, entry):
    return [[entry(i, j) for j in range(d)] for i in range(d)]


def mm(A, B):
    d = len(A)
    return mkmatrix(d, lambda i, j: total(mul(A[i][k], B[k][j]) for k in range(d)
                                         if A[i][k] != ZERO and B[k][j] != ZERO))


def dag(A):
    return mkmatrix(len(A), lambda i, j: conj(A[j][i]))


def parity(x):
    return x.bit_count() & 1


def sgn(x):
    return 1 - 2 * x


def mpow_product(*factors):
    ans = factors[0]
    for f in factors[1:]:
        ans = mm(ans, f)
    return ans


def assert_unitary(A):
    assert mm(A, dag(A)) == mkmatrix(len(A), lambda i, j: q(int(i == j)))


def advance(V, target):
    R0 = [[ZETA, ZERO], [ZERO, ONE]]
    RP = mkmatrix(2, lambda i, j: ZERO if i != j else ZETA if i == target else ONE)
    old = abs2(V[1][0])
    new = mpow_product(V, R0, dag(V), RP, V)
    ref = 1 - (1 - old)**3 if target else old**3
    assert abs2(new[1][0]) == ref
    return new


def amplitude_suite():
    for a, b in [(F(4, 5), F(3, 5)), (F(12, 13), F(5, 13)), (F(1), F(0)),
                 (F(99, 101), F(20, 101)), (F(20, 101), F(99, 101))]:
        initial = [[q(a), q(-b)], [q(b), q(a)]]
        assert_unitary(initial)
        for target in (0, 1):
            assert_unitary(advance(initial, target))
    print("both exact phase-pi/3 maps checked on five distinct source states")


def l1_upper(A):
    # Use the X^x Z^z basis; canonical Hermitian Pauli phases do not
    # change coefficient magnitudes. |a+b*z| <= |a|+|b| is rigorous.
    d = len(A)
    value = F(0)
    for x in range(d):
        for z in range(d):
            c = total(mul(q(sgn(parity(j & z))), A[j ^ x][j]) for j in range(d))
            value += (abs(c[0]) + abs(c[1])) / d
    return value


def mod(poly, divisor):
    while poly.bit_length() >= divisor.bit_length():
        poly ^= divisor << (poly.bit_length() - divisor.bit_length())
    return poly


def field_poly(degree):
    for polynomial in range((1 << degree) + 1, 1 << (degree + 1), 2):
        if all(mod(polynomial, d)
               for j in range(1, degree // 2 + 1)
               for d in range(1 << j, 1 << (j + 1))):
            return polynomial
    raise AssertionError("no field polynomial")


def mult_field(a, b, polynomial):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1
    return mod(result, polynomial)


def field_samples(k, degree):
    if not k:
        return Counter({0: 1})
    polynomial = field_poly(degree)
    order = 1 << degree
    trace = []
    products = [[mult_field(a, b, polynomial) for b in range(order)]
                for a in range(order)]
    for x in range(order):
        t, power = 0, x
        for _ in range(degree):
            t ^= power
            power = products[power][power]
        assert t in (0, 1)
        trace.append(t)
    counts = Counter()
    for b in range(order):
        powers = [1]
        for _ in range(k - 1):
            powers.append(products[b][powers[-1]])
        for a in range(order):
            counts[sum(trace[products[a][power]] << j
                       for j, power in enumerate(powers))] += 1
    assert sum(counts.values()) == order ** 2
    return counts



def endpoint_case(b):
    a0, b0 = (F(20, 101), F(99, 101)) if b else (F(99, 101), F(20, 101))
    V = [[q(a0), q(-b0)], [q(b0), q(a0)]]
    previous = abs2(V[1 ^ b][0])
    for _ in range(3):
        V = advance(advance(V, 1), 0)
        current = abs2(V[1 ^ b][0])
        assert current <= 27 * previous**3
        previous = current
    e = previous
    assert e <= F(1, 1 << 43)

    # Basis order t,c,w with a one-bit work example. Build every column
    # of the actual uncomputed copy A, with no intended-state assumption.
    D = 8
    lift = mkmatrix(D, lambda i, j: V[i & 1][j & 1] if i >> 1 == j >> 1 else ZERO)
    cnot = mkmatrix(D, lambda i, j: q(int(i == (j ^ ((j & 1) << 1)))))
    A = mpow_product(dag(lift), cnot, lift)
    assert_unitary(A)
    for c in (0, 1):
        delta2 = sum(abs2(add(A[j][c << 1], q(-int(j == ((c ^ b) << 1)))))
                     for j in range(D))
        assert delta2 == 2 * e

    # Compute the unconditional X readout directly by conjugating with
    # the integer numerators of the two y-rotation matrices. The square
    # root normalizer cancels in the sandwich.
    s, a = F(560, 1649), F(98, 1649)
    X = [[q(0), q(1)], [q(1), q(0)]]
    QX = []
    for c in (0, 1):
        J = [[q(40), q(-7 * sgn(c))], [q(7 * sgn(c)), q(40)]]
        QX.append([[mul(z, q(F(1, 1649))) for z in row] for row in mpow_product(dag(J), X, J)])
        assert QX[-1] == [[q(s * sgn(c)), q(1-a)], [q(1-a), q(-s * sgn(c))]]
    as_matrix = lambda b_: mkmatrix(D, lambda i, j:
        ZERO if (i & 3) != (j & 3)
        else X[i >> 2][j >> 2] if j & 1
        else QX[((j >> 1) & 1) ^ b_][i >> 2][j >> 2])
    O = mpow_product(dag(A), as_matrix(0), A)
    ideal = as_matrix(b)
    diff = mkmatrix(D, lambda i, j: add(O[i][j], neg(ideal[i][j])))
    assert O == dag(O)
    assert_unitary(O)
    assert sum(abs2(z) for row in diff for z in row) <= 64 * (a + s)**2 * e
    assert l1_upper(diff) < F(1, 1 << 16)
    assert l1_upper(O) < F(7, 5)
    bias = real(O[0][0])
    direct = s * (abs2(A[0][0]) - abs2(A[2][0]))
    assert bias == direct
    assert bias * sgn(b) > F(1, 3)
    assert real(ideal[0][0]) == sgn(b) * s

    # Full-support cut. H is first written as its unnormalized matrix.
    H = mkmatrix(D, lambda i, j: q(sgn(parity(i & j))))
    bound = mpow_product(H, O, H)
    R = [[mul(v, q(F(1, D))) for v in row] for row in bound]
    columns = [total(R[i][j] for i in range(D)) for j in range(D)]
    assert real(total(columns)) / D == bias
    counts = field_samples(3, 8)
    tot = sum(counts.values())
    for w in range(1, D):
        assert abs(F(sum(k * sgn(parity(x & w)) for x, k in counts.items()), tot)) <= F(1, 100)
    integral = sum(k * real(columns[x]) for x, k in counts.items()) / tot
    assert abs(integral - bias) <= F(7, 500)
    assert integral * sgn(b) >= F(1, 4)
    assert abs(real(columns[0]) - (1-a + sgn(b) * s)) < F(1, 1 << 16)
    print(f"b={b}: verified actual norm <=7/5, standard acceptance, full-support column average")


def budgets():
    s, a = F(560, 1649), F(98, 1649)
    assert F(1) + a + s + F(1, 1 << 16) < F(7, 5)
    assert s - F(1, 1 << 16) > F(1, 3)
    assert 8 * (a + s) / (1 << 20) + F(1, 1 << 21) < F(1, 1 << 16)
    assert F(1, 3) - F(7, 500) > F(1, 4)
    assert F(9, 145) < F(1, 16)


if __name__ == "__main__":
    budgets()
    amplitude_suite()
    for b in (0, 1):
        endpoint_case(b)
