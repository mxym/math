"""Algebraic part of the one-parameter comparison. Python 3.10+, exact."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

# N -> (rank, rational point in units of 1e-9).
WINNERS = {380:(148,136232963), 390:(154,142406682), 400:(161,148460084)}
M = 10
D = M*M
R = M*(M-1)//2
J = D-R
BMAX = F(2,M-1)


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


def polys(N,k):
    w = [2,3-M]
    top = add(scale(3,w), [0,0,-2*(M-2)])
    mid = product([1,1],w)
    mult = [(1,top),(k-1,mid),(N-k,w)]
    T = add(*(scale(c,x) for c,x in mult))
    Q = add(*(scale(c,product(x,x)) for c,x in mult))
    return T,Q


def curve_value(N,k,b):
    T,Q = polys(N,k)
    return value(Q,b)/value(T,b)**2


def peak(N):
    return F(N+8,(N+2)**2)


def bulk(N):
    k = ((M-1)*N+M)//(2*M)
    return F((M-1)**2*N+4*M*k, ((M-1)*N+2*k)**2)


@lru_cache(None)
def lower(N):
    if N in WINNERS:
        k,t = WINNERS[N]
        return curve_value(N,k,F(t,10**9))
    return max(peak(N),bulk(N))


def upper(N):
    return max(F(N+9,(N+2)**2),lower(N))


def check_curves(N):
    L = lower(N)
    if N in WINNERS:
        rank,t = WINNERS[N]
        lo,hi = F(t-1000,10**9),F(t+1000,10**9)
        check(0 < lo < hi < BMAX and L>max(peak(N),bulk(N)), N)
    else:
        rank = None
        check((peak(N)>bulk(N)) if N<=370 else (bulk(N)>peak(N)),N)
    check(F(1,N)<L<=upper(N),N)
    for k in range(R,N-J+1):
        T,Q = polys(N,k)
        A = add(scale(L.numerator,product(T,T)), scale(-L.denominator,Q))
        if N in WINNERS:
            check(value(A,F(0))>0 and value(A,BMAX)>0,N,k)
        elif N<=370:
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
        U = upper(N)
        positive(add(scale(U.numerator,product(T,T)),scale(-U.denominator,Q)),lo,hi)
        print("N",N,"rank",k,"interval",lo,hi,"derivative numerator",H)
    return N-J-R+1


if __name__ == "__main__":
    print("Rank intervals checked",sum(check_curves(N) for N in range(320,520,10)))
