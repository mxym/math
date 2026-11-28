"""Exact integer check of the carry table and both residue readings."""
from collections import Counter
from math import gcd

count = Counter()
for a in range(1, 41):
    for b in range(1, 41):
        d = gcd(a,b)
        # Independently count pairs below the Laurent truncation, then
        # evaluate its nonnegative polynomial part in base x.
        L = b*(a-1)
        digits = [0]*(L+1)
        for i in range(L//a+1):
            for j in range((L-a*i)//b+1):
                digits[L-a*i-b*j] += 1
        for x in range(2, 21):
            if x >= 4:
                expected = 0
            elif x == 3:
                expected = int(b == 1)
            elif b == 1:
                expected = 3 if a == 1 else 2
            else:
                expected = int(d == 1 or b == d == 2)
            A = x**(a+a*b)
            D = (x**a-1)*(x**b-1)
            Q = 0
            for coeff in reversed(digits):
                Q = x*Q+coeff
            q,r = divmod(A,D)
            assert digits[0] == d and q-Q == expected
            assert q % x == (-r) % x == (d+expected) % x
            if x > max(2,d):
                assert (q % x == d) == (not (x == 3 and b == 1))
            count[x if x in (2,3) else 4,expected] += 1
print(f"PASS: {sum(count.values())} exact integer divisions, independent Laurent truncations and residue pairs")
print("carry counts (base group, increment, count):", sorted((x,c,n) for (x,c),n in count.items()))
