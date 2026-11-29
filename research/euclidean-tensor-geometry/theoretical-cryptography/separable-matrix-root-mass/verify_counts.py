#!/usr/bin/env python3
"""Direct Horner enumeration versus the deep mass in small, synthetic rings."""
from itertools import product
from math import prod


def gl(d, q):
    return prod(q**d - q**i for i in range(d))


def vectors_at_most(parts, bound):
    if not parts:
        yield ()
        return
    for a in range(bound + 1):
        for tail in vectors_at_most(parts - 1, bound - a):
            yield (a,) + tail


def split_mass(n, q, L, c):
    total = 0
    for r in range(n + 1):
        s = n - r
        d = r*r + s*s
        for u in vectors_at_most(c, min(r, s)):
            t = sum(u)
            H = (r-t)**2 + (s-t)**2 + sum(h*h for h in u)
            units = q**(d-H) * gl(r-t, q) * gl(s-t, q) * prod(gl(h, q) for h in u)
            assert gl(n, q) % units == 0
            total += (gl(n, q)//units) * q**((L-1)*(n*n-d)+c*(r-s)**2)
    return total


def field_mass(n, q, L, c, fE):
    if n % 2:
        return 0
    s = n // 2
    d = 2*s*s
    total = 0
    for m in vectors_at_most(c+1, s):
        if sum(m) != s:
            continue
        H = fE*m[0]**2 + sum(h*h for h in m[1:])
        units = q**(d-H) * gl(m[0], q**fE) * prod(gl(h,q) for h in m[1:])
        assert gl(n,q) % units == 0
        total += (gl(n,q)//units) * q**((L-1)*(n*n-d))
    return total


def integer_ring(p, L):
    M = p**L
    return M, [[(a+b) % M for b in range(M)] for a in range(M)], [
        [(a*b) % M for b in range(M)] for a in range(M)]


def binary_series_ring(L):
    M = 1 << L

    def polynomial_mul(a,b):
        s = 0
        while b:
            if b & 1:
                s ^= a
            b >>= 1
            a <<= 1
        return s & (M-1)

    return M, [[a ^ b for b in range(M)] for a in range(M)], [
        [polynomial_mul(a,b) for b in range(M)] for a in range(M)]


def count(ring, coeff):
    M, a, p = ring
    coeff = [c % M for c in coeff]
    assert coeff[-1] == 1
    hits = 0
    for g00,g01,g10,g11 in product(range(M), repeat=4):
        x,y,z,w = 1,0,0,1
        for c in reversed(coeff[:-1]):
            x,y,z,w = (
                a[a[p[x][g00]][p[y][g10]]][c],
                a[p[x][g01]][p[y][g11]],
                a[p[z][g00]][p[w][g10]],
                a[a[p[z][g01]][p[w][g11]]][c],
            )
        hits += (x | y | z | w) == 0
    return hits


def main():
    runs = [
        ("Z2 split involution L=3", integer_ring(2,3), [-1,0,1], split_mass(2,2,3,1)),
        ("Z2 split involution L=4", integer_ring(2,4), [-1,0,1], split_mass(2,2,4,1)),
        ("Z2 split gap 2", integer_ring(2,5), [0,-4,1], split_mass(2,2,5,2)),
        ("Z3 split gap 1", integer_ring(3,3), [0,-3,1], split_mass(2,3,3,1)),
        ("Z2 ramified maximal", integer_ring(2,4), [-2,0,1], field_mass(2,2,4,0,1)),
        ("Z2 unramified nonmaximal", integer_ring(2,3), [-5,0,1], field_mass(2,2,3,1,2)),
        ("F2[[t]] split gap 1", binary_series_ring(3), [0,2,1], split_mass(2,2,3,1)),
        ("F2[[t]] ramified maximal", binary_series_ring(3), [2,2,1], field_mass(2,2,3,0,1)),
        ("F2[[t]] unramified nonmaximal", binary_series_ring(3), [4,2,1], field_mass(2,2,3,1,2)),
        ("Z2 good reduction, no 2D representation", integer_ring(2,2), [1,1,0,1], 0),
    ]
    # Cubic T(T-1)(T+1), D=1: scalar classes 1+16+16.
    # Mixed pairs with 0 have unit gap, unit group size 1 and correction 2.
    # The remaining split pair has gap exponent one and unit group sizes 1,2.
    runs.append(("Z2 cubic, D=1", integer_ring(2,3), [0,-1,0,1],
                 1+2*16+(2*6*2+6+3)*2**4))
    # Cubic T(T-4)(T-1), D=3 and E=4 by separating the unit-distance
    # root 1. L=5 is earlier than the ordinary derivative cutoff L>2D.
    # Scalar masses 2*2^8+1, mixed unit-distance classes two times 6*4,
    # and gap-two classes of unit group sizes 1,2,2.
    runs.append(("Z2 cubic, E=4 below ordinary cutoff", integer_ring(2,5), [0,4,-5,1],
                 2*2**8+1+(2*6*4+6+3+3)*2**8))
    # Quartic T^4-1 at improved L=4: two scalar classes; the split
    # pair has two glue types and the T^2+1 field order is maximal.
    # All three two-dimensional classes have ell-delta=2.
    runs.append(("Z2 fourth powers at improved cutoff", integer_ring(2,4), [-1,0,0,0,1],
                 2*2**8+(6+3+3)*2**2*2**6))
    for name, ring, coeff, predicted in runs:
        actual = count(ring, coeff)
        assert actual == predicted, (name, actual, predicted)
        print(f"{name}: {actual}")
    # At the quadratic cutoff equality, scalar x(x-p^c) is solved by
    # exactly the multiples of p^c, half the predicted two-center count.
    cases = 0
    for p in (2,3,5):
        for c in range(1,4):
            m = p**(2*c)
            nsolutions = sum(x*(x-p**c) % m == 0 for x in range(m))
            assert nsolutions == p**c < 2*p**c
            cases += 1
    print(f"quadratic boundary strictness: {cases} scalar cases")


if __name__ == "__main__":
    main()
