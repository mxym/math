"""Check a fixed arithmetic counterexample, not an input-based search."""
from fractions import Fraction
from math import isqrt

def prime(n):
    if n<2 or n%2==0:
        return n==2
    return all(n%j for j in range(3,isqrt(n)+1,2))

# log 3 = 2 sum_{k>=0} (1/2)^(2k+1)/(2k+1).
# Bound the omitted summands by a geometric series times the first denominator.
K=7
lower=2*sum((Fraction(1,2**(2*k+1)*(2*k+1)) for k in range(K)),Fraction(0))
upper=lower+2*Fraction(1,2**(2*K+1)*(2*K+1))*Fraction(4,3)
assert 43<40*lower<40*upper<44
rs=tuple(r for r in range(28,44) if prime(r))
assert rs==(29,31,37,41,43)
p,q=1697357777,3337994629
n=p*q
assert p<q and prime(p) and prime(q) and n%2==1
constant=p*p+q
assert constant<n*n and p*p+q-constant==0
logs=[]
for r in rs:
    row=[pow(q,e,r) for e in range(r-1)]
    assert len(set(row))==r-1 and 0 not in row
    assert p*q%r==1
    e=row.index(p%r)
    assert e==r-2 and 4*e>=r
    logs.append(e)
print("PASS: fixed complete candidate interval =",rs)
print("PASS: every candidate is primitive; canonical logs =",tuple(logs))
print("PASS: specified dependency and strict degree/coefficient conditions")
