"""Evaluate the two printed terms on fixed inputs by modular exponentiation."""
from math import isqrt


def reference(n, m):
    # A separate exact integer search, not the modular quotient.
    return max(k for k in range(1, n + 1) if k**m <= n)


def two_residues(n, m, exponent):
    a = n**exponent
    modulus = a**m - n
    return pow(a + 1, exponent, modulus), pow(a + 1, exponent + 1, modulus)


assert two_residues(2, 2, 4) == (209, 251)
assert 251 // 209 - 1 == 0 and isqrt(2) == 1

conjecture, square, omitted = 0, 0, 0
for n in range(3, 53):
    for m in range(2, n.bit_length() + 1):
        wanted = reference(n, m)
        if wanted**m == n:
            omitted += 1
            continue
        denominator, numerator = two_residues(n, m, 2*n*m)
        assert 0 < denominator and numerator // denominator - 1 == wanted
        conjecture += 1
    if isqrt(n)**2 != n:
        denominator, numerator = two_residues(n, 2, 2*n)
        assert 0 < denominator and numerator // denominator - 1 == isqrt(n)
        square += 1
print("PASS earlier square formula n=2: residues 209, 251 and output 0")
print(f"PASS direct modular quotients: Conjecture 6.1 = {conjecture}; "
      f"corrected Lemma 9 = {square}; exact powers excluded = {omitted}")
