"""Exact monic polynomial long division on a fixed box of indices."""
from math import gcd

def divmonic(numerator, divisor):
    assert divisor[-1] == 1
    work = numerator[:]
    degree = len(divisor) - 1
    quotient = [0] * max(0, len(work)-degree)
    for i in range(len(work)-1, degree-1, -1):
        c = work[i]
        quotient[i-degree] = c
        for j, v in enumerate(divisor):
            work[i-degree+j] -= c*v
    assert all(c == 0 for c in work[degree:])
    return quotient, work[:degree]

count = 0
for a in range(1, 33):
    for b in range(1, 33):
        d = gcd(a,b)
        D = [0]*(a+b+1)
        for j,v in ((0,1),(a,-1),(b,-1),(a+b,1)):
            D[j] += v
        Q,R = divmonic([0]*(a+a*b)+[1],D)
        D0, leftover = divmonic(D,[-1]+[0]*(d-1)+[1])
        assert not any(leftover)
        expect = [d*c for c in D0]+[0]*(a+b-len(D0))
        expect[a] += 1
        assert expect == R and Q[0] == -R[0] == d
        count += 1
print(f"PASS: {count} exact monic divisions, remainder vectors and quotient constants")
