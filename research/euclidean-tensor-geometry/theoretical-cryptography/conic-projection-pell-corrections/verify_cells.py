#!/usr/bin/env python3
"""Compare raw conic inequalities to two exact Pell discrepancy descriptions."""
from math import isqrt

UNITS = {2: (3, 2), 3: (2, 1), 5: (9, 4), 6: (5, 2), 7: (8, 3)}
H = 20000


def fundamental_orbit(d, cap):
    # Repeated norm-one multiplication; no scanning x or square tests.
    a, b = UNITS[d]
    assert a*a - d*b*b == 1
    u, v = a, b
    while v <= cap:
        yield u, v
        u, v = a*u + d*b*v, b*u + a*v


def open_sqrt_unit(R, modulus=1, residue=0):
    # The least permitted integer strictly above sqrt(R).
    v = isqrt(R) + 1
    v += (residue-v) % modulus
    return v*v > R and v >= 1 and (v-1)*(v-1) < R


def narrow_raw(d, x, strict):
    lower = d*x*x
    y = isqrt(lower) + 1
    assert y*y > lower
    return y*y < lower+2*x if strict else y*y <= lower+2*x


def narrow_nominal(d, x):
    y = isqrt(d*x*x) + 1
    return d*y*y < (d*x+1)**2


def run():
    positive = 0
    shifted = 0
    narrow = 0
    actual_mismatches = 0
    shifted_mismatches = 0
    narrow_mismatches = 0
    for d in UNITS:
        xs = {v for u, v in fundamental_orbit(d, 2*H+1)}
        for x in range(1, H+1):
            actual = open_sqrt_unit(d*x*x+1)
            nominal = open_sqrt_unit(d*x*x)
            assert nominal and actual == (x not in xs)
            actual_mismatches += actual != nominal
            positive += 1
        # Subsample a separate y-integrality residue in a shifted x coordinate.
        for xphase in (0, 1):
            for yphase in (0, 1, 2):
                expected = {(v-xphase)//2
                            for u, v in fundamental_orbit(d, 2*H+1)
                            if v % 2 == xphase and u % 3 == yphase}
                for x in range(1, H+1):
                    z = 2*x + xphase
                    actual = open_sqrt_unit(d*z*z+1, 3, yphase)
                    nominal = open_sqrt_unit(d*z*z, 3, yphase)
                    assert (nominal and not actual) == (x in expected)
                    assert not actual or nominal
                    shifted_mismatches += actual != nominal
                    shifted += 1
        expected = {(u-1)//d for u, v in fundamental_orbit(d, d*H+1)
                    if (u-1) % d == 0}
        for x in range(1, H+1):
            assert narrow_raw(d, x, False) == narrow_nominal(d, x)
            a, b = narrow_raw(d, x, True), narrow_nominal(d, x)
            assert (b and not a) == (x in expected)
            assert not a or b
            narrow_mismatches += a != b
            narrow += 1
    print(f"Pell full-unit raw cells {positive}; removed {actual_mismatches}")
    print(f"shifted two-phase/three-phase raw cells {shifted}; removed {shifted_mismatches}")
    print(f"strict/closed narrow raw cells {narrow}; strict-only removed {narrow_mismatches}")


if __name__ == "__main__":
    run()
