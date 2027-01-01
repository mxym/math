"""Arithmetic and finite local checks for the single-receipt bound."""
from itertools import combinations, product
if not __debug__:
    raise RuntimeError('assertions required')

# Charge 3: a positive single has neighbor sum -10.
for double in (0, 1):
    zero = 14 - (10 - 2*double) - double
    assert zero == 4+double
    assert zero//2 == 2
# A zero tip beside a positive sees no double; solve its neighbor sum.
assert [14-s-(6+s)-1 for s in (1,2,3)] == [5,3,1]
assert 39+39-2*(7+3*6)==28
for e in range(6,92):
    assert 84+8*e+69-4*e > 182-e
for missing,groups in ((1,1),(2,2)):
    for counts in product(range(6), repeat=groups):
        if 5 in counts and (missing==1 or sum(t>0 for t in counts)>1):
            continue
        assert sum(counts)<=4*missing

# All zero-neighbor matchings in a four- or five-site subset of a link.
def maximum(n, protected):
    pairs = list(combinations(range(n),2))
    best = 0
    for k in range(n//2+1):
        for choice in combinations(pairs, k):
            hit = {i for e in choice for i in e}
            if len(hit) == 2*k and not (protected & hit):
                best = max(best,k)
    return best
assert maximum(4,{0}) == 1
assert maximum(4,set()) == maximum(5,set()) == 2

# j missing edges on a positive triple, summing over all possible endpoints.
pairs = list(combinations(range(3),2))
for j in (1,2,3):
    for missing in combinations(pairs,j):
        deg = [sum(i in p for p in missing) for i in range(3)]
        assert sum(t>0 for t in deg) == (2 if j==1 else 3)
        assert sum(maximum(4, {0} if t==1 else set()) for t in deg if t) == 2*j

# Homogeneous coefficient checks on every independent generator g1,g2,g3,q,
# residual loss d-c and surplus Delta-d.
for j in range(6):
    a,b,c,q,l,h = (int(i==j) for i in range(6))
    M = a+2*b+3*c+q
    paid = 2*a+3*b+3*c+2*q
    d = paid+l
    delta = d+h
    frames = (2*a+4*b+6*c+4*q)*4//4
    assert frames == 2*M+2*q
    upper = 2*frames+a+b+c+2*l
    assert upper == 2*d+a+3*b+7*c+4*q
    assert 3*upper+11*a+12*b+2*q == 13*d-7*l <= 13*delta
print('PASS local links, all missing-pair patterns and six linear generators')

