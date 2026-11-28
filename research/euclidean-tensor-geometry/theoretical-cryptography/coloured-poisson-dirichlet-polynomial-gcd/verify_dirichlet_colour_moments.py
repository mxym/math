#!/usr/bin/env python3
"""Exact aggregate Dirichlet moments from the independent GEM recursion."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, prod

def compositions(n, d):
    if d == 1:
        yield (n,)
    else:
        for a in range(n+1):
            for v in compositions(n-a, d-1):
                yield (a,)+v

checked = []
for d in range(1, 7):
    @lru_cache(None)
    def moment(k):
        n = sum(k)
        if not n:
            return F(1)
        rhs = F(0)
        for c, j in enumerate(k):
            for h in range(1, j+1):
                # E[V^h(1-V)^(n-h)] with V ~ Beta(1,d).
                weight = F(d*factorial(h)*factorial(d+n-h-1), factorial(d+n))
                smaller = k[:c]+(j-h,)+k[c+1:]
                rhs += F(1, d)*comb(j, h)*weight*moment(smaller)
        return rhs/F(n, n+d)
    count = 0
    for n in range(9):
        for k in compositions(n, d):
            expected = F(factorial(d-1)*prod(factorial(h) for h in k), factorial(d+n-1))
            assert moment(k) == expected
            count += 1
    checked.append(count)

@lru_cache(None)
def mapped(k):
    return sum(F(comb(k, j), 3**(k-j)*6**j*(j+1)) for j in range(k+1))
for k in range(21):
    # Uniform D: E[(1/3+D/6)^k] from its binomial expansion,
    # compared with direct integration over [1/3,1/2].
    assert mapped(k) == F(6, k+1)*(F(1, 2)**(k+1)-F(1, 3)**(k+1))
print("exact GEM/Dirichlet moments by dimension:", checked)
print("powerful-example raw-mass moments:", 21)
