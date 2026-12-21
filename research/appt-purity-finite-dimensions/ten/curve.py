"""Algebraic part of the one-parameter comparison. Python 3.10+, exact."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

class Case:
    def __init__(self,m,first,tail,winners,base,remove,cut,extra):
        self.m,self.first,self.tail = m,first,tail
        self.d = m*m
        self.r = m*(m-1)//2
        self.j = self.d-self.r
        self.winners = winners  # total dimension -> (rank, b in units of 1e-9)
        self.base,self.remove,self.cut,self.extra = base,remove,cut,extra
        ns = sorted(winners)
        check(ns==list(range(ns[0],ns[-1]+1,m)) and all(N%m==0 for N in ns))
        check(first*m<=ns[0]<=ns[-1]<tail*m)
        self.last_peak = ns[0]-m

    def totals(self):
        return range(self.m*self.first,self.m*self.tail,self.m)


def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def add(*polys):
    result = [0]*max(map(len,polys))
    for poly in polys:
        for j,x in enumerate(poly):
            result[j] += x
    return result


def scale(c, poly):
    return [c*x for x in poly]


def product(a,b):
    result = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return result


def deriv(a):
    return [i*x for i,x in enumerate(a) if i]


def value(a,b):
    u = 0
    for x in reversed(a):
        u = u*b+x
    return u


def positive(a, lo, hi, depth=32):
    """Strict positivity in (lo,hi), with endpoints allowed to vanish."""
    n = len(a)-1
    # Numerator after b=(lo+hi*s)/(1+s), clearing a common denominator.
    l,h,d = lo.numerator*hi.denominator, hi.numerator*lo.denominator, lo.denominator*hi.denominator
    c = [a[-1]]
    for j in range(n-1,-1,-1):
        c = add(product(c,[l,h]),[a[j]*d**(n-j)*comb(n-j,i) for i in range(n-j+1)])
    if min(c) >= 0 and max(c)>0:
        return
    mid = (lo+hi)/2
    check(depth>0 and c[0]>=0 and c[-1]>=0 and value(a,mid)>0, a,lo,hi)
    positive(a,lo,mid,depth-1)
    positive(a,mid,hi,depth-1)


def polys(case,N,k):
    M = case.m
    w = [2,3-M]
    top = add(scale(3,w), [0,0,-2*(M-2)])
    mid = product([1,1],w)
    mult = [(1,top),(k-1,mid),(N-k,w)]
    T = add(*(scale(c,x) for c,x in mult))
    Q = add(*(scale(c,product(x,x)) for c,x in mult))
    return T,Q


def curve_value(case,N,k,b):
    T,Q = polys(case,N,k)
    return value(Q,b)/value(T,b)**2


def peak(N):
    return F(N+8,(N+2)**2)


def bulk(case,N):
    M = case.m
    k = ((M-1)*N+M)//(2*M)
    return F((M-1)**2*N+4*M*k, ((M-1)*N+2*k)**2)


@lru_cache(None)
def lower(case,N):
    if N in case.winners:
        k,t = case.winners[N]
        return curve_value(case,N,k,F(t,10**9))
    return max(peak(N),bulk(case,N))


def upper(case,N):
    margin = F(1,10**15) if case.m>=15 else 0
    return max(F(N+9,(N+2)**2),lower(case,N)+margin)


def check_curves(case,N):
    M,R,J = case.m,case.r,case.j
    BMAX = F(2,M-1)
    L = lower(case,N)
    if N in case.winners:
        rank,t = case.winners[N]
        lo,hi = F(t-1000,10**9),F(t+1000,10**9)
        check(0 < lo < hi < BMAX and L>max(peak(N),bulk(case,N)), N)
    else:
        rank = None
        check((peak(N)>bulk(case,N)) if N<=case.last_peak else (bulk(case,N)>peak(N)),N)
    check(F(1,N)<L<=upper(case,N),N)
    for k in range(R,N-J+1):
        T,Q = polys(case,N,k)
        A = add(scale(L.numerator,product(T,T)), scale(-L.denominator,Q))
        if N in case.winners:
            check(value(A,F(0))>0 and value(A,BMAX)>0,N,k)
        elif N<=case.last_peak:
            check(value(A,F(0))==0 and value(A,BMAX)>0,N,k)
        else:
            check(value(A,F(0))>0 and (value(A,BMAX)==0)==(k==((M-1)*N+M)//(2*M)),N,k)
        if k != rank:
            positive(A,F(0),BMAX)
            continue
        positive(A,F(0),lo)
        positive(A,hi,BMAX)
        check(value(A,lo)>0 and value(A,hi)>0)
        H = add(product(deriv(Q),T),scale(-2,product(deriv(T),Q)))
        check(value(H,lo)>0 and value(H,hi)<0,N,k,H)
        positive(scale(-1,deriv(H)),lo,hi)
        U = upper(case,N)
        positive(add(scale(U.numerator,product(T,T)),scale(-U.denominator,Q)),lo,hi)
        print("N",N,"rank",k,"interval",lo,hi,"derivative numerator",H)
    return N-J-R+1
