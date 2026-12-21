"""Exact local estimate for the remaining three-knot vertices."""
from fractions import Fraction as F
from functools import lru_cache
from curve import check, lower, upper


def phi(M,b):
    return 2-b-2*(M-2)*b*b/(2-(M-3)*b)


def slope(M,b):
    return 2*b/(2-(M-3)*b)


@lru_cache(None)
def charges(case,t):
    """Ordered weights on the anomalous entries, summed over prefixes."""
    check(0 < t <= 1)
    M,R,J = case.m,case.r,case.j
    p = 2*(M-2)
    wp = tuple(min(i,p)*t+max(i-p,0)*t*t for i in range(1,R-1))
    wm = tuple(min(i,3)+min(max(i-3,0),p)*t+max(i-p-3,0)*t*t for i in range(1,J))
    return wp,wm


@lru_cache(None)
def tests(case,N,k,a,c):
    M = case.m
    l = lower(case,N)*(N+k*c+a)
    e,g = 1+c-l,l-1
    A = a+e
    check(A>0)
    lines = []
    for i in range(1,41):
        t = F(i,40)
        wp,wm = charges(case,t)
        cost = A-max(0,e*len(wp)/wp[-1],g*len(wm)/wm[-1])
        if cost <= 0:
            continue
        base = e*k-g*(N-k)+a+A*(2+(M-2)*t*t)
        lin = e*k+a-A*(1+2*(M-2)*t+F((M-2)*(M-3),2)*t*t)
        lines.append((base/cost,lin/cost))
    check(lines)
    return lines


def local_check(case,r,N,k):
    M,R,D = case.m,case.r,case.d
    BMAX = F(2,M-1)
    check(len(r)==3 and tuple(i for i,w in r)==(1,R,D),r)
    a,c = F(r[0][1],r[-1][1]),F(r[1][1],r[-1][1])
    lines = tests(case,N,k,a,c)
    L,U = lower(case,N),upper(case,N)

    def recurse(lo,hi,depth):
        bound = min(v+max(w*lo,w*hi) for v,w in lines)
        if bound < 0:
            return (1,0)
        if lo>0:
            wp,wm = charges(case,slope(M,lo))
            low = L*(N+k*lo+phi(M,hi))
            high = U*(N+k*hi+phi(M,lo))
            dp = 2*(1+hi-low)
            dm = 2*(high-1)
            gain = 2*(1+lo+phi(M,hi)-high)-bound
            if gain > 0 and min(dp,dm)>=0 and all((coef*W+bound)*j < gain*W*W
                                for coef,ws in ((dp,wp),(dm,wm))
                                for j,W in enumerate(ws,1)):
                return (0,1)
        check(depth,r,N,k,lo,hi,bound)
        mid = (lo+hi)/2
        u,v = recurse(lo,mid,depth-1)
        w,z = recurse(mid,hi,depth-1)
        return u+w,v+z
    return recurse(F(0),BMAX,15)
