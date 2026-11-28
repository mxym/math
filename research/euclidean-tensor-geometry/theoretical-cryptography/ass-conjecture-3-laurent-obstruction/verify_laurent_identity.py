"""Fixed exact checks of the Laurent identity, not a factoring routine."""
from collections import defaultdict
from fractions import Fraction


def collect(terms, n):
    bins = defaultdict(int)
    for a, b, c in terms:
        bins[a - b] += c * n**b
    return dict(bins)


p, q = 3, 5
n = p * q
terms = ((2, 1, 1), (1, 2, -1), (1, 0, -n), (0, 1, n))
assert collect(terms, n) == {1: 0, -1: 0}
assert any(a != b and c != 0 for a, b, c in terms)
assert max(a+b for a, b, _ in terms) == 3
assert sum(c*p**a*q**b for a, b, c in terms) == 0

m = 0
for e in range(-24, 25):
    a, b = Fraction(q)**e, p * Fraction(q)**(1-e)
    assert a*b == n
    assert sum(c*a**i*b**j for i, j, c in terms) == 0
    m += 1

# Direct printed sum in one fixed setting with a defined log.
r = 7
cycle = [q**e % r for e in range(r-1)]
assert sorted(cycle) == list(range(1, r))
e = cycle.index(p)
assert e == 5
modulus = sum(q**j for j in range(r-1))
assert sum(c*p**b*pow(q, e*a+(1-e)*b, modulus)
           for a, b, c in terms) % modulus == 0
print(f"PASS formal coefficient groups=2 exact rational substitutions={m} fixed prime-log residue=0")
