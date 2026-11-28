#!/usr/bin/env python3
"""Independent stationary phase feasibility and supercritical blocks over Q."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def fl(x):
    return x.numerator // x.denominator


def balance(bits):
    n = len(bits)
    for d in range(1, n+1):
        counts = [sum(bits[i:i+d]) for i in range(n-d+1)]
        if max(counts)-min(counts) > 1:
            return False
    return True


def rational_witness(bits, gamma):
    # y_i = A*y_n+B*alpha+C. Eliminate y_n from the strict state caps.
    A, B, C = F(1), F(0), F(0)
    lower, upper = [(F(0), F(0))], [(F(0), gamma)]
    for b in reversed(bits):
        A, B, C = gamma*A, gamma*(B-1), gamma*(C+b)
        lower.append((-B/A, -C/A))
        upper.append((-B/A, (gamma-C)/A))
    lo, hi = F(0), gamma
    for (a, b), (c, d) in product(lower, upper):
        u, v = a-c, d-b
        if u > 0:
            hi = min(hi, v/u)
        elif u < 0:
            lo = max(lo, v/u)
        elif v <= 0:
            return None
    if lo >= hi:
        return None
    alpha = (lo+hi)/2
    xlo = max(a*alpha+b for a, b in lower)
    xhi = min(a*alpha+b for a, b in upper)
    assert xlo < xhi
    return alpha, (xlo+xhi)/2


def residue(p, q, a, bits):
    # Constant-base recurrence solved directly at the final modulus.
    C, Q = 0, 1
    for b in bits:
        C, Q = p*C+(a+b)*Q, q*Q
    return -C*pow(p**len(bits), -1, Q) % Q


def check_direct(x, p, q, s, w, length):
    for _ in range(length+1):
        assert s <= x-fl(x) < s+w
        x *= F(p, q)


def census():
    panels = decisions = exact_lifts = 0
    counts = []
    for p, q in [(3, 2), (5, 2), (7, 3), (5, 4)]:
        gamma = F(q, p)
        for n in range(1, 9):
            all_res = {a: set() for a in range(p-q)}
            for bits in product((0, 1), repeat=n):
                got = rational_witness(bits, gamma)
                assert (got is not None) == balance(bits)
                decisions += 1
                if got is None:
                    continue
                alpha, y = got
                for b in reversed(bits):
                    y = gamma*(y+b-alpha)
                    assert 0 < y < gamma
                for a, seen in all_res.items():
                    g = residue(p, q, a, bits)
                    s = (a+alpha)/(p-q)
                    assert fl((p-q)*s) == a and s <= 1-F(1,p)
                    check_direct(g+s+y/q, p, q, s, F(1, p), n)
                    assert g not in seen
                    seen.add(g)
                    exact_lifts += 1
            want = 1+sum((n+1-j)*sum(gcd(i, j)==1 for i in range(1,j+1))
                         for j in range(1,n+1))
            assert all(len(S) == want for S in all_res.values())
            if (p, q) == (3, 2):
                counts.append(want)
            panels += 1
    print(f"stationary panels={panels}; word decisions={decisions}; exact lifts={exact_lifts}; counts={counts}")


def exponential():
    fixtures = distinct = direct_probes = 0
    for p, q in [(3, 2), (5, 4), (11, 3), (13, 5)]:
        gamma = F(q, p)
        for eps in (F(1, 40), F(1, 173), F(1, 1000)):
            w = (1+eps)/p
            tau = min(eps, q*w)/2
            assert q*w < 1
            d = 1
            while gamma**d*(1+tau) >= tau:
                d += 1
            seen = set()
            k = 4
            for switches in product((0, 1), repeat=k):
                # Order of switch blocks here is backward.
                reverse = tuple(b for choice in switches
                                for b in (choice,)+(0,)*(d-1))
                bits = tuple(reversed(reverse))
                g = residue(p, q, 0, bits)
                assert g not in seen
                seen.add(g)
                for y_n in (F(0), tau/3, 2*tau/3):
                    y = y_n
                    for b in reverse:
                        y = gamma*(y+b)
                        assert 0 <= y < q*w
                    check_direct(g+y/q, p, q, F(0), w, k*d)
                    direct_probes += 1
            assert len(seen) == 2**k
            distinct += len(seen)
            fixtures += 1
    print(f"supercritical fixtures={fixtures}; separated residue lifts={distinct}; exact orbit probes={direct_probes}")


if __name__ == "__main__":
    census()
    exponential()
