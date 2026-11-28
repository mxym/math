"""Independent finite coefficient enumerations; the infinite upper tail is bounded."""
from fractions import Fraction as F
from math import gcd


def enumerate_coefficients(n, last):
    counts = [0]*(last+1)
    for k in range(1, n):
        m = (n-2)*k-(n-1)
        for j in range(last+1):
            t = m+j
            counts[j] += sum((t-u*n) % k == 0 for u in range(t//n+1))
    return counts


def tail_bound(n, s):
    return F(1, n**(s-1)) * (s+2 + F(s-1,n) + (1+F(1,n))/(n-1))


panels = list(range(2, 161)) + [162, 210, 250, 450, 486, 770]
boundary = {3:68, 4:88, 6:96, 8:94}
for n in panels:
    coefficients = enumerate_coefficients(n, 12)
    phi = sum(gcd(k,n)==1 for k in range(1,n))
    assert coefficients[0] == phi-1
    if n > 2:
        phi_half = sum(gcd(k,n//2)==1 for k in range(1,n//2))
        assert coefficients[1] == (phi-1 if n % 2 else phi+2*phi_half-1)
    if n == 770:
        assert (phi, coefficients[0], coefficients[1]) == (240,239,719)
    lo = sum(F(c,n**j) for j,c in enumerate(coefficients) if j)
    hi = lo + tail_bound(n,13)
    expected = int(n == 2 or (n % 4 == 2 and 3*phi > n))
    assert expected <= lo < hi < expected+1
    if n in boundary:
        assert boundary[n] <= 100*lo < 100*hi < boundary[n]+1
print(f"PASS {len(panels)} complete C0/C1 checks and rational Laurent carry bounds")
print("PASS small analytic endpoints and n=770: (phi,C0,C1) = (240,239,719)")
