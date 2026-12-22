"""Verify scalar estimates in quantitative-flat.md and flat-subtractions.md."""
from fractions import Fraction as F


def check(test, label):
    if not test:
        raise ArithmeticError(label)


def verify():
    # The small b comparison.  x=b^(1/3), u=r*b.
    s, m, x, u, b = map(F, ("0.99", "2.01", "0.01", "0.060001", "0.000001"))
    check(x**3 == b and 6*x + b == u, "rounded r")
    d = s-u
    check(d > F("0.929") and (s+2*u+b)/d < F("1.2"), "row budget")
    c = F("2.10")
    check(m*(1 + m/(2*d*d)) <= min(c*c, F("4.36")), "C")
    check(1 + u/d <= F("1.065"), "e")
    check(1/(4*s) + (2 + c/s + c/(4*s))/(2*s) <= F("2.61"), "delta")
    check(F("1.065")*c/(2*s) <= F("1.14"), "coefficient of b")
    rem = 5 - F("2.61")*F("4.36")/6 - F("1.205")*x
    check(rem > 0 and rem*rem > F("1.2")**2*(6 + x*x), "comparison")
    # All Frobenius norms, with M >= 1 and b <= 1/64.
    check(1 + 1/(2*F(47, 64)**2) <= F("1.4")**2, "general C")
    check(F("4.25") + F("1.33")/4 + F("2.12")*F("1.04") < 7, "general sign")

    # Endpoint argument with a separate choice of r.
    s, r, b = F("0.993"), 2700, F(1, 20000)
    d, cap = s-r*b, s+(2*r+1)*b
    check((2*r+1)*b < s and d >= F("0.855"), "special row budget")
    c2 = m*(1 + m/(2*d*d))
    c = F("2.185")
    check(c2 < c*c, "special C")
    delta, e = c2/(r+1), b+r*b*b/d
    err = delta/(4*s) + ((2+c/s)*delta + (e+delta/(4*s))*c)/(2*s)
    diag, cross = F("0.0048"), F("0.00384")
    check(err+r*b*b/d < diag, "diagonal error")
    check((cap*b/d)**2*r < cross*cross, "cross error")
    check((1-s)*(1-s-diag) > cross*cross, "two-dimensional comparison")
    h, extra, y = F("0.12"), F("0.0005"), F(11, 4)
    check((s-b)**2 > (1-h*h)*(1+extra/2), "purity")
    check(extra + 4*(1-s) + 2*h*h < F("0.24")**2, "residual")
    lhs = (1-2*h)*y*y - 1 - 4*h*(4+h*h) - 8*h*h
    check(lhs > 0 and lhs*lhs >= 16*h*h*(4+h*h)*y*y, "hyperplane bound")
    check(s-2*h-F("0.24")*y == F("0.093"), "support")
    r = 39999
    check(r*(r+1)//2 == 799980000 and F(2, r+1) == b < extra, "threshold")
    print("OK: signed comparison, hyperplane estimate and low multiplicity cutoff")


if __name__ == "__main__":
    verify()
