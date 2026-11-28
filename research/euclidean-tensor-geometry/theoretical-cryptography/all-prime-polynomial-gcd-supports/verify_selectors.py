#!/usr/bin/env python3
"""Integer normalization, simple roots, and finite Frobenius panels."""
from math import gcd, isqrt

def primes(n):
    return [p for p in range(2,n+1)
            if all(p%d for d in range(2,isqrt(p)+1))]

# F=X^2-2. Make both disabled-prime contents nontrivial.
m, n = 7**2, 17**2
c = (3 + m*((6-3)*pow(m,-1,n) % n)) % (m*n)
a, d = m*n, 7*17
assert (c-3)%m == (c-6)%n == 0
num = (a*a, 2*a*c, c*c-2)
assert all(coef % d == 0 for coef in num)
u,v,w = (coef//d for coef in num)
def normalized(x):
    return u*x*x+v*x+w
unit_count = 0
for p in (7,17):
    assert (c*c-2) % p == 0 and (c*c-2) % (p*p)
    for x in range(p*p):
        assert gcd(p,normalized(x)) == 1
        unit_count += 1
affine_checks = 0
for p in (3,5,11,23,31,41):
    for k in (1,2):
        pk = p**k
        assert gcd(pk,a*d) == 1
        for x in range(pk):
            assert (normalized(x)%pk == 0) == (((a*x+c)**2-2)%pk == 0)
            affine_checks += 1

# Inert 3 is a false positive for this minpoly of 3 sqrt(2).
false_before = [x for x in range(3) if (x*x-18) % 3 == 0]
false_after = [x for x in range(3) if ((3*x+1)**2-18) % 3 == 0]
assert false_before == [0] and false_after == []

# Exhaust all reduced W values and every possible binary/nonbinary tag type.
# Selectors 1 and 2 are deliberately identical; disjoint tags do the work.
coeff = (3528,72,72)
tag = ((0,0),(0,1),(1,0))
qualified, split, inert, tested, common, tag_checks = 0,0,0,0,0,0
for q in primes(1000):
    if q in (2,3,7):
        continue
    roots = [{x for x in range(q) if (n*x*x-1) % q == 0} for n in coeff]
    assert all(n % q for n in coeff)
    tested += 3*q
    qualified += 1
    qr = pow(2,(q-1)//2,q) == 1
    if qr:
        split += 1
    else:
        inert += 1
    common += len(roots[1] & roots[2])
    for i,z in enumerate(roots):
        assert len(z) == 2*int(qr)
        assert all((2*coeff[i]*x)%q for x in z)
    all_tags = [(a,b) for a in (0,1,2) for b in (0,1,2)]
    visible = set()
    for tags in all_tags:
        for x in range(q):
            active = tuple(i for i,c in enumerate(tag)
                           if tags == c and x in roots[i])
            assert len(active) <= 1
            visible.update(active)
            tag_checks += 1
    assert visible == (set(range(3)) if qr else set())
print("normalizer disabled-unit / enabling-congruence checks:", unit_count, affine_checks)
print("inert false residue roots before/after:", len(false_before), len(false_after))
print("all good-prime panels / split / inert / root evaluations:",
      qualified,split,inert,tested)
print("common-selector roots / tag checks (no good-prime omissions):", common,tag_checks)

# Integral-algebra version for O_(Q(sqrt(2)))=Z[sqrt(2)].
# Over each inert F_q the table equation W^2=2 cannot hold. It has two
# solutions in the quadratic residue extension F_q[z]/(z^2-2).
quadratic_cases = 0
for q in primes(100):
    if q in (2,3,7) or pow(2,(q-1)//2,q) == 1:
        continue
    joint = [(a,b) for a in range(q) for b in range(q)
             if (a*a+2*b*b-2) % q == 0 and (2*a*b) % q == 0]
    assert set(joint) == {(0,1),(0,q-1)}
    assert not any((a*a-2) % q == 0 for a in range(q))
    for m in (42,6):
        u = (-pow(m,-1,q)) % q
        assert (1+m*u) % q == 0
    quadratic_cases += 1
print("inert quadratic-extension panels:", quadratic_cases)
