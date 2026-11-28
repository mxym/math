"""Independent order check and a fixed toy with the source's strict r bound."""
from math import gcd

def order_mod(p, r):
    assert gcd(p, r) == 1
    b, k = p % r, 1
    while b != 1:
        b = b * p % r
        k += 1
    return k

def mul(a, b, p):
    r = len(a)
    out = [0] * r
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[(i+j) % r] += c*d
    return tuple(c % p for c in out)

def power(a, e, p):
    y = (1,) + (0,) * (len(a)-1)
    while e:
        if e & 1:
            y = mul(y, a, p)
        a = mul(a, a, p)
        e >>= 1
    return y

def digit_weight(q, p):
    d = 1
    while q:
        q, a = divmod(q, p)
        d *= a + 1
    return d

# r=7: all nonidentity seventh roots are primitive, and their Frobenius
# orbits have length ord_7(p). Thus p^ord_7(p)-1 is a common exponent on
# nonzero coordinates in the product of fields. This includes the X-1 factor.
p, q, r = 29, 31, 7
assert r > digit_weight(q, p) == 6
fixtures = [(0,) * r, (1,) + (0,) * (r-1), (1, -1) + (0,) * (r-2)]
fixtures += [tuple((i*i + 3*j*i + j*j + 17) for i in range(r)) for j in range(24)]
for ell, exponent in ((p, q), (q, p)):
    d = order_mod(ell, r)
    group_exp = ell**d - 1
    assert gcd(group_exp, exponent) == 1
    inverse = pow(exponent, -1, group_exp)
    assert inverse * exponent % group_exp == 1
    for a in fixtures:
        a = tuple(c % ell for c in a)
        # Check the common exponent on all components, including zero, via
        # the Frobenius identity and a pointwise inverse to the crossing power.
        assert power(a, ell**d, ell) == a
        assert power(power(a, exponent, ell), inverse, ell) == a
    print(f"ell={ell}, r={r}, field orbit degree={d}, checked={len(fixtures)}")
print(f"exact source guard: r={r} > |{q}|_{p}={digit_weight(q,p)}")
