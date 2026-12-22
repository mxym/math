"""Integer comparisons for the hyperplane bound using two Schmidt weights."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("hyperplane-uniform-check.py")))
Poly, check, certify = (base[s] for s in ("Poly", "check", "certify"))
ROWS = [(Q(m), Q(v)**2) for m, v in [
    (".88", "2.28"), (".70", "2.23"), (".65", "2.21"), (".60", "2.20"),
    (".56", "2.18"), (".52", "2.17"), (".50", "2.16"), (".47", "2.15")]]
ROWS.append((Q(".73"), Q(5)))


NESTED = [(Q(m),Q(v)**2,Q(le)) for m,v,le in [
    (".38","2.07","5"), (".4","2.08","5"), (".42","2.09","5"),
    (".46","2.12","5.2")]]


def forms(k, inner, le=None, correction=Q(0)):
    x, z = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    X, Z = x*x, z*z
    H, J, V = 1+X, 1+Z, 1-Z
    L = H*J-x*V
    scale = (36 if le is None else 200)*correction.denominator
    s, n = scale*k.denominator, scale*k.numerator
    A = (n-s)*X-(s//2)*H*H
    A += int(s*correction/2)*X*H
    B = X*(n-s-s*H)
    C = n*X*X+s*H*H-s
    D = n*L*L-s*H*H*J*J+((s//2)*H*H-s*X)*V*V
    E = n*L-2*s*H*H*J-((s//2)*H*H-s)*x*V
    F = n*X*L+((s//2)*H*H-s)*x*V
    if inner:
        B += s*X*H
        p = 3 if le is None else 5
        cost = Q(29,4) if le is None else 1+le
        check((s*cost).denominator == 1)
        C -= int(s*cost)*X*H
        D -= (s//(2*p*p))*H*X*V*V
        E += (s//2)*X*H*x*V+(s//(2*p))*H*x*V
        F -= (s//2)*X*H*x*V+(s//(2*(p-1)))*H*x*V

    def determinant(a, b, shift=False):
        r = b*E+a*F
        if shift:
            r -= 2*s*b*H*H*Z
        return D*(b*b*A+2*a*b*X*B+a*a*X*C)-X*r*r
    return X, z, J, determinant


def comparisons():
    k0 = Q("2.15")**2
    for inner in (False, True):
        test = forms(k0, inner)[-1]
        yield test(61, 100, inner), (85, 200, 100)
    # For the variable threshold, the cap is piecewise constant or 1/x^2.
    for m, k in ROWS:
        X, z, J, test = forms(k, True)
        t = isqrt(10**6*m.denominator//m.numerator)+1
        check(t*t*m >= 10**6)
        a, b = m.numerator, m.denominator
        yield test(14*(b-a)*J, 15*(b*J+4*a*z)), (850, t, 1000)
        yield test(14*(X-1)*J, 15*(X*J+4*z)), (t, 1691, 1000)
    check(Q("1.691")**2*Q(".35") >= 1)
    X, z, J, test = forms(k0, True)
    yield test(14*13*J, 15*(20*J+28*z)), (1691, 2000, 1000)


def nested_tests():
    h, p = Q(".191"), Q(".28")
    a, b, c = 4*h/(1-h)**2, 4*h*h/(1-h), 8*h/(3*(1-h)**3)
    k0 = Q("2.07")**2
    check(c/p > a+p and 1+(b+c/p)**2/(4*(c/p-a-p)) < k0*(1-2*h))
    check(h*(1+Q("2.06")**2) >= 1)
    check(Q(".42")/Q(".58") < Q(".73"))
    check(Q(".46")/Q(".54") < Q(".88") and Q("2.28")**2 <= Q("5.2"))
    common = 85, 206, 100
    x = Poly({(1, 0): 1})
    H = 1+x*x
    yield 5*k0.numerator*(H-x)-k0.denominator*(10*H+2*x*H-5*x), common
    yield forms(k0, False)[-1](3, 4), common
    for m, k, le in NESTED:
        X, z, J, test = forms(k, True, le)
        a, b = m.numerator, m.denominator
        t = isqrt(10**6*b//a)+1
        check(t*t*m >= 10**6)
        yield test(3, 4, True), common
        yield test(14*(b-a)*J, 15*(b*J+4*a*z)), (850, t, 1000)
        yield test(14*(X-1)*J, 15*(X*J+4*z)), (t, 2060, 1000)


def verify(f, left, right=(0, 1, 1), depth=0):
    m, n, low = certify(f, left, right)
    if low > 0:
        return 1
    check(depth < 15)
    if depth % 2:
        a, b, c = left
        return (verify(f, (2*a, a+b, 2*c), right, depth+1)
                +verify(f, (a+b, 2*b, 2*c), right, depth+1))
    a, b, c = right
    return (verify(f, left, (2*a, a+b, 2*c), depth+1)
            +verify(f, left, (a+b, 2*b, 2*c), depth+1))


def bootstrap():
    check(Q(".423") / Q(".86")**2 < Q(".58"))
    check(Q(".25819")**2 < Q(1,15))
    check(1-(Q(2,3)+Q(".25819"))**2 < Q(".1447"))
    prior = None
    for row in [("2.50", ".14", ".43", ".88"), ("2.28", ".111", ".319", ".70"),
                ("2.23", ".106", ".306", ".65"), ("2.21", ".105", ".303", ".65")]:
        v, t, d, m = map(Q, row)
        if prior is not None:
            check((prior[0], v*v) in ROWS)
            for u in [t, prior[1]]:
                check(2*u-(1+v*v)*u*u > Q(".1447"))
        check((1-t)**2*(1-d)/2+t*t*v*v < Q(1,3))
        check(2*m*m/(1+m)**2 > d)
        prior = m, t
    b = Q(".424")
    check(b*b > Q("2.562")*Q(".14")/2)
    check((1-t)**2*(1-2*b*b) > (2*t*v*b)**2)
    check((1-t)*b+t*v*Q(".801") < Q(".577"))
    check(Q(".801")**2 > 1-2*b*b and Q(".577")**2 < Q(1,3))


if __name__ == "__main__":
    bootstrap()
    h, p = Q(1,5), Q(3,10)
    a, b, c = 4*h/(1-h)**2, 4*h*h/(1-h), 8*h/(3*(1-h)**3)
    check(c/p > a+p and 1+(b+c/p)**2/(4*(c/p-a-p)) < Q("2.15")**2*(1-2*h))
    check(Q(".85")**2*Q(".58") < Q(".42"))
    check(1+1/(2*Q(".88")*Q(".12")) < Q(25,4))
    boxes = [verify(f, left) for f, left in comparisons()]
    print(f"OK: {len(ROWS)} rows, {len(boxes)} comparisons, {sum(boxes)} boxes")
    boxes = [verify(f, left) for f, left in nested_tests()]
    print(f"OK: {len(NESTED)} nested rows, {len(boxes)} comparisons, {sum(boxes)} boxes")
