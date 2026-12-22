"""Verify the graph and quadratic comparisons for ranks four and nine."""
from fractions import Fraction as Q


def check(test):
    if not test:
        raise ArithmeticError("failed comparison")


def partitions(n, low=1):
    """Strict partitions, listed in increasing order."""
    if n == 0:
        yield ()
    for i in range(low,n+1):
        for rest in partitions(n-i, i+1):
            yield (i,) + rest


def positive_pivots(g, bound):
    n = max(g)+1
    a = [[bound if i == j else -Q(int(max(i,j) in g))
          for j in range(n)] for i in range(n)]
    pivots = []
    for i in range(n):
        check(a[i][i] > 0)
        pivots.append(a[i][i])
        for j in range(i+1, n):
            for l in range(i+1, n):
                a[j][l] -= a[j][i]*a[i][l]/a[i][i]
    return min(pivots)


def rank_four_cubic():
    h, eta = Q(".423"), Q(".26")
    check((1-h)**2 < Q(1,3))
    check(2*h*h < eta*(1+h))
    check(Q(".82")**2 > Q(2,3))
    alpha = Q(".2886")
    check(alpha**2 < Q(1,12))
    check(1-Q(1,3)+2*alpha/3-Q("2.14")*(Q(1,3)-alpha) > Q(".762"))
    x = Q(".78")
    for d in (Q(0), Q(".088")):
        b = Q(".762")-Q("1.21")*d
        check(b > Q(".71")*(1-d))
        check(b > x**3 and (b-x**3)**2 > (1-d-x*x)**3)
    check(h < Q(".8")*x*x)


def rank(k, c, l, alpha, t, tmax):
    p = [positive_pivots(g, l) for g in partitions(k)]
    check(alpha**2 < c/k and 1-2*c-alpha < Q(".046"))
    d = 1-(2*c+alpha)**2
    check(d < (Q(".088") if k == 4 else Q(".0904")))
    for z in (t, tmax):
        check(2*z-Q(29,4)*z*z > d)
    m = Q(25,4)*t*t
    u = c*(l-2*c)
    a = u*(1-t)**2+2*c*(1+l)*m
    b = 2*u*t*(1-t)-4*c*(1+l)*m
    f = u*t*t-m*(l-2*c*(1+l))
    check(a > 0 and 4*a*f > b*b)
    print(f"k={k}, {len(p)} graphs, minimum pivot {min(p)}, positive quadratic")


if __name__ == "__main__":
    rank_four_cubic()
    rank(4, Q(1,3), Q("2.171"), Q(".2886"), Q(".055"), Q(".22"))
    rank(9, Q(3,8), Q("3.646"), Q(".2041"), Q(".057"), Q(".2"))
