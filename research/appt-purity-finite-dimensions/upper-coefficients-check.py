"""Polynomial certificate for the two-amplitude inequality. Python 3.10+.

The scalar polynomials in upper-coefficients.md are constructed over Q.
The only partitions used after their construction are fixed in boxes().
"""
from fractions import Fraction as F
from math import comb, lcm

ZERO = (0, 0, 0)


class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        if not isinstance(other, Poly):
            other = {ZERO: F(other)}
        for k, b in other.items():
            out[k] = out.get(k, 0) + b
            if not out[k]:
                del out[k]
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly((k, -a) for k, a in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly((k, a*other) for k, a in self.items() if a*other)
        out = Poly()
        for (i, j, k), a in self.items():
            for (l, m, n), b in other.items():
                pos = i+l, j+m, k+n
                out[pos] = out.get(pos, 0) + a*b
        return Poly((k, a) for k, a in out.items() if a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * F(1, other)

    def __pow__(self, power):
        out = Poly({ZERO: F(1)})
        for _ in range(power):
            out = out*self
        return out


def polynomials(x, u, v):
    k, l = 1+x*x, 1-x*x
    a, t = k/2-x*x*u*v, l/2+x*x*u*(1-v)
    d = (1-v)*(t+l/2)+x*x*u*v*v
    z = 1-u*d
    s = x*x*z
    n = k*k*d-4*x**4*u*v*v
    b = d-x*(1-v)
    e = a*l/2+s+x*u*a*b
    r, m = 1+3*z, k*k+4*x*x
    X = 2*x*x*l*k*a-2*x*x*u*v*l*l*a-x*x*u*n
    Y = (1-x)**2*k*a/2-2*x**3*u*v*a+x*u*n/4
    f = d*a*(l*t/2-s)-x*(1-v)*t*(a*l/2+s)
    g = x*x*u*m*(x*n*r/2+2*x*d*z*k*k-(1-x)**4*k*a*r*v/4)-2*x*x*l*l*Y*r
    I = X*x*k*k*t*r*m+f*x*l*l*k*r*m*7/4+g*l*l*t*5/8
    J = (X*Y*x*k*v*e*r+(X*x-Y*l*l)*n*x*e*r/2
         + Y*(t*t-s)*b*l*l*k*k*a*r+X*2*d*z*x*x*k*k*e)
    A = J-2*v*Y*x**5*l*k*a*e*r
    B = J-v*(1-x)**4*X*x*k*a*e*r/4
    Z = (64*(83-200*x)*u*f*x*x*l*l*k*a*e*r*m/200
         + 36*(100*x-31)*u*g*x*l*l*a*e*t/100)
    return I, A*t*m+Z, B*t*m+Z


def boxes():
    interval, full = (62, 83, 200), (0, 1, 1)
    left, right = (0, 1, 2), (1, 2, 2)
    return [
        [(interval, full, full)],
        [(interval, left, full), (interval, right, left),
         ((124, 145, 400), right, right),
         ((145, 166, 400), right, (2, 3, 4)),
         ((145, 166, 400), right, (3, 4, 4))],
        [(interval, full, left), (interval, full, right)]
    ]


def transform(terms, axis, degree, interval):
    # Substitute (a+b*t)/(d*(1+t)) and multiply by (d*(1+t))**degree.
    a, b, d = interval
    n = degree
    columns = []
    for j in range(n+1):
        col = [0]*(n+1)
        for l in range(j+1):
            c = comb(j, l)*a**(j-l)*b**l*d**(n-j)
            for i in range(n-j+1):
                col[l+i] += c*comb(n-j, i)
        columns.append(col)
    out = {}
    for pos, coeff in terms.items():
        for i, weight in enumerate(columns[pos[axis]]):
            idx = pos[:axis]+(i,)+pos[axis+1:]
            out[idx] = out.get(idx, 0) + coeff*weight
    return out


def verify():
    args = [Poly({e: F(1)}) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    for number, (p, cells) in enumerate(zip(polynomials(*args), boxes()), 1):
        degrees = tuple(max(idx[j] for idx in p) for j in range(3))
        den = lcm(*(v.denominator for v in p.values()))
        initial = {k: int(v*den) for k, v in p.items()}
        print("Polynomial", number, "degrees", degrees, "denominator", den)
        for box in cells:
            c = initial
            scale = den
            for j, (n, interval) in enumerate(zip(degrees, box)):
                c = transform(c, j, n, interval)
                scale *= interval[2]**n
            size = (degrees[0]+1)*(degrees[1]+1)*(degrees[2]+1)
            if len(c) != size or min(c.values()) <= 0:
                raise ArithmeticError((number, box))
            minimum = min((v*10**8)//(scale*comb(degrees[0], i)*comb(degrees[1], j)
                                        *comb(degrees[2], k)) for (i, j, k), v in c.items())
            print("  coefficients", size, "minimum times 10^8 rounded down", minimum)
    print("PASS: three positive polynomials on eight fixed boxes")


if __name__ == "__main__":
    verify()
