"""Rational comparisons for the two eigenmodes in Schmidt coordinates."""
from fractions import Fraction as Q
from math import isqrt


def check(ok, info=None):
    if not ok:
        raise ArithmeticError(info)


def down(x):
    return Q(isqrt(x.numerator*10**16//x.denominator), 10**8)


def up(x):
    return down(x)+Q(1,10**8)


def rows(b,M,s,coeff):
    n = 16
    C = up(M)
    total = 0
    for j in range(n):
        x = Q(j,n)
        a = s+(1-s)*(coeff[0]+x*(coeff[1]+x*coeff[2]))/10000
        d = s-(j+1)*b/2
        p = j*b*b/(4*d)
        e = b+p
        q2 = s*(s+(j-1)*b)*j*b*b/(4*d*d)
        check(0 < e < s < a < 1 and n*b < s)
        z, R = down(1-s/a), down(1-e/a)
        w = (1-z)/(1+z)
        check(1+C/a < ((1+w)/(1-w))**2)
        check(0 < R*(R+z)**2/(1+R)**2 < Q(2,5))
        gap = 1-a-p-q2/(1-s)-(1+2*w)*e*C/(4*a)
        total += gap*a*R*(R+z)**2/(1+w*C/(4*a))
    c = (n+1)*b/2
    v = c/s
    A = Q(1,2)+v/3+v*v/4+v**3/(5*(1-v))
    B = s/(s-c)
    U = Q(423,1000)
    x0 = (1-U)*(1-c)
    check(2*U*U < M-2*x0 and U*U*(M-2*x0-U*U) < x0*x0)
    cost = A*(M-U*U)+max(0,B-2*A)*M/4
    check(total-cost > Q(5,1000), (total-cost,))
    print("OK: 16 rows, strict gap > 0.005")


def weight(b,M,s,G,m):
    # Minimize the required downward shift among this family by bisection.
    lo, hi = Q(0),Q(1)
    def params(t):
        a = (2*m+1)*t**(2*m)
        D = 2*m*t**(2*m+1)
        return a,D
    def works(t):
        a,D = params(t)
        return (G+b/2)*((G*(G+b/2))**m-a) <= D
    for _ in range(20):
        x = (lo+hi)/2
        if works(x):
            hi = x
        else:
            lo = x
    check(works(hi))
    a,D = params(hi)
    L = (s-b/2)*((s*(s-b/2))**m-a)
    if L <= 0 or a < (b*b/16)**m:
        return Q(1),Q(1)
    return tuple(upward((j*b/2*((M/2)**m+a)+D)/(L+D)) for j in (1,2))


def upward(x):
    return Q(1+x.numerator*10**7//x.denominator,10**7)


def hyperplane(H,U):
    check(0 < H < Q(1,2) and 0 < U < 1)
    c = 1/(1-U/2)
    ans = []
    for j in range(12,25,2):
        p = Q(j,100)
        d = Q(4,3)*U*c**3/p
        A = 2*U*c*c+p-d
        B = U*U*c+d
        v = -B/(2*A) if 2*A+B < 0 else Q(1)
        ans.append((1+v*(B+A*v))/(1-2*H))
    return c,up(min(ans))


def verify(b,M,s,coeff):
    rows(b,M,s,coeff)
    check(0 < M/2-(s-b)**2 < Q(63,100)**2)
    parts = [(Q(0),Q(63,100),0)]
    boxes = depth = 0
    while parts:
        l,G,k = parts.pop()
        values = [weight(b,M,s,G,m) for m in (1,2,3)]
        H = min(h for h,u in values)
        U = min(u for h,u in values)
        c,Y = hyperplane(H,U)
        a = max(0,l-Q(17,100))
        rad = M-2*s*(s-b)-4*l*a+2*a*a
        check(Y < 2 and M-2*s*(s-b) < (2*s-b)**2)
        if rad >= 0:
            R = up(rad)
            y = min(Y,R/(1-s))
            gap = (1+s)/2-(b+a/2)*c-y*(R-(1-s)*y/2)
            if gap <= 0:
                check(k < 20,(l,G,H,U,Y,gap))
                mid = (l+G)/2
                parts.extend([(l,mid,k+1),(mid,G,k+1)])
                continue
        boxes += 1
        depth = max(depth,k)
    print("OK: b <=", b, "M =", M, "terminal intervals", boxes, "depth", depth)


if __name__ == "__main__":
    verify(Q(1,32),Q(2),Q(".821"),(1893,-363,-977))
    verify(Q(1,31),Q("1.985"),Q(".8165"),(1925,-350,-1083))
    for r in (61,62):
        check(2-Q(r,(r+2)**2) < Q("1.985"))
    print("OK: last two multiplicity comparisons")
