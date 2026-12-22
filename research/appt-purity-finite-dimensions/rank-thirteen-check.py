"""Five more rank limits for all Schatten exponents. Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("rank-nineteen-check.py")))
check, graphs = base["check"], base["graphs"]


def cubic():
    h, x, beta = map(Q, (".404", ".855", ".4"))
    check(1 < (1+4*Q(".369"))*h)
    check((4*h/(1+h)-1)*h < Q(".062"))
    check((2*beta)**2 > Q(".631"))
    check(Q(".076")*Q("1.203") < Q(".092"))
    check(1-Q(".924")**2 < Q(".147"))
    check(-Q(".5")+beta*(Q(".25")+2) > 0)
    for d in [Q(0), Q(".147")]:
        e2 = Q(".152")-d
        b = Q(".092")-e2/2+Q(".062")*d
        b += beta*(Q(".038")+e2/4-3*d/4+2*e2+(Q(".631")-d)/8)
        bound = 1-3*d/2-b
        check(bound > Q(".71")*(1-d))
        check(bound > x**3 and (bound-x**3)**2 > (1-d-x*x)**3)
    check(h < Q(".58")*x*x)


def rows(k):
    # Each row gives v, t_*, and the next cap on the weight ratio, if any.
    return [tuple(map(Q,row.split())) for row in {
        9: ["2.5 .0813 .52", "2.17 .0722 0"],
        11: ["2.5 .1168 .60", "2.2 .0922 .46", "2.12 .08922 0"],
        13: ["2.5 .145 .70", "2.23 .1069 .46", "2.12 .1006 0",
             "2.08 .0992 0"],
        17: ["2.5 .145 .65", "2.21 .1000 .42", "2.09 .0946 .38",
             "2.07 .09385 0"],
        18: ["2.5 .145 .65", "2.21 .1008 .42", "2.09 .0953 .38",
             "2.07 .09452 0"]
    }[k]]


def trace_test(k, c, delta):
    last = Q(".145")
    for v, t, m in rows(k):
        check(t <= last)
        if t < last:
            for z in (t,last):
                check(2*z-(1+v*v)*z*z > delta)
        d = 1-2*(c-v*v*t*t)/(1-t)**2
        if m:
            check(d < 2*m*m/(1+m)**2)
        if k == 13 and v == Q("2.12"):
            check(d < Q(".181"))
            a, b, u = Q(8,49), Q(".523"), Q(".181")
            check(12*a*a > (u*u-a*a)/2)
            check(b*b > a/2 and (b*b-a/2)**2 > 6*(u*u-a*a))
            j = (1-a)/2
            check((1-t)**2*j*(j-b*b) > t*t*v*v*b*b)
            root = Q(".614")
            check(root**2 < c and root > (1-t)*b)
            check((root-(1-t)*b)**2*j > t*t*v*v*(j-b*b))
        last = t
    return v, t


def parameters(k, n):
    # ell, rho, whether to use n row contributions
    ell, rho, use = {
        9: ("3.646", "10.31", False),
        11: ("4.052", "8.07", True) if n == 6 else ("3.78", "8.33", False),
        13: {6: ("4.428", "7.32", True), 7: ("4.254", "7.28", True),
             8: ("4.163", "7.26", True)}.get(n, ("3.924", "7.52", False)),
        17: ("5.1356", "8.255", False),
        18: ("5.2966", "8.228", False)
    }[k]
    return Q(ell), Q(rho), use


def compare(root, v, t, ell, rho, n=0, end=None):
    z = 1-(1+rho)*t
    check(0 <= z < root and rho > 1)
    w = Q(1) if n else Q(0)
    beta = (Q(".165")+Q(".0875")*v*v)*Q("1.581")*w
    check(Q("1.581")**2*Q(".4") < 1)
    if n:
        check(1/rho > Q(".0875"))
    # A*b^2 - 2*H*b + J <= 0 is necessary.
    a = (rho-w)/ell+z*z/(rho*t*t)
    h = root*z/(rho*t*t)-beta/2
    j = root*root/(rho*t*t)-v*v/rho-rho/2-(Q(".2")+Q(".026")*n)*w
    check(a > 0)
    if end is None:
        check(a*j > h*h)
        return j-h*h/a
    check(a*end <= h and a*end*end-2*h*end+j > 0)
    return a*end*end-2*h*end+j


def rank(k):
    r = (1+isqrt(1+8*k))//2
    s = k-r*(r-1)//2
    check(0 < s < r)
    l = base["lower_spectral"](r,s)
    c, alpha = l*l/(4*k), l/(2*k)
    check(c >= Q(".369") and alpha < Q(".203") and 2*c+alpha > Q(".924"))
    v, t = trace_test(k, c, 1-(2*c+alpha)**2)
    root = Q(isqrt(c.numerator*10**14//c.denominator),10**7)
    check(root*root <= c)
    gaps = []
    if k in (11,13):
        ell = parameters(k,6)[0]
        gaps.append(compare(root, Q("1.8"), t, ell, Q("8.38" if k == 11 else "7.59")))
        end, rho = ((".533","4.5") if k == 11 else (".557","5.1"))
        check(Q(end)**2 >= Q(".07")*ell)
        gaps.append(compare(root, v, t, ell, Q(rho), end=Q(end)))
    count = 0
    for g in graphs["partitions"](k):
        n = max(g)+1
        ell, rho, use = parameters(k,n)
        graphs["positive_pivots"](g,ell)
        gaps.append(compare(root,v,t,ell,rho,n if use else 0))
        count += 1
    check(min(gaps) > Q(".0005"))
    print(f"OK: k={k}, {count} strict partitions, all gaps > 1/2000")


if __name__ == "__main__":
    cubic()
    for k in (9,11,13,17,18):
        rank(k)
