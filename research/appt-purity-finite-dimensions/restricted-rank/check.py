"""Rational certificates for the rank-restricted AS counterexamples."""
from fractions import Fraction as F
from math import isqrt


def check(ok,*data):
    if not ok:
        raise ArithmeticError(data)


SCALE = 10**12


def down(x):
    return F(x*SCALE//1,SCALE)


def up(x):
    return -down(-x)


def root(x):
    check(x>=0,x)
    return F(isqrt(x*SCALE**2//1)+1,SCALE)


def cube_bound(t,z):
    if 2*t*t<=z:
        return t*z
    r = max(0,z-t*t)
    return min(t*z,t**3+r*root(r))


def tangent(d,n,H,l):
    h = up(H/l**2)
    check(F(1,d)<=h<F(1,2),h)
    r = root(4+h)
    s = root(h-F(1,d))+root(h-F(1,n))
    a = 1+2*(2*h-F(1,d)-F(1,n))*r*r+8*h*h
    b = 2*r*s
    p = 1-2*h
    return up((b+root(b*b+4*p*a))/(2*p))


def verify(m,n,k,step,d0):
    d = m-2
    N,L = m*n,d*n
    D,b = F(d0,100000),F(step,10**6)
    a = 2-d*b*b/(1-b*D)
    check(0<D<1/b and 2<d<m<=n<4*m and 1<k<m*(m-1)//2 and 0<b<a<2)
    T = a+(k-1)*b
    S = a*a+(k-1)*b*b
    gain = (N+2*T+S)/(N+T)**2-F(N+8,(N+2)**2)
    check(gain>0,gain)
    C = b/(1-a/2)
    H = up((d-1)/(4*D**2+d-1))
    K = up((n-1)/(4*D**2+n-1))
    r0 = k-n+root(n*(n-d))
    # Use a separate upper estimate for 1/sqrt(1-d/n).
    p = root(F(n,n-d))
    r1 = k-2*n
    r2 = up(r0+p*(F(d-1,2)-D)/C)
    check(0<r1<r0<r2<F(L,2))
    u0 = F(d,2)
    A0 = r0*(1-r0/L)-u0
    A1 = r1*(1-F(r1,L))-F(n,2)
    A2 = r2*(1-r2/L)
    y0 = D+r0/L
    q = root((r0-u0)*F(d-1,2*d))
    B0 = q+r0/L
    e = F(d-1,4*d)/q
    check(0<A1<A0<A2 and 0<B0<y0)
    check(0<(1-2*r0/L-2*A0/(L*y0))*p<2*C*A0/y0-1)
    check(0<(e+(1-B0/y0)/L)*p<C*B0/y0-e)
    I = F(1,L)
    J = down(y0*y0/A0)
    z0 = I+J
    check(0<z0<1 and B0*B0/A0<1-I)
    w0 = up(I+y0*B0/A0)
    w1 = up(1-I-B0*B0/A0)
    g0 = down(y0/root(A0*A2))
    f = lambda r:r*(1-r*I)*(1-2*r*I)
    base = min(f(r1),f(r2))-(2-3*r1*I)*F(n,2)
    check(base>0)
    correction = up(H**2+K**2+I**2-g0**3*base)

    def exclude(lo,hi):
        E = hi-z0
        g = root(hi/A1)
        c = (1+g*r2)*I
        need = down((3*lo-1)/2-correction-3*hi*I
                    -F(3,2)*g*g*root(n*E/2)-3*c*E-E*root(E))
        cap = w0+root(w1*E)
        if need>cube_bound(cap,hi):
            return True
        if need<=0:
            return False
        low = F(0)
        high = cap
        for _ in range(15):
            z = (low+high)/2
            if cube_bound(z,hi)<need:
                low = z
            else:
                high = z
        low = down(low)
        if low**2<=2*H:
            return False
        M = tangent(d,n,H,low)
        return max(x*x+M*M*(1-x)**2 for x in (low,cap))<lo

    stack = [(z0,F(1))]
    leaves = 0
    while stack:
        lo,hi = stack.pop()
        if exclude(lo,hi):
            leaves += 1
            continue
        check(hi-lo>F(1,10**8),lo,hi,m,n,k,step,d0)
        mid = (lo+hi)/2
        stack.extend(((lo,mid),(mid,hi)))
    print(m,n,k,step,d0,leaves,int(10**9*N*N*gain),flush=True)
    return leaves


# m, n, rank, 10^6 b, 10^5 D
CASES = (
    (36,48,528,25650,1560205),
    (37,48,532,25000,1584548),
    (38,48,560,24350,1640816),
    (39,48,564,23750,1665542),
    (40,47,580,24100,1633375),
    (40,48,568,23200,1688842),
    (41,47,584,23550,1656473),
    (41,48,596,22650,1746445),
    (42,47,600,23000,1695195),
    (42,48,596,22150,1764195),
    (43,47,600,22500,1711285),
    (43,48,612,21650,1804886),
    (44,47,624,22000,1761780),
    (44,48,628,21150,1845545),
    (44,49,644,20400,1948328),
    (45,46,644,22350,1726171),
    (45,47,632,21500,1789225),
    (45,48,664,20700,1913062),
    (45,49,660,19950,1990625),
    (46,46,648,21900,1747950),
    (46,47,656,21050,1839325),
    (46,48,660,20250,1926778),
    (46,49,676,19550,2032901),
    (47,47,664,20650,1867018),
    (47,48,676,19850,1967362),
    (47,49,660,19150,2025624),
    (48,48,692,19450,2007919),
    (48,49,648,18850,2016273),
    (49,49,652,18550,2034927),
)


if __name__ == "__main__":
    print("m n k 10^6*b 10^5*D boxes floor(10^9*N^2*gain)")
    total = sum(verify(*case) for case in CASES)
    print("PASS",len(CASES),"systems",total,"boxes")
