"""Rational arithmetic in Sections 4 and 5 of centered-schatten.md."""
from fractions import Fraction as F


def check():
    # All decimal constants below have rational interpretations in the proof.
    cap = F(352, 1000)
    assert F(256, 729) < cap
    x0, x1, x2, x3 = map(F, ("0.64", "0.84", "0.93", "0.95"))
    assert x0 + cap < 1 and x1 + cap * F(3, 4)**3 < 1
    assert min(2*x*x*(1-x*x) for x in (x0, x1)) > cap
    assert min((1-x*x)*(2*x*x-1) for x in (x1, x3)) >= F("0.078") > cap/8
    assert 1-x2**4 > cap * (1-x1*x1/4)**3
    assert 1-x3**4 > cap * (1-x2*x2/4)**3

    # Local two-by-two concentration and the cap.
    a = 1-x3*x3/4
    assert 5*x3*x3/4 > 1 and a < F("0.775")
    for count in (1, 2):
        assert count*a < (1+F(count, 6))**2
    assert F(1, 6) + 2*F(1, 6) == F(1, 2)
    assert 8*F("0.3")**2 == F("0.72")
    assert (1+x3)*(2*x3*x3-1) > F("1.5")
    r = F("0.388")
    assert a/2 < r < F(1, 2)
    assert 12*r**3 + 8*r**2 < 2
    assert (1+x3)*(2*x3*x3-F("0.6")) >= F("2.34")

    # Both extremizing sign lists and their centered radii.
    for m in range(2, 81):
        k = m*(m-1)//2
        j = m*(m+1)//2
        v = F(k, m*m)
        nu = F(k, m)
        b = F(k, m*j)
        assert (1+nu)**2 == j*(1-v)
        assert b*j == nu and j*(F(1, m)-b) == 1
        assert v + j*b*b == F(m-1, m+1)
        if m == 2:
            for p in range(4, 21):
                assert k*F(2, m)**p + j*(2*b)**p == 1+F(1, 3**(p-1))
    print("PASS centered Schatten arithmetic and finite equality examples")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check()
