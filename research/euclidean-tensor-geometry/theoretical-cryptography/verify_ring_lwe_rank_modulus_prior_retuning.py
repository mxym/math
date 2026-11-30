#!/usr/bin/env python3
"""Replay miniature carry, wrapped-heat and product-prior sanity checks.

Inputs are generated in this file. No observed samples or labels are read.
Floating-point checks have an explicit generous slack and are not proofs.
"""
import cmath
import itertools
import math


PI = math.pi


def digits(x, q, k):
    return tuple((x // q**j) % q for j in range(k))


def gauss_mod(t, q, mu=0.0):
    # The discarded terms are more than 11 widths from the specified center.
    bound = max(4, math.ceil(12 * t) + 2)
    lo = math.floor(mu)
    arr = [0.0] * q
    for x in range(lo-bound, lo+bound+1):
        arr[x % q] += math.exp(-PI * (x-mu)**2 / t**2)
    z = sum(arr)
    return [v/z for v in arr]


def h(c, x):
    return 1.0 + 2.0 * sum(
        math.exp(-PI * c*c * l*l) * math.cos(2 * PI * l*x)
        for l in range(1, 81)
    )


def theta(t, mu=0.0):
    return h(t, mu)


def tv(p, r):
    return sum(abs(x-y) for x, y in zip(p, r)) / 2


def relent(p, r):
    return sum(x * math.log(x/y) for x, y in zip(p, r) if x > 0)


def chart(q, k, t):
    Q = q**k
    out = [1.0] + [0.0] * (Q-1)
    for j in range(k):
        f = q**j
        w = gauss_mod(t, Q//f)
        next_ = [0.0] * Q
        for u, a in enumerate(out):
            if a:
                for v, b in enumerate(w):
                    next_[(u+f*v) % Q] += a*b
        out = next_
    return out


def rprod(weights, q, k):
    return [
        math.prod(weights[d] for d in digits(x, q, k))
        for x in range(q**k)
    ]


def exact_arithmetic():
    count = 0
    for q in range(2, 8):
        for k in range(2, 5):
            for xs in itertools.product(range(-3, 4), repeat=k):
                value = sum(q**j * x for j, x in enumerate(xs))
                prefix = 0
                got = []
                for j, x in enumerate(xs):
                    got.append((x + prefix // q**j) % q)
                    prefix += q**j * x
                assert tuple(got) == digits(value, q, k)
                count += 1
    # Small signed-box injectivity and chart cardinality, all exact integers.
    boxes = 0
    for q in range(3, 10):
        for k in range(2, 5):
            J = (q-1)//2
            reps = range(-J, J+1)
            a = {
                sum(q**j*x for j, x in enumerate(xs)) % q**k
                for xs in itertools.product(reps, repeat=k)
            }
            assert len(a) == len(reps)**k
            assert (q**k)**3 == q**(3*k)
            boxes += len(a)
    return count, boxes


def heat_and_carry():
    heat = entropy = fcharts = 0
    for q in (2, 3, 5, 8, 13, 20):
        for c in (.27, .46, .8, 1.22):
            t = q*c
            w = gauss_mod(t, q)
            for x in range(q):
                assert abs(q*w[x]-h(c, x/q)/theta(t)) < 1e-12
                heat += 1
            for mu in (-.43, .13, 1.31):
                p = gauss_mod(t, q, mu)
                for x in range(q):
                    assert abs(q*p[x]-h(c, (x-mu)/q)/theta(t, mu)) < 1e-12
                    heat += 1
        if q > 13:
            continue
        for k in (2, 3):
            Q, M = q**k, q**(k-1)
            for c in (.38, .61, .89, 1.01):
                t = q*c
                w = gauss_mod(t, q)
                p = chart(q, k, t)
                g = rprod(w, q, k)
                # Product top digit and uniform independent lower digits.
                ref = [w[x//M]/M for x in range(Q)]
                actual = gauss_mod(c*Q, Q)
                low_product = rprod(w, q, k-1)
                direct = tv(p, actual)
                expected = tv(low_product, [1/M]*M)
                assert abs(tv(g, ref)-expected) < 1e-12
                d0, d1 = relent(p, g), relent(actual, ref)
                assert d0 >= -1e-12 and d1 >= -1e-12
                b = math.exp(-PI*c*c)**2
                assert d0 <= 20*k*b*(1+c*c)/(q*q) + 1e-12
                assert d1 <= 20*b/(q*q) + 1e-12
                assert abs(direct-expected) <= (
                    math.sqrt(max(0, d0)/2) +
                    math.sqrt(max(0, d1)/2) + 1e-12
                )
                for z in (1, q, Q-1):
                    root = 2j*PI*z/Q
                    from_p = sum(a*cmath.exp(root*x) for x, a in enumerate(p))
                    from_l = 1
                    for j in range(k):
                        f = q**j
                        from_l *= sum(
                            a*cmath.exp(root*f*x)
                            for x, a in enumerate(gauss_mod(t, Q//f))
                        )
                    assert abs(from_p-from_l) < 2e-12
                    fcharts += 1
                entropy += 1
    return heat, entropy, fcharts


if __name__ == "__main__":
    print("PASS signed carries / signed-box + alphabet:", *exact_arithmetic())
    print("PASS Poisson entries / entropy / independent Fourier:", *heat_and_carry())
