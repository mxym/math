"""Check grouped coefficient recurrence and analytic-proof boundary constants."""
from fractions import Fraction as F


def advance(state, n):
    return [state[0] + n*state[-1]] + [
        state[j] + state[j-1] for j in range(1, len(state))
    ]


def coefficients(n, m, t):
    state = [1] + [0]*(m-1)
    for _ in range(t):
        state = advance(state, n)
    return state


def bell(n, m, t):
    base = n**t
    modulus = base**m - n
    v = coefficients(n, m, t)
    w = advance(v, n)
    assert max(v+w) <= base-2
    def horner(c):
        z = 0
        for d in reversed(c):
            z = z*base + d
        return z
    b, c = horner(v), horner(w)
    assert 0 < b < modulus and 0 <= c < modulus
    return c//b - 1


# Rational checks of the endpoint comparisons in the proof.
assert F(3, 4)**4 < F(1, 3)
assert F(11, 12)**4 < F(71, 100)
assert F(11, 4)*F(71, 100)**3 < F(99, 100)
assert 3**12 // 100 > 2
assert F(5, 2)**6 > 240
assert F(243, 25) > 9
assert 4**2 > 2**3 and 2**2 > F(3, 2)**3
assert coefficients(3, 2, 6) == [208, 120]
assert coefficients(3, 2, 7) == [568, 328]
assert coefficients(2, 2, 4) == [17, 12]
assert coefficients(2, 2, 5) == [41, 29]
assert (17+16*12) % 254 == 209 and (41+16*29) % 254 == 251

pairs = set()
for n in (3, 4, 5, 7, 8, 9, 15, 16, 17, 31, 32, 33, 63, 64, 65, 127, 128, 129, 255, 256, 257):
    for m in range(2, n.bit_length()+1):
        pairs.add((n, m))
for base in (2, 3, 4, 5, 6):
    for m in range(2, 9):
        for n in (base**m-1, base**m+1):
            if n <= 300:
                pairs.add((n, m))

cases = short = 0
for n, m in sorted(pairs):
    if any(z**m == n for z in range(1, n+1)):
        continue
    u = bell(n, m, 2*n*m)
    assert u**m < n < (u+1)**m
    cases += 1
    if m == 2:
        v = bell(n, m, 2*n)
        assert v**2 < n < (v+1)**2
        short += 1
print("PASS exact coefficient boundary vectors for n=2,3 and rational constants")
print(f"PASS recurrence/Horner and power brackets: {cases} full-range panels; "
      f"{short} shorter-square panels")
