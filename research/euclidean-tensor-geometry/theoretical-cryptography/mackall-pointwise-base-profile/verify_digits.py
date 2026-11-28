"""Check exact fixed-integer content and half-open phase predicates."""
from math import gcd, isqrt

pairs = tests = square_endpoint = 0
for n in range(4, 1801):
    for b in range(2, isqrt(n)+1):
        if b**3 <= n:
            continue
        a, rem = divmod(n, b*b)
        u, v = divmod(rem, b)
        assert a*b*b <= n < (a+1)*b*b
        assert 1<=a<b and 0<=u<b and 0<=v<b
        assert u == n//b-a*b
        square_endpoint += (n == b*b)
        pairs += 1
        for m in range(1, a+1):
            if a % m:
                continue
            literal = (u % m == 0 and v % m == 0)
            residue = (n-a*b*b) % (m*b) < b
            assert (u % m == 0) == residue
            assert literal == (n % m == 0 and residue)
            tests += 1
        tot = gcd(a, gcd(u,v))
        assert (tot > 1) == any(a%m == 0 and n%m == 0
                               and (n-a*b*b)%(m*b)<b
                               for m in range(2,a+1))
print(f"PASS: {pairs} quadratic bases, {tests} exact phase tests, {square_endpoint} square endpoints")
