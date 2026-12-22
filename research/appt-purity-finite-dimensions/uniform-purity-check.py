"""Replay the rational comparisons in uniform-purity.md (Python 3.10+)."""
from fractions import Fraction as Q


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def numbers(line):
    return tuple(map(Q, line.split()))


def small_case():
    d = Q(".01")
    c = Q("3.2")
    check((c*c*d - 1)/2 + c/10 < 0, "support pairing")
    p, a = numbers(".96 .93")
    check((1-p*a)**2 > (1-p*p)*(1+d-a*a), "product cutoff")
    k = 1 + Q(17, 4)**2
    for lower, upper in [(".036", ".09"), (".008", ".036")]:
        check((2-k*Q(upper))*Q(lower) >= d, "iteration")
    check((2-k*Q(".008"))*Q(".545") >= 1, "linear bound")
    check(k*Q(".545")**2 < Q("2.4")**2, "distance")
    p, cap, marg, s, lam, h = numbers(".083 .144 .093 .958 .77 .244")
    check(p+d/(2*p) <= cap and p+d <= marg, "marginals")
    check(1-3*d/2-2*cap*marg > s, "cubic")
    check(Q(3, 2)-(Q(1, 2)+2*cap*marg)/(1-d)-2*marg/s > lam, "eigenvalue")
    check(cap < h*lam**2, "Schmidt")
    check(lam*(1-2*p)-h*(1+lam)*(1+2*cap) > Q(".06"), "bracket")
    check(d/Q(".12") < Q(".09"), "first estimate")


ROWS = """
.083 .090 .016 .062 .803 3.111 .111 .774 .146 .244
.090 .105 .015 .056 .804 2.989 .084 .801 .153 .239
.105 .120 .014 .048 .810 2.778 .048 .850 .162 .225
.120 .135 .012 .039 .810 2.599 .030 .879 .173 .224
.135 .145 .011 .034 .809 2.448 .019 .903 .180 .221
.145 .150 .011 .033 .808 2.361 .014 .918 .184 .219
"""


def middle_table():
    d = Q(".01")
    edge = Q(".083")
    check(d/edge < Q(".121"), "m bound")
    # .121 sqrt(w/.083) <= .121 w / sqrt(.8*.083) for w >= .8
    check(Q(".121")**2 < Q(".8")*edge, "decreasing upper endpoint")
    for i, line in enumerate(ROWS.strip().splitlines(), 1):
        l, r, j, b, w, x, delta, lam, cap, h = numbers(line)
        label = f"row {i} "
        check(edge == l < r <= Q(".15"), label + "coverage")
        edge = r
        m = d/l
        root = (j-d/4)*2/d+1-d/(4*l*l)
        check(root > 0 and root**2 >= (1-l)/l, label + "J")
        z = l*(1-l)-d/2
        check(b*b < z/2 and b*b*(z-b*b) > j*j, label + "B")
        check(Q(".8") <= w <= 1-r-(d/2+b*b)/l, label + "w")
        check(x >= 2 and x*x >= w/l and w/r >= 4, label + "X")
        check(2*w > m*x, label + "positive denominator")
        top = max(d, m*x*(m*(x-2)+2*(1-l-w)))
        check(top <= (2*w-m*x)*delta, label + "Delta")
        check((lam-l)*(lam-(1-r-m-delta)) <= l*w, label + "lambda")
        check(lam > 0 and r+d/(2*r) <= cap <= h*lam*lam, label + "marginal")
        check(h < Q(".8"), label + "hyperplane")
        check(lam*(1-2*r)-h*(1+lam)*(1+2*cap) > Q(".06"), label + "bracket")
    check(edge == Q(".15"), "end of table")


def large_cases():
    d = Q(".01")
    p, m, z, j, b, x, g, s = numbers(".15 .067 .1225 .01 .03 2.61 .149 .324")
    check(m >= d/p and p*(1-p)-d/2 >= z, "moderate m and z")
    u = (j-d/4)*2/d+1-d/(4*p*p)
    check(u > 0 and u*u >= (1-p)/p, "moderate ab")
    check(b*b < z/2 and b*b*(z-b*b) > j*j, "moderate b")
    u = x-d/(2*p*p)
    check(u > 0 and u*u >= (1-p)/p, "moderate x")
    check((d/2+b*b)/p+(x-1)*m <= g, "moderate G")
    check((d/2+b*b)/p+(2*x-1)*m <= s, "moderate difference")
    check(m*m+2*b*b+4*m*g+s*s <= Q(".152") <= 1-d-Q(".91")**2, "moderate eigenvalue")
    check(Q(".6")+d/Q("1.2") < Q(".8")*Q(".91")**2, "moderate Schmidt")

    p, z, b, x, g, s = numbers(".6 .0334 1.4 .817 .87 1.93")
    check(Q(".96")*Q(".04")-d/2 == z, "large z")
    check((b*d)**2 < z/2 and b*b*(z-(b*d)**2) > Q(1, 16), "large b")
    check((1-p)/p <= x*x < 1, "large x")
    check((Q(1, 2)+b*b*d)/p <= g, "large G")
    check((Q(1, 2)+b*b*d+2*x-1)/p <= s, "large difference")
    check(1/(p*p)+2*b*b+4*g/p+s*s <= Q("16.23"), "large error")
    t = Q(".59")
    check(1+Q("16.23")*d <= 2*t-t*t*d, "large eigenvalue")
    p = Q(".96")
    check((p+d/(2*p))/(1-t*d)**2 <= Q(".98"), "large Schmidt")
    check(1+1/(2*Q(".98")*Q(".02")) <= 27 and 28*t*t < Q("3.2")**2, "large distance")

    m, x, g, s = numbers("1.05 .205 .782 1.05")
    check(1/p <= m and (1-p)/p <= x*x and 2*x < 1, "last m and x")
    check(Q(".75")/p <= g, "last G")
    check(g+1/(4*p)+d/(16*p**3) <= s, "two terms")
    check(m*m+4*m*g+s*s <= Q("2.35")**2, "unrotated distance")
    check(p*(1-p) <= Q(".2")**2, "small cross blocks")
    check(8*Q(".2")**2 <= (4*p*p*Q(".16"))**2, "rotation")
    check(1/(2*p)+d/(16*p**3) <= Q(".53"), "normalization")
    check(Q("2.35")+Q(".16")+Q(".53") <= Q("3.2"), "last distance")


if __name__ == "__main__":
    small_case()
    middle_table()
    large_cases()
    print("OK: rational bounds for squared radius 1.01, including six middle intervals")
