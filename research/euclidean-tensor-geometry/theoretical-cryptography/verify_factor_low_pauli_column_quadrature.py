#!/usr/bin/env python3
"""Exact-arithmetic regression for FactorLowPauliColumnQuadrature.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

I = ((1, 0), (0, 1), (-1, 0), (0, -1))
ZERO = (0, 0)


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def conj(a):
    return a[0], -a[1]


def parity(x):
    return x.bit_count() & 1


def signed(bit):
    return 1 - 2 * bit


def xor_sum(values):
    result = 0
    for v in values:
        result ^= v
    return result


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


def convolution(s):
    ans = Counter()
    for x, a in s.items():
        for y, b in s.items():
            ans[x ^ y] += a * b
    return ans


def mean(counts, f):
    return Fraction(sum(c * f(x) for x, c in counts.items()), sum(counts.values()))


def test_quadrature():
    k = 5
    # Verified from this constructed multiset, not from presumed API samples.
    mu = field_samples(k, 8)
    uniform = dict.fromkeys(range(1 << k), 1)
    eta = Fraction(1, 8)
    assert max(abs(mean(mu, lambda x: signed(parity(x & w))))
               for w in range(1, 1 << k)) <= eta ** 2
    nu = convolution(mu)
    pairs = list(combinations(range(k), 2))
    features = [x | (sum((((x >> i) & (x >> j) & 1) << b)
                         for b, (i, j) in enumerate(pairs)) << k)
                for x in range(1 << k)]
    for code in range(1 << (k + len(pairs))):
        f = lambda x: signed(parity(code & features[x]))
        assert abs(mean(nu, f) - mean(uniform, f)) <= 4 * eta
    print("quadrature: all 32768 quadratic masks on five variables")


def affine_phase(origin, basis, linear, quadratic):
    k = len(basis)
    return {
        origin ^ xor_sum(basis[j] for j in range(k) if u >> j & 1):
        (u, I[(sum(linear[j] for j in range(k) if u >> j & 1)
               + 2 * sum((u >> a) & (u >> b) & 1 for a, b in quadratic)) % 4])
        for u in range(1 << k)
    }


# Every H is written as its integer numerator. A full W-dagger P W
# column has common denominator 2^h exactly. Other gates have integral phase.
WORD = (
    ("h", 0), ("toff", 0, 1, 4), ("s", 2), ("h", 3),
    ("cx", 3, 2), ("toff", 2, 4, 0), ("cz", 4, 5), ("h", 1),
    ("s", 5), ("toff", 1, 4, 3), ("cx", 2, 5),
)
N = 6
H = sum(g[0] == "h" for g in WORD)
P = (0b000011, 0b000011)
P_PHASE = I[(P[0] & P[1]).bit_count() % 4]


def update(states, gate, inverse=False):
    name, a, *b = gate
    ans = {}
    for x, w in states.items():
        abit = x >> a & 1
        if name == "h":
            base = x & ~(1 << a)
            children = ((base, I[0]), (base | (1 << a), I[2 * abit]))
        elif name == "s":
            children = ((x, I[(-abit if inverse else abit) % 4]),)
        elif name == "cz":
            children = ((x, I[2 * abit * (x >> b[0] & 1)]),)
        elif name == "cx":
            children = ((x ^ (abit << b[0]), I[0]),)
        else:
            assert name == "toff"
            children = ((x ^ ((abit & (x >> b[0] & 1)) << b[1]), I[0]),)
        for y, phase in children:
            ans[y] = add(ans.get(y, ZERO), mul(w, phase))
    return {x: w for x, w in ans.items() if w != ZERO}


def apply_pauli(states, shift, zed, phase):
    return {x ^ shift: mul(w, mul(phase, I[2 * parity(zed & x)]))
            for x, w in states.items()}


def col(x):
    v = {x: I[0]}
    for g in WORD:
        v = update(v, g)
    v = apply_pauli(v, *P, P_PHASE)
    for g in reversed(WORD):
        v = update(v, g, inverse=True)
    return v


def direct(bra, ket):
    # Form each whole input once, evolve forward only, and contract
    # against P. This does not use any sandwich column or sample estimate.
    left = {x: f for x, (_, f) in bra.items()}
    right = {x: f for x, (_, f) in ket.items()}
    for g in WORD:
        left, right = update(left, g), update(right, g)
    right = apply_pauli(right, *P, P_PHASE)
    s = ZERO
    for x, w in right.items():
        s = add(s, mul(conj(left.get(x, ZERO)), w))
    norm_square = len(bra) * len(ket)
    ordinary = 1 << ((norm_square.bit_length() - 1) // 2)
    assert ordinary ** 2 == norm_square
    return tuple(Fraction(z, ordinary << H) for z in s)


def response(bra, ket, column):
    ans = {}
    for x, (u, f) in ket.items():
        s = ZERO
        for y, w in column(x).items():
            if y in bra:
                s = add(s, mul(w, conj(bra[y][1])))
        ans[u] = mul(f, s)
    return ans


def test_columns():
    eta = Fraction(1, 8)
    left = affine_phase(0b100000, [33, 18, 4, 8], [1, 2, 3, 0],
                        [(0, 1), (0, 3), (2, 3)])
    right = affine_phase(0b001100, [5, 10], [3, 1], [(0, 1)])
    cols = {x: col(x) for x in range(1 << N)}
    worst_l1 = 0
    for shift in range(1 << N):
        for zed in range(1 << N):
            ph = I[(shift & zed).bit_count() % 4]
            # Trace(P† O) = sum_x <P x|O x>, using normalized Paulis.
            val = ZERO
            for x in range(1 << N):
                val = add(val, mul(cols[x].get(x ^ shift, ZERO),
                                   conj(mul(ph, I[2 * parity(x & zed)]))))
            assert val[1] == 0
            worst_l1 += abs(val[0])
            f = response(left, left,
                         lambda x: apply_pauli({x: I[0]}, shift, zed, ph))
            if any(v != ZERO for v in f.values()):
                a = f[0]
                assert a in I
                l = sum((int(f[1 << j] != a) << j) for j in range(4))
                assert all(v == mul(a, I[2 * parity(u & l)]) for u, v in f.items())
    norm_l1 = Fraction(worst_l1, 1 << (H + N))

    def check_pair(bra, ket, degree, mixed=False):
        ans = response(bra, ket, cols.__getitem__)
        k = len(ket).bit_length() - 1
        delta = Fraction(max(0, k - 1), 1 << degree)
        s = field_samples(k, degree)
        ratio = Fraction(1 << (k // 2), 1 << ((len(bra).bit_length() - 1) // 2))
        approx = s if not mixed else convolution(s)
        phys = direct(bra, ket)
        actual = tuple(ratio * mean(dict.fromkeys(range(len(ket)), 1),
                                    lambda u: ans[u][c]) / (1 << H)
                       for c in [0, 1])
        assert actual == phys
        pred = tuple(ratio * mean(approx, lambda u: ans[u][c]) / (1 << H)
                     for c in [0, 1])
        # Complex squared absolute error, entirely rational.
        errsq = sum((a - b) ** 2 for a, b in zip(pred, phys))
        if mixed:
            assert delta <= eta ** 2
            assert errsq <= 2 * (4 * eta * norm_l1) ** 2
        else:
            assert errsq <= (delta * norm_l1) ** 2
        return phys

    diagonal = check_pair(left, left, 4)
    cross = check_pair(left, right, 8, mixed=True)
    assert diagonal == (Fraction(-1, 2), 0)
    assert cross == (Fraction(-1, 8), Fraction(1, 8))
    print(f"columns: all 4096 Pauli response identities; exact actual L1={norm_l1}; "
          f"bias={diagonal}, unequal-support overlap={cross}")


if __name__ == "__main__":
    test_quadrature()
    test_columns()
