"""Pair inequalities and extraction for ranks 4, 7 and 8, Python 3.10+."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("hyperplane-uniform-check.py")))
check, Poly, certify = (base[k] for k in ("check","Poly","certify"))
x = Poly({(1,0):1})


def constants(k):
    if k == "4b":
        return tuple(map(Q,(".85",".345",".3136",".281",".176"))), [
            (".365","0","0","0"),(".395","0",".07",".65"),
            (".42",".1",".10",".66"),(".444",".23",".1",".67")]
    if k == 4:
        return tuple(map(Q,(".8",".375",".294",".272",".253"))), [
            (".397","0","0","0"),(".43","0",".07",".60"),(".46",".19",".08",".624")]
    return tuple(map(Q,(".85",".30",".34",".221",".189"))), [
        (".36","0","0","0"),(".39","0",".06",".62"),(".424",".2",".10",".648")]


def nonnegative(poly,lo,hi=Q(1),depth=0):
    a,b = lo.numerator,lo.denominator
    c,d = hi.numerator,hi.denominator
    if certify(poly,(a*d,b*c,b*d))[2] >= 0:
        return 1
    check(depth<12)
    mid = (lo+hi)/2
    return nonnegative(poly,lo,mid,depth+1)+nonnegative(poly,mid,hi,depth+1)


def pairs(k):
    (g,tau,c0,a0,d0),rows = constants(k)
    h0 = Q(rows[0][0])
    points = []
    lo = Q(0)
    for upper,mul,r,st in rows:
        h,mul,r,st = map(Q,(upper,mul,r,st))
        check(lo < h < Q(".5") and min(mul,r,st) >= 0)
        if st > 0:
            check(st**2 < Q(".5"))
            check(lo**2*(1-st**4)+2*lo*(1-lo)*(1-2*st**2) > d0)
        for a in (lo,h):
            if a == 0:
                check(mul == r == 0)
            else:
                points.append((a,mul,r,st))
        lo = h
    boxes = 0
    for h,mul,r,st in points:
        y = h/(1-h)
        f = (y*(g*(1-x*x*x)+((2-g)*h-tau)*(1-x*x*x*x))
             +mul*(1-4*c0*y)-(1+y)*(2*r*(h*x*x-a0)-r*r))
        d = 2*tau+g*h+mul
        o = min(d,2*h+Q(3,8)*g*y)
        b = (d+o)/2
        boxes += nonnegative((d+g*h0)*(1-x*x*x*x)-2*f,st)
        boxes += nonnegative(b-f,st)
        boxes += nonnegative(d*o*(1-x*x*x*x)-(2*b-f)*f,st)
        for k1,m1,_,_ in points:
            check(2*tau+g*(h+k1)+mul+m1 <= 2*(h+k1)+Q(3,8)*g*(y+k1/(1-k1)))
    return boxes


def root(x):
    return Q(isqrt(10**12*x.numerator//x.denominator)+1,10**6)


def cubic(k):
    (g,tau,c0,a0,d0),rows = constants(k)
    h = Q(rows[-1][0])
    if k == "4b":
        c, a, z = Q(".3136"),Q(".28"),Q(".864")
    else:
        r,s,l,z = {4:(3,1,"2.1700864",".76"),7:(4,1,"3.0861301",".861"),
                   8:(4,2,"3.3234042",".857")}[k]
        l,z = Q(l),Q(z)
        check(r*(r-1)//2+s == k and r-1 < l < r and (l*l+l-s)*(l-r+1)<s*s)
        c, a = l*l/(4*k),l/(2*k)
    delta = 1-c-(c+a)**2/(1-c)
    D = 1-2*c-a
    check(c >= c0 and 0<a<=a0 and delta<d0 and h*(1+4*c)>1)
    check(2*D >= delta and (1-c-delta) >= h*h)
    check((1-c)*(1+g*g)-2*g*(a+c) <= Q(4,9)*(1-c))
    check(g-2*a < g*h*Q(5,4))
    steps = 128 if k == "4b" else 32
    for i in range(steps):
        lo,hi = delta*i/steps,delta*(i+1)/steps
        beta = min(root(1-c-lo), h+root(2*D-lo))/2
        S = 1-c-(lo+hi)/2
        E = S-2*g*(a+c)+g*g*(1-c)
        ratio = root(S/E)
        for d in (lo,hi):
            S = 1-c-d
            E = S-2*g*(a+c)+g*g*(1-c)
            check(0 <= E <= Q(4,9)*S)
            B = g*a-a*a-(1+g)*c*a+tau*d+beta*(S-g*(a+c)+(ratio*E+S/ratio)/2)
            U = 1-Q(3,2)*d-B
            check(U>z**3 and 2*U**2 > (1-d)**3)
            check(1-d-z*z >= 0 and (U-z**3)**2 > (1-d-z*z)**3)
    return c,a,delta,z


if __name__ == "__main__":
    for k in (4,7,8,"4b"):
        n = pairs(k)
        _,_,_,z = cubic(k)
        print(f"OK: rank {k}, {n} polynomial intervals, {128 if k == '4b' else 32} cubic intervals, lambda > {z}")
