"""Exact arithmetic for bounded-subtractions.md. Python 3.10+, no dependencies."""
from fractions import Fraction as Q


def verify(condition):
    if not condition:
        raise ArithmeticError("failed a bound in bounded-subtractions.md")


def main():
    s, b, M = Q(".944"), Q(1, 400), Q("2.0025")
    C, r = Q("1.416"), 185
    verify(C**2 >= M and r*b < s)
    d = s - (r+1)*b/2
    D0 = s + (r-1)*b
    p = r*b*b/(4*d)
    delta = (1 + M/(4*d**2))*M/(r+1)
    E = (1 + C/(2*s))*delta/s + C*(b+p)/(2*s)
    j2 = s*D0*r*b*b/(4*d*d)
    verify(E+p < Q(".0424") and j2 < Q(".000758"))
    verify((1-s)*(1-s-Q(".0424")) > Q(".000758"))

    z = (M+b*b)/2
    cost = Q(".116")
    verify(z <= Q("1.001")**2)
    verify(1-2*s+z+b*Q("1.001") < cost)
    verify(cost < (1-Q(".65"))**2 and cost/Q(".65") < Q(1, 2))
    h, c, y = Q(".09"), Q("1.1"), Q("1.75")
    verify(Q(".3")**2 == h and Q(".05")**2 == b)
    w = (Q(".3")-Q(".05"))**2
    verify(w == Q(1, 16) and 2*w*(1-w) > cost)
    verify(c*(1-h) > 1)
    verify((1-3*h)*y*y > 1+8*h*h+4*h*c*c+4*h*h*c+4*h*c*y)

    alpha = s-b/2
    verify(0 < M-2*alpha**2 < Q(".475")**2)
    verify(s-alpha*h*c-Q(".475")*y >= Q(".019"))
    r = 799
    verify(r*(r+1)//2 == 319600 and Q(2, r+1) == b == M-2)
    print("OK: square root comparison, Schmidt weight, compression, rank 319600")


if __name__ == "__main__":
    main()
