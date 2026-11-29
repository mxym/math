#!/usr/bin/env python3
"""Exact algebra checks for the Schwarz-strip Gaussian offset proof."""
from fractions import Fraction as F
from itertools import product


def sq(x):
    return x*x


def exponent_rows():
    checks = 0
    for D,eta,lam,z,w2 in product(
            (F(9),F(57,2),F(37),F(513,7)),
            (F(-2),F(0),F(3,7),F(9,5)),
            (F(1,3),F(1),F(9,7),F(7,2)),
            (F(-19,4),F(-1),F(0),F(1,2),F(2),F(195,4)),
            (F(0),F(1,5),F(34,7))):
        A = 4-eta/D
        a = A*lam/2
        omega = (1-1/A)*D
        pos = a+z/D
        neg = -a+z/D
        assert D*(sq(pos-lam)+w2/D)-D*lam*lam+eta*lam*lam == (
            2*lam*z+sq(z-eta*lam/2)/D+w2)
        assert -omega*(sq(neg)-sq(pos)) == 2*(A-1)*lam*z
        assert (-omega*(sq(neg)-sq(pos))
                -D*(sq(pos-lam)+w2/D)+D*lam*lam-eta*lam*lam) == (
            2*(A-2)*lam*z-sq(z-eta*lam/2)/D-w2)
        assert omega*A/D==A-1
        checks += 1
    return checks


def add(fs):
    out = {}
    for f in fs:
        for e,b in f.items():
            out[e] = out.get(e,0)+b
    return {e:b for e,b in out.items() if b}


def sinh2(x):
    # twice sinh(x t), as a formal sum of exp(e t)
    return add([{x:1},{-x:-1}])


def shift(f,c):
    return {e+c:b for e,b in f.items()}


def boundary_rows():
    cases = 0
    for H in (F(1),F(3),F(12,7),F(54,11)):
        for r in (F(0),H/13,H/3,H/2,2*H/3,12*H/13,H):
            assert add([sinh2(H-r),shift(sinh2(r),-H)]) == shift(sinh2(H),-r)
            cases += 1
    return cases


if __name__ == "__main__":
    print("PASS scaled Gaussian exponents and adjacent-alias damping:",exponent_rows())
    print("PASS strip Poisson identities, including boundary limits:",boundary_rows())
    # Jensen gives 2pi/K <= sqrt(10). Rationally certify sqrt(10)
    # is below 2+sqrt(3) using 5/3 < sqrt(3).
    assert F(5,3)**2 < 3 and (2+F(5,3))**2 > 10
    print("PASS strict comparison with the earlier elliptic-integral constant")
