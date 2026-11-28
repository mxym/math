"""Independent exact modular evaluation of Shunia's printed floor of a sum."""
from math import gcd

# All interval arithmetic below is integer arithmetic with this common scale.
BITS10 = 55
SCALE = 10**BITS10


def evaluate(n):
    p = n**n - 1
    factor = n
    whole = lo = 0
    for k in range(1, n):
        d = p*(factor-1)
        rr = pow(n, n*k-k+1, n*d)
        q, r = divmod(rr, d)
        assert 0 <= q < n and 0 <= r < d
        whole += q
        lo += (r*SCALE)//d
        factor *= n
    # Each rounded-down rational summand loses less than one unit.
    hi = lo + n-1
    assert lo//SCALE == hi//SCALE
    return (whole+lo//SCALE) % n, lo, hi


def totient(n):
    return sum(gcd(k, n) == 1 for k in range(1, n))


panels = list(range(2, 81)) + [108, 125, 162, 210, 250, 450, 486, 770]
failed = []
for n in panels:
    d, lo, hi = evaluate(n)
    p = totient(n)
    expected = p if n == 2 else p-1+int(n % 4 == 2 and 3*p > n)
    assert d == expected
    if n >= 3:
        assert 2*((d+1)//2) == p
    if d != p - int(n % 12 not in (2, 10)):
        failed.append(n)
    if n in (210, 770):
        divisor = 10**(BITS10-45)
        assert lo//divisor == hi//divisor < 10**45
        print(f"n={n}: output={d}; fractional tail begins 0.{lo//divisor:045d}")
assert failed == [770]
print(f"PASS {len(panels)} direct modular-sum panels; printed failures in panels = {failed}")
