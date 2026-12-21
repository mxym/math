"""Uniform two-variable estimate for the two largest eigenvalues.
All endpoints are integers in units of 2**-48. Python 3.10 or later.
"""
from math import isqrt

S = 1 << 48


def up(n, d):
    return -((-n)//d)


class Interval:
    def __init__(self, lo, hi):
        if lo > hi:
            raise ArithmeticError((lo,hi))
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        return Interval(self.lo+other.lo, self.hi+other.hi)

    def __sub__(self, other):
        return Interval(self.lo-other.hi, self.hi-other.lo)

    def __mul__(self, other):
        vals = [i*j for i in (self.lo,self.hi) for j in (other.lo,other.hi)]
        return Interval(min(vals)//S, up(max(vals),S))

    def __truediv__(self, other):
        if other.lo <= 0:
            raise ZeroDivisionError()
        return self * Interval(S*S//other.hi, up(S*S,other.lo))

    def sq(self):
        a, b = self.lo, self.hi
        lower = 0 if a<=0<=b else min(a*a,b*b)//S
        return Interval(lower,up(max(a*a,b*b),S))

    def root(self):
        # Applied only to known nonnegative expressions.
        return Interval(isqrt(max(0,self.lo)*S),isqrt(self.hi*S)+1)

    def pos(self):
        return Interval(max(0,self.lo),max(0,self.hi))


def const(n):
    return Interval(n*S,n*S)


one,two,three,four,five = map(const,range(1,6))


def certify(z,u):
    d = (one+z.sq())/two
    Q = (one+z.sq()).root()
    P = one/(two*(Q+one))
    x = ((d+z*u)/two).root()
    y = ((d-z*u)/two).root()
    X = P-u.sq()/((d+two*x*y)*(Q+x+y))
    if X.hi < 0:
        return 1
    h, p = (one+z)/two, (one-z)/two
    a = (h.sq()-z*u.sq()).root()
    b = (p.sq()+z*u.sq()).root()
    L = (one-two*u.sq()).sq()/(two*(Q+a+b)*(a+b).sq())
    J = (one-u)*((one+u)*(one-p*u/a)).root()/(two*(a+p))
    Y = (y.sq()-(z*J).sq()).root()
    G = X-J.sq()/(y+Y)
    cost = (J-three*(P*a).root()/five).pos().sq()/(two*Y)
    return 2 if (G+cost).hi < (four*(P*L).root()/five).lo else 0


def run():
    stack = [(0,S,0,S)]
    counts = [0,0,0]
    width = S
    while stack:
        l,h,a,b = stack.pop()
        try:
            result = certify(Interval(l,h),Interval(a,b))
        except ZeroDivisionError:
            result = 0
        counts[result] += 1
        if result:
            width = min(width,h-l,b-a)
        elif max(h-l,b-a)==1:
            raise ArithmeticError((l,h,a,b))
        elif h-l>=b-a:
            t=(l+h)//2
            stack.extend(((l,t,a,b),(t,h,a,b)))
        else:
            t=(a+b)//2
            stack.extend(((l,h,a,t),(l,h,t,b)))
    print("Scale",S,"smallest width 1 /",S//width)
    print("Boxes",sum(counts),"split",counts[0],"X < 0",counts[1],"quadratic",counts[2])
    print("PASS")


if __name__ == "__main__":
    run()
