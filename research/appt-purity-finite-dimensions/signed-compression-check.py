"""Rational cover and constant checks for signed-compression.md, Python 3.10+."""
from fractions import Fraction as F
from math import isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("failed a comparison in signed-compression.md")


def root(x):
    """Upper bound for the nonnegative square root, with strict upward rounding."""
    n = 10**9
    check(x >= 0)
    return F(isqrt(x.numerator*n*n//x.denominator)+1, n)


def weight(t):
    return 2*t*t/(1-2*t)


def cost(t):
    return 2*t/(1-2*t)+2*t


def certificate(h0, h, k0, k):
    # k0 <= k_true <= h_true <= h on the part being tested.
    k = min(k, h)
    h0 = max(h0, k0)
    A = 1 + weight(h0) + weight(k0)
    rem = F("2.17") - 4*A/(1+A)
    if rem < 0:
        return True
    q = root(h*k)
    c = 1/(1-q)
    a = 1-3*h
    b = 2*root(2*h*(h+k))*c
    z = 1+8*h*h+2*(h+k)*c*c+4*h*h*c
    y = (b+root(b*b+4*a*z))/(2*a)
    return y*root(rem)+q*c*(1+(cost(h)+cost(k))/(1+A)) < 1


def cover():
    limit = F(".3")
    check(1-2/F("2.17") < limit**2)
    queue = [(F(0), limit, F(0), limit, 0)]
    leaves = 0
    deepest = 0
    while queue:
        x, X, y, Y, depth = queue.pop()
        if y > X:
            continue
        if certificate(x, X, y, Y):
            leaves += 1
            deepest = max(deepest, depth)
            continue
        check(depth < 36)
        if X-x >= Y-y:
            t = (x+X)/2
            queue.extend([(x, t, y, Y, depth+1), (t, X, y, Y, depth+1)])
        else:
            t = (y+Y)/2
            queue.extend([(x, X, y, t, depth+1), (x, X, t, Y, depth+1)])
    print("Schmidt weights: certified boxes", leaves, "maximum depth", deepest)


def constants(signed, denominator, M, s, r):
    b, M, s = F(1, denominator), F(M), F(s)
    C = root(M)
    if signed:
        check((2*r+1)*b < s)
        d, D = s-r*b, s+(2*r+1)*b
        p = r*b*b/d
        delta = (1+M/(2*d*d))*M/(r+1)
        j2 = (s+b)*D*r*b*b/(d*d)
    else:
        check(r*b < s)
        d, D = s-(r+1)*b/2, s+(r-1)*b
        p = r*b*b/(4*d)
        delta = (1+M/(4*d*d))*M/(r+1)
        j2 = s*D*r*b*b/(4*d*d)
    E = (1+C/(2*s))*delta/s + C*(b+p)/(2*s)
    check(b < s < 1 and (1-s)*(1-s-E-p) > j2)
    check(M <= F("2.17")*(s-b)**2)
    print("PASS", "signed" if signed else "subtraction", denominator, M, s, r)


if __name__ == "__main__":
    cover()
    constants(False, 800, "2.01", ".9685", 310)
    constants(False, 1000, "2.04", ".9735", 380)
    constants(True, 2500, "2.04", ".973", 510)
    constants(True, 5000, "2.08", ".984", 880)
    constants(True, 10000, "2.12", ".9905", 1510)
    constants(True, 30000, "2.14", ".9955", 3470)
