"""Check the rational estimates in frobenius-204.md using Python 3.10+."""
from fractions import Fraction as F


def check(test, label):
    if not test:
        raise ArithmeticError(label)


def verify():
    eps = F("0.0199")
    eta = F("0.0001")
    zmin = (1 - eps)**2
    check(2 * (1 - eta)**2 >= F("2.04") * (1 - eps), "negative square sum")
    h3 = F("0.00562")
    check(h3**2 > 4 * eps**3, "marginal cubes")
    s = F("0.935")
    check((3*zmin - 1)/2 - h3 > s, "s")
    lam = F(3, 2) - (F(1, 2) + h3)/zmin - 2*eps/s
    check(lam > F("0.931"), "lambda")
    check(lam**2 + (1 - eps)/2 > 1, "choice of transpose")
    t = 1 - lam
    for entry in ("0.069 0.163 3.55 0.052", "0.052 0.157 3.43 0.037",
                  "0.037 0.153 3.35 0.028", "0.028 0.150 3.29 0.025"):
        a, h, c, b = map(F, entry.split())
        check(0 < t <= a < 1 and 0 < h < F(1, 2), entry)
        check(h**2 * (1 - a)**4 >= eps, "purity " + entry)
        left = (1 - 2*h)*c**2 - 1 - 4*h*(4 + h**2) - 8*h**2
        check(left > 0 and left**2 >= 16*h**2*(4 + h**2)*c**2,
              "quadratic " + entry)
        check(zmin - c**2 * a**2 >= (1 - b)**2, "next step " + entry)
        t = b
    check(F("1.43")**2 > F("2.04"), "root")
    check(F("0.04") + 4*eta + 4*(1 + F("1.43") + eta) <= 10, "T")
    check(10*h**2 < 1, "compensating difference")
    check(F("0.201")**2 > F("0.04") + 4*eta, "last root")
    check(1 - c*(eta + F("0.201")) - c**2*t/(1 - t) > 0, "final sign")
    print("OK: rational bounds for the 2.04 theorem, including four refinements")


if __name__ == "__main__":
    verify()
