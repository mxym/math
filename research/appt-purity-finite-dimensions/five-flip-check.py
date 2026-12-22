"""Rational verification for the last five-edge graph, Python 3.10+."""
from fractions import Fraction as Q


def check(condition):
    if not condition:
        raise ArithmeticError("sign test failed")


def add(*polys):
    check(len({len(p) for p in polys}) == 1)
    return [sum(col) for col in zip(*polys)]


def scale(c, poly):
    return [c*x for x in poly]


def mul(f, g):
    result = [Q(0)]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            result[i+j] += x*y
    return result


def interval(lo, hi, r, eta):
    k, v, b = map(Q, (".94", "2.21", ".9248"))
    check((b-Q(2,3))**2 < Q(1,15))
    w = [Q(1), Q(1)]
    t = [lo, hi]
    lam = [1-lo, 1-hi]
    lin = add(scale(r, mul(lam,w)), scale(k*r, mul(lam,lam)),
              scale(-v, mul(t,w)))
    budget = add(scale(1+k*k-2*k*b, mul(w,w)), scale(-2, mul(t,w)),
                 scale(1+v*v, mul(t,t)))
    gap = add(mul(lin,lin), scale(-1, mul(budget,mul(w,w))))
    check(min(lin) > 0 and min(gap) > 0)
    check(0 <= eta <= 1)
    a0 = (1-eta)/2+eta*r*r
    a2 = (2*eta-1)/4+1/(8+4*eta)
    rho = (1-hi)/hi
    check(rho > 1 and a2 > 0 and 1/rho > Q(".0875"))
    vals = []
    for s in (Q(".8"), Q(1)):
        diff = ((Q(".165")+Q(".0875")*v*v)*s-Q(".804")
                -v*v/rho+1/(3*rho*hi*hi)-(rho-1)*(a0+a2*s*s))
        check(diff > Q(".004"))
        vals.append(diff)
    print(f"OK: t in [{lo}, {hi}], min endpoint gap {min(vals)}")


if __name__ == "__main__":
    interval(Q(0), Q(".09"), Q(".2"), Q(1,2))
    interval(Q(".09"), Q(".105"), Q(".185"), Q(2,3))
