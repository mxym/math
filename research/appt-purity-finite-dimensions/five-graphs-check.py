"""Rational graph certificates for five negative squares, Python 3.10+."""
from fractions import Fraction as Q


def check(condition):
    if not condition:
        raise ArithmeticError("comparison failed")


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def action(a, u):
    return [dot(row,u) for row in a]


def solve(a, b):
    n = len(a)
    rows = [list(row)+[v] for row,v in zip(a,b)]
    for i in range(n):
        j = next(j for j in range(i,n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [y-rows[j][i]*x for y,x in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]


def positive(a):
    """Positive definite on the subspace of vectors of sum zero."""
    n = len(a)-1
    c = [[a[i][j]-a[i][n]-a[n][j]+a[n][n] for j in range(n)] for i in range(n)]
    for i in range(n):
        check(c[i][i] > 0)
        for j in range(i+1,n):
            for k in range(i+1,n):
                c[j][k] -= c[j][i]*c[i][k]/c[i][i]


def support(a, inequalities):
    """For A and Cx >= b, compute a lower bound D*s^2 + H*s*(1-s)."""
    positive(a)
    n = len(a)
    cs = [[Q(1)]*n]+[row for row,b in inequalities]
    bs = [Q(1)]+[b for row,b in inequalities]
    p = len(cs)
    mat = [row+[-c[i] for c in cs] for i,row in enumerate(a)]
    mat += [list(c)+[Q(0)]*p for c in cs]
    z = solve(mat, [Q(0)]*n+bs)
    check(all(isinstance(v,Q) for v in z))
    x, multipliers = z[:n], z[n:]
    check(all(v >= 0 for v in multipliers[1:]))
    return dot(x, action(a, x)), 2*dot(multipliers[1:], bs[1:])


def coefficients(t, v, rho, r):
    # K + L*g - rho*d_psi/2 majorizes the required weighted trace.
    c = Q(1,3)
    p = Q(".577351")
    check(p*p > c)
    z = 1-(1+rho)*t
    check(0 <= z < 1 and rho > 0 and r > 0)
    k = v*v/rho+rho/2+(p*z*r-c)/(rho*t*t)
    l = (p*z/r-z*z)/(rho*t*t)
    check(l >= 0)
    return k, l


def concentration():
    l = Q("2.562")
    b = Q(".462")
    t = Q(".105")
    v = Q("2.21")
    check(b*b > Q(".8")**2/3)
    u = 1-2*b*b*l/(l-2*b*b)
    check((1-t)**2*u > (2*t*v*b*l*l/(l-2*b*b)**2)**2)
    check(u < Q(".699")**2 and (1-t)*b+t*v*Q(".699") < Q(".577"))
    check(Q(".577")**2 < Q(1,3))


def trace_limit(t,v):
    check(0 < t <= Q(".105"))
    for b in [t, Q(".105")]:
        check(2*b-(1+v*v)*b*b > Q(".1447"))


def table_five():
    # upper endpoint, lower bound for m, upper t, multiplier, tangent point
    return [tuple(map(Q,row.split())) for row in [
        "2.00 0 .09485 6.37 .541",
        "2.05 0 .09666 6.33 .538",
        "2.09 0 .09828 6.29 .535",
        "2.11 .42 .09916 6.485 .5365",
        "2.12 .42 .09962 6.474 .5358",
        "2.135 .46 .10033 6.52 .5335",
        "2.15 .46 .10108 6.464 .5317",
        "2.16 .47 .1016 6.448 .5302",
        "2.17 .50 .10213 6.524 .528",
        "2.18 .52 .10268 6.557 .5259",
        "2.20 .56 .10384 6.612 .5209",
        "2.21 .60 .10446 6.686 .5162"
    ]]


def five():
    lo = Q("1.8")
    for v, m, t, rho, r in table_five():
        trace_limit(t,v)
        k, l = coefficients(t,v,rho,r)
        a = [[(rho-1)/2 if i == j else
              -l/2 if min(i,j) == 0 or max(i,j) == 2 else Q(0)
              for i in range(5)] for j in range(5)]
        constraints = []
        if m > 0:
            constraints.append(([m,1,0,0,0],m))
        if m >= Q(".50"):
            constraints.append(([1,-1,0,0,0],Q(0)))
        d, h = support(a, constraints)
        b = Q(".165")+Q(".0875")*lo*lo
        check(b+h > 0)
        for s in (Q(".8"),Q(1)):
            gap = d*s*s + h*s*(1-s) + b*s - Q(".33") - k
            check(gap > 0)
        lo = v
    check(lo == Q("2.21"))
    print(f"OK: five-vertex graph, {len(table_five())} intervals")


if __name__ == "__main__":
    concentration()
    five()
