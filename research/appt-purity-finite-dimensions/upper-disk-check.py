"""Closed interval certificate for the two upper outliers. Python 3.10+.

Every endpoint represents an integer divided by UNIT. No floating point
operations or external packages are used.
"""
from math import isqrt

UNIT = 10**12


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(self, y):
        if isinstance(y, int):
            return I(self.lo + UNIT*y, self.hi + UNIT*y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if isinstance(y, int):
            if y < 0:
                return -self * (-y)
            return I(self.lo*y, self.hi*y)
        ends = (self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi)
        return I(min(ends)//UNIT, -((-max(ends))//UNIT))

    __rmul__ = __mul__

    def __truediv__(self, y):
        if isinstance(y, int):
            if y <= 0:
                raise ArithmeticError("nonpositive denominator")
            return I(self.lo//y, -((-self.hi)//y))
        if y.lo <= 0:
            raise ArithmeticError("interval not strictly positive")
        below = y.hi if self.lo >= 0 else y.lo
        above = y.lo if self.hi >= 0 else y.hi
        return I(self.lo*UNIT//below, -((-self.hi*UNIT)//above))

    def __rtruediv__(self, y):
        return I(y*UNIT, y*UNIT)/self

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError("negative radicand")
        return I(isqrt(self.lo*UNIT), isqrt(self.hi*UNIT)+1)


def test(box):
    p2, D, th = box
    q2 = 1-p2
    q, p = q2.sqrt(), p2.sqrt()
    m, n = q/2, p/2
    r = 1-th
    h, d = r*D, th*D
    a = I(UNIT//2, UNIT//2)-h
    P2 = q2/4+d
    G = th+h*r
    Q2 = p2/4-D*G
    if P2.lo > (a*a).hi or Q2.hi < 0:
        return 1
    Q2 = I(max(0, Q2.lo), Q2.hi)
    P, Q = P2.sqrt(), Q2.sqrt()
    t = Q2/a
    gap = (P2-Q2)/a
    delta = th/(P+m)
    if (G*(m-Q2/P)).lo > (n*delta*(m+t)).hi:
        return 2
    U0 = (th+q2*h*r)/a
    U = U0*D
    X = 1/q-1-2*h-U/q2
    Y = 1/p-1-2*h+U/p2
    if Y.lo <= 0:
        return 0
    L = G*Q/((n+Q)*a)
    cy = (1-p)*(1-p)/(2*p)
    if (D*(U0/2+L-cy*r)).lo > (p2*Y*q2/(2*(1+p2))).hi:
        return 3
    if X.lo <= 0:
        return 0
    B = G/n-delta
    if B.lo < 0:
        B = I(0, B.hi)
    g = B/(m+t+D*B)
    cx = (1-q)*(1-q)/(2*q)
    cost = X*Y*r+(X-Y)*U0/2+Y*gap*g+X*L
    if cost.lo > max((r*Y*cx).hi, (r*X*cy).hi):
        return 4
    return 0


def verify():
    initial = (I(3276*UNIT//10000, UNIT//2), I(0, 15*UNIT//100), I(0, UNIT))
    stack = [(initial, 0)]
    counts = [0]*5
    deepest = 0
    while stack:
        box, depth = stack.pop()
        deepest = max(depth, deepest)
        code = test(box)
        if code:
            counts[code] += 1
            continue
        lengths = [(v.hi-v.lo)*weight for v, weight in zip(box, (6, 7, 1))]
        j = lengths.index(max(lengths))
        lo, hi = box[j].lo, box[j].hi
        mid = (lo+hi)//2
        if not lo < mid < hi:
            raise ArithmeticError("unresolved box", [(v.lo, v.hi) for v in box])
        for part in [I(lo, mid), I(mid, hi)]:
            stack.append((box[:j]+(part,)+box[j+1:], depth+1))
    print("PASS", sum(counts), "leaves at maximum depth", deepest)
    print("Counts by test", counts[1:])


if __name__ == "__main__":
    verify()
