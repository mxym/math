"""Rational arithmetic for cubic-radii.md. Python 3.10+."""
from fractions import Fraction as Q


def check(statement):
    if not statement:
        raise ArithmeticError("comparison failed")


ROWS = [(Q(c), Q(d)) for c,d in [
    (".375", ".038"), (".4", ".0415"), (".42", ".044"),
    (".43", ".045"), (".475", ".0495")]]


def check_rows():
    L = Q(25,4)
    for c, d in ROWS:
        for t in (Q(".2"), c/L):
            check(t-(1+L)*t*t/2 > d)
        a = 2*L**2/(L-c)-(1+L)/2
        b = 4*c*L/(L-c)-1
        f = 2*c**2/(L-c)
        check(a > 0 and 4*a*(f-d) > b*b)
    for base, loss, bound in [(".8064", "1.45", ".092"), (".845", ".75", ".10")]:
        for d in (Q(0), Q(bound)):
            z = Q(base)-Q(loss)*d
            check(z > Q(".71")*(1-d) and z > Q(".728")-Q(".6")*d)
    e = Q(".0005")
    v = ((1-e)**2/Q(".4753")-Q("2.10")-e*e)/(2*e)
    check(v > 0 and v*v >= Q("2.10"))
    check((Q(1,4)-Q(".038"))**2 < Q(3,64))


def verify_rank(r, s):
    k = r*(r-1)//2+s
    for c, d in ROWS:
        # If lambda^2+lambda < u, the exact equation gives lambda > l.
        u = 2*k*(1-d)
        l = r-1+Q(s*s)/(u-s)
        # Once lambda^2+lambda >= u, compare with sqrt(4kc).
        if l*l+l >= u and u >= 4*k*c and (u-4*k*c)**2 >= 4*k*c:
            return True
    return False


if __name__ == "__main__":
    check_rows()
    extra = {20,22,27,29,34,35,37,38,42,43,44,46,47,48}
    tested = set()
    for r in range(6,14):
        for s in range(1,r):
            k = r*(r-1)//2+s
            if k in extra or k >= 51:
                if not verify_rank(r,s):
                    raise ArithmeticError(f"failed at k={k}")
                tested.add(k)
    check(extra <= tested)
    print(f"OK: five rows, robust 2.10 comparison, {len(tested)} nontriangular ranks")
