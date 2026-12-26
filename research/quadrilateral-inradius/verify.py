"""Check the curvature identity in proof.md over Z[U,V,d] by coefficient arithmetic.

Run with Python 3.10 or newer. No third-party dependencies.
This checks algebra, not the geometry or the quantifiers of the theorem.
"""

ZERO = (0, 0, 0)
ONE = {ZERO: 1}


def add(a, b):
    result = a.copy()
    for key, value in b.items():
        result[key] = result.get(key, 0) + value
    return {k: v for k, v in result.items() if v}


def mul(a, b):
    result = {}
    for (i, j, k), a0 in a.items():
        for (l, m, n), b0 in b.items():
            key = (i+l, j+m, k+n)
            result[key] = result.get(key, 0) + a0*b0
    return {k: v for k, v in result.items() if v}


class RF:
    """Unreduced rational functions of three indeterminates."""

    def __init__(self, numerator, denominator=ONE):
        if not denominator:
            raise ZeroDivisionError
        self.n = numerator
        self.d = denominator

    @staticmethod
    def wrap(x):
        if isinstance(x, int):
            return RF({ZERO: x} if x else {})
        if not isinstance(x, RF):
            raise TypeError(x)
        return x

    def __add__(self, other):
        y = self.wrap(other)
        return RF(add(mul(self.n, y.d), mul(y.n, self.d)), mul(self.d, y.d))

    __radd__ = __add__

    def __neg__(self):
        return RF({k: -v for k, v in self.n.items()}, self.d)

    def __sub__(self, other):
        return self + (-self.wrap(other))

    def __rsub__(self, other):
        return self.wrap(other) + (-self)

    def __mul__(self, other):
        y = self.wrap(other)
        return RF(mul(self.n, y.n), mul(self.d, y.d))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = self.wrap(other)
        return RF(mul(self.n, y.d), mul(self.d, y.n))

    def __rtruediv__(self, other):
        return self.wrap(other) / self

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError(n)
        result = RF(ONE)
        for _ in range(n):
            result *= self
        return result


def check(label, lhs, rhs):
    residual = (RF.wrap(lhs) - rhs).n
    if residual:
        raise ArithmeticError((label, residual))
    print(label, "OK")


def main():
    U, V, d = (RF({index: 1}) for index in ((1,0,0), (0,1,0), (0,0,1)))
    p = (U**2-1)/(2*U)
    q = (1-V**2)/(2*V)
    Lp = (U**2+1)/(2*U)
    Lq = (V**2+1)/(2*V)
    check("square root p", Lp**2, 1+p**2)
    check("square root q", Lq**2, 1+q**2)
    P = 1 + p/Lp
    Q0 = 1 - q/Lq
    b = (1-d)*Q0
    Q = Q0-b
    y = 2*U*V/(U*V-1)
    a = U+V+b*q
    check("height", (p-q)*y, a-b*q)
    check("active boundary", p+Lp, a+(1-b)*q-Lq)
    check("positive y-b factor", (y-b)*(U*V-1)*(1+V**2),
          2*V*(U+V+d*V*(U*V-1)))

    # Second derivative on a straight tangent, from the chain rule.
    yp = ((y-b)/Q-y/P)/(p-q)
    pp = 1/P
    qp = 1/Q
    ppp = -2*pp*yp/y
    qpp = -2*qp*yp/(y-b)
    hessian = pp**2/Lp**3+qp**2/Lq**3+P*ppp-Q*qpp
    N = (1+U**2)*(1+d*V**2)+d**3*V**2*(1+V**2)-d**2*U*V*(1+V**2)
    den = d**2*V*(1+U**2)*(1+V**2)*(U+V+d*V*(U*V-1))
    check("tangent Hessian", hessian, 2*(U+V)*N/den)
    check("AM-GM gap", 4*(1+d*V**2)-d*(1+V**2), 4-d+3*d*V**2)


if __name__ == "__main__":
    main()
