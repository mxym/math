"""Exact sign and coverage checks for the twelve-edge argument, Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
pre = run_path(str(here/"rank-thirteen-check.py"))
check, graphs = pre["check"], pre["graphs"]
support = run_path(str(here/"five-graphs-check.py"))["support"]
poly = run_path(str(here/"five-flip-check.py"))
add, mul, scale = (poly[key] for key in ("add", "mul", "scale"))
ell0 = Q("4.2014723")
c, alpha = ell0**2/48, ell0/24
delta0 = 1-c-(c+alpha)**2/(1-c)
p = Q(".6064303")
ratios = {Q(v):Q(m) for v,m in [
    ("2.07",".38"), ("2.08",".40"), ("2.09",".42"), ("2.12",".46"),
    ("2.15",".47"), ("2.16",".50"), ("2.17",".52"), ("2.18",".56")]}
partitions = list(graphs["partitions"](12))


def cubic():
    check(4 < ell0 < 5 and (ell0**2+ell0-2)*(ell0-4) < 4)
    check(c > Q(".36775") and alpha < Q(".1751"))
    check(1-2*c-alpha < Q(".08943") and delta0 < Q(".1663"))
    check(p*p >= c and Q(".60643")**2 <= c)
    h, beta, a, x = map(Q, (".405",".4","4.5",".84"))
    check(h*(1+4*c) > 1 and (4*h/(1+h)-1)*h < Q(".063"))
    check(4*beta*beta > 1-c and -Q(".5")+beta*(Q(".25")+a/2) > 0)
    for d in (Q(0),Q(".1663")):
        D = Q(".08943")
        e2 = 2*D-d
        b = Q("1.1751")*D-e2/2+Q(".063")*d
        b += beta*(D/2+e2/4-3*d/4+(a*e2+(Q(".63225")-d)/a)/2)
        bound = 1-3*d/2-b
        check(bound > Q(".71")*(1-d) and bound > x**3)
        check((bound-x**3)**2 > (1-d-x*x)**3)
    check(h < Q(".58")*x*x)


def trace_test(v, hi):
    check(0 < hi <= Q(".16"))
    if hi < Q(".16"):
        for t in (hi, Q(".16")):
            check(2*t-(1+v*v)*t*t > delta0)


def concentration():
    for v, t, m in [("2.5",".16",".88"), ("2.28",".16",".70"),
                    ("2.23",".1532",".65"), ("2.21",".1448",".60")]:
        v, t, m = map(Q,(v,t,m))
        trace_test(v,t)
        d = 1-2*(c-v*v*t*t)/(1-t)**2
        check(d < 2*m*m/(1+m)**2)
    check(d < Q(".28"))
    for G in partitions:
        graphs["positive_pivots"](G,Q("4.202"))
    trace_test(Q("1.8"),Q(".108"))
    pre["compare"](Q(".60643"),Q("1.8"),Q(".108"),Q("4.202"),Q("6.86"))
    check((1-2*Q(".233")**2)/(1+Q("4.202")) > Q(".14"))
    check((1-Q(".28"))/2-Q(".233")**2 > Q(".5")**2/2)
    check(Q(".94")*Q(".06") > Q(".233")**2)


def omitted(lo, hi, v, r, depth=0, c=c, alpha=alpha, kap=Q(".88")):
    """Verify the omitted-square bound a-g < r^2 on a whole trace interval."""
    sig = Q(".42")
    check(0 < r < 1 and kap >= 0)
    cost = (1-c)*(1+kap*kap)-2*kap*(c+alpha)
    sq = v*v+sig*sig
    root = Q(1+isqrt((10**16*sq.numerator)//sq.denominator),10**8)
    check(root*root > sq)
    w = [Q(1), Q(1)]
    t = [lo,hi]
    lam = [1-lo,1-hi]
    lin = add(scale(r,mul(lam,w)),scale(r*kap,mul(lam,lam)),
              scale(r*sig-root,mul(t,w)))
    budget = add(scale(cost,mul(w,w)),scale(-2,mul(t,w)),
                 scale(1+v*v,mul(t,t)))
    diff = add(mul(lin,lin),scale(-1,mul(budget,mul(w,w))))
    if min(lin) > 0 and min(diff) > 0:
        return 1
    check(depth < 10)
    mid = (lo+hi)/2
    return (omitted(lo,mid,v,r,depth+1,c,alpha,kap)
            +omitted(mid,hi,v,r,depth+1,c,alpha,kap))


def adjacency(G):
    n = max(G)+1
    a = [[int(i != j and max(i,j) in G) for i in range(n)] for j in range(n)]
    order = sorted(range(n),key=lambda i:-sum(a[i]))
    return [[a[i][j] for j in order] for i in order]


def quadratic(G, v0, v, mode, hi, r, N, rho, tangent, J, mask):
    adj = adjacency(G)
    n = len(adj)
    check(1 <= N <= n and mode in ("B","L","H"))
    if mode == "L":
        check(Q("1.94") <= v0 and v <= Q("2.07"))
        A, B, F, T = map(Q, ("-.0305",".5905",".66",".1225"))
    else:
        A, B, F, T = map(Q, ("-.026",".515",".5",".0875"))
    B += T*(v*v-4)
    if rho == 0:
        rho = (1-hi)/hi
    z = 1-(1+rho)*hi
    check(rho > 0 and 0 <= z < Q(".60") and tangent > 0 and B > 0)
    K = v*v/rho+rho/2+(p*z*tangent-c)/(rho*hi*hi)
    K += max(0,T-1/rho)*(v*v-v0*v0)
    L = (p*z/tangent-z*z)/(rho*hi*hi)
    check(L >= 0 and 0 <= J <= rho-2*F)
    lo_s = Q(".94")
    mat = [[((rho-J)/2-F*int(i<N))*int(i==j)
            -(L+J)*adj[i][j]/2-B*(int(i>=N)+int(j>=N))/(2*lo_s)
            for j in range(n)] for i in range(n)]
    zero = [Q(0)]*(n-2)
    if mode == "H":
        m = Q(".34")
        choices = [([Q(1),m]+zero, m)]
    elif v0 in ratios:
        m = ratios[v0]
        choices = [([m,Q(1)]+zero,m), ([Q(1),Q(-1)]+zero,Q(0))]
    else:
        choices = [([Q(0)]*(n-1)+[Q(1)],Q(0))]
    check(0 <= mask < 2**len(choices))
    D, H = support(mat,[row for i,row in enumerate(choices) if mask & (1<<i)])
    check(B+H > 0)
    gaps = [B*s-Q(".2")+A*N-K+J*(Q(".5")-r*r)+D*s*s+H*s*(1-s)
            for s in (lo_s,Q(1))]
    check(min(gaps) > Q(".00001"))
    return min(gaps)


def verify():
    cubic()
    concentration()
    cells = []
    boxes = 0
    for row in (here/"rank-twelve-parameters.txt").read_text().splitlines():
        i, a, b, mode, u, w, r, n, rho, tangent, J, mask = row.split()
        i = int(i)
        v0, v = Q(int(a),1000), Q(int(b),1000)
        lo, hi, r, rho, tangent, J = [Q(int(x),100000) for x in (u,w,r,rho,tangent,J)]
        check(0 <= i < len(partitions) and Q("1.8") <= v0 < v <= Q("2.2"))
        check(0 <= lo < hi <= Q(".16"))
        boxes += omitted(lo,hi,v,r)
        quadratic(partitions[i],v0,v,mode,hi,r,int(n),rho,tangent,J,int(mask))
        cells.append((i,v0,v,mode,lo,hi))
    for i in range(len(partitions)):
        for branch in ("L","H"):
            applicable = [r for r in cells if r[0] == i and r[3] in ("B",branch)]
            ends = sorted({Q("1.8"),Q("2.2")}.union(
                x for r in applicable for x in r[1:3]))
            for a,b in zip(ends[:-1],ends[1:]):
                last = Q(0)
                for lo,hi in sorted(r[4:6] for r in applicable if r[1]<=a and b<=r[2]):
                    check(lo <= last)
                    last = max(last,hi)
                trace_test(b,last)
    print(f"OK: rank 12, {len(partitions)} graphs, {len(cells)} parameter rows, "
          f"{boxes} quartic intervals, all quadratic gaps > 1/100000")


if __name__ == "__main__":
    verify()
