#!/usr/bin/env python3
"""Exact search for three-vertex EACs. See FiniteRange.md for completeness."""
from argparse import ArgumentParser
from array import array
from bisect import bisect_right
from collections import Counter
from math import gcd, isqrt

try:
    from gmpy2 import iroot
except ImportError:
    iroot = None


def require(test, value):
    if not test:
        raise ArithmeticError(value)


def root(n, d):
    """Floor d-th root of a nonnegative integer, with exact bracketing."""
    if n < 2 or d == 1:
        return n
    if d == 2:
        return isqrt(n)
    if d == 4:
        return isqrt(isqrt(n))
    if iroot is not None:
        a = int(iroot(n, d)[0])
    else:
        # A floating seed only chooses a starting point for the integer checks.
        a = int(n ** (1 / d)) if n.bit_length() < 900 else 1 << ((n.bit_length() + d - 1) // d)
        if a**d > n:
            while a**d > n:
                a = ((d - 1) * a + n // a**(d - 1)) // d
        elif (a + 1)**d <= n:
            lo, hi = a, 1 << ((n.bit_length() + d - 1) // d)
            while hi - lo > 1:
                mid = (hi + lo) // 2
                if mid**d <= n:
                    lo = mid
                else:
                    hi = mid
            a = lo
    require(a**d <= n < (a + 1)**d, (n, d, a))
    return a


def odd_primes(limit):
    """Index i represents 2*i+1. Strike from each prime's square."""
    flags = bytearray([1]) * ((limit + 1) // 2)
    flags[0] = 0
    for p in range(3, isqrt(limit) + 1, 2):
        if flags[p // 2]:
            start = p*p // 2
            flags[start::p] = bytes((len(flags) - 1 - start) // p + 1)
    return array('I', (2*i+1 for i, bit in enumerate(flags) if bit))


def repeated_cells(X, last):
    for d in range(3, last + 1):
        for c in range((d - 1) // 2 + 1):
            D = d - c
            for b in range(3, last + 1):
                if gcd(D, b) > 1:
                    continue
                if b > D:
                    # p^(bd) < q^(Dd) < X^D
                    bound = root(X**D, b*d)
                    axis = 'p'
                else:
                    bound = root(X, d)
                    axis = 'q'
                if bound >= 3:
                    yield (b, c, d, D, axis, bound)


def single(X, last, primes, stats):
    # b=3 is excluded in FiniteRange.md.
    for b in range(4, last + 1):
        for p in primes[:bisect_right(primes, root(X, b))]:
            pb = p**b
            for e in range(1, (b-1)//2 + 1):
                P = p**e
                B = P-1
                target = P*pb-p*B
                top = (target-1)//B
                for d in range(2, (b-1)//e + 1):
                    stats['single_roots'] += 1
                    q = root(top, d)
                    if q <= P or q % 2 == 0 or B*q**d+q != target:
                        continue
                    stats['single_identity'] += 1
                    if q % p == 0:
                        print('rejected nonprimitive (p,b,e,d,q)', (p,b,e,d,q))
                        stats['single_nonprimitive'] += 1
                        continue
                    N = p+q**d
                    r = N-pb
                    if N <= X and r > q and r % 2 and N-q == P*r:
                        yield N, p, q, r, b, 0, d, e, 1


def repeated(X, cells, primes, stats):
    for b, c, d, D, axis, bound in cells:
        end = bisect_right(primes, bound)
        stats['repeated_'+axis+'_roots'] += end
        for v in primes[:end]:
            if axis == 'p':
                p = v
                pb = p**b
                q = root(pb, D)+1
                u = q**D
            else:
                q = v
                u = q**D
                p = root(u-1, b)
                pb = p**b
            if p < 3 or q < 3 or p == q or (p*q) % 2 == 0:
                continue
            gap = u-pb
            if gap <= 0 or gap*gap >= q**(d-2*c):
                continue
            stats['repeated_gap'] += 1
            qc = q**c
            N = p+u*qc
            r = p+gap*qc
            if N > X or r <= max(p, q) or (N-q) % (r*r):
                continue
            stats['repeated_square_divides'] += 1
            z = N-q
            f = e = 0
            while z % r == 0:
                z //= r
                f += 1
            while z % p == 0:
                z //= p
                e += 1
            if z == 1:
                yield N, p, q, r, b, c, d, e, f


def search(X):
    last = 0
    while 3**(last+1) <= X:
        last += 1
    cells = list(repeated_cells(X, last))
    cap = max([3, root(X, 4)] + [row[-1] for row in cells])
    primes = odd_primes(cap)
    if X == 10**32:
        require((last, cap, len(primes)) == (67, 10**8, 5761454), 'sieve census')
    counts = Counter(single_roots=0, single_identity=0, single_nonprimitive=0, repeated_p_roots=0,
                     repeated_q_roots=0, repeated_gap=0, repeated_square_divides=0)
    print(f'X={X} max_exponent={last} odd_primes_through_{cap}={len(primes)} '
          f'repeated_cells={len(cells)}', flush=True)
    hits = list(single(X, last, primes, counts))
    hits.extend(repeated(X, cells, primes, counts))
    for k in sorted(counts):
        print(f'{k}={counts[k]}')
    print('survivors', hits)
    require(not hits, 'inspect surviving tuples individually')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--digits', type=int, default=32, choices=range(4, 33))
    parser.add_argument('--stdlib', action='store_true')
    args = parser.parse_args()
    if args.stdlib:
        iroot = None
    search(10**args.digits)
