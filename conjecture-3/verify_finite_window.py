"""Check one fixed primitive irreducible finite-window example exactly."""
from math import gcd, prod


P, Q, R = 3, 5, 41
N = P * Q
denominators = [(Q**(r-1)-1)//(Q-1) for r in range(2, R+1)]
M = prod(denominators)
d = 2 + R*(R-1)//2
coeff = {(1, 1): 1, (0, 0): -N, (d, 0): M, (d-1, 0): -M*P}
assert len(coeff) == 4 and R > 10*len(coeff)
assert gcd(*coeff.values()) == 1
assert max(i+j for i, j in coeff) == d
assert max(map(abs, coeff.values())) < N**d
assert all(gcd(Q, mod) == 1 for mod in denominators)
assert sum(c*P**i*Q**j for (i, j), c in coeff.items()) == 0
# F=X*Y+B(X); B(0) != 0 excludes the only possible common factor.
assert {(i, j) for i, j in coeff if j} == {(1, 1)}
assert coeff[0, 0] == -N != 0

tests = 0
for r, modulus in zip(range(2, R+1), denominators):
    assert M % modulus == 0
    for e in range(r-1):
        x = Q**e
        exact = N-N + M*x**(d-1)*(x-P)
        assert exact != 0
        if modulus == 1:
            assert exact % modulus == 0
        else:
            z = sum(c*P**j*pow(Q, e*i+(1-e)*j, modulus)
                    for (i, j), c in coeff.items())
            assert z % modulus == 0
        tests += 1
print(f"PASS fixed R={R} degree={d} moduli={len(denominators)} nonzero-exact/zero-residue cases={tests}")
