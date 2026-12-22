"""Rational verification of the two-coordinate comparison and row costs."""
from fractions import Fraction as Q
from math import isqrt

# signed, 1/b, 100 M, 1000 s, n, polynomial coefficients (constant first)
ROWS = [
    (0, 55,   202, 889,  27, 1285, -492, -618),
    (0, 60,   204, 897,  29, 1207, -511, -542),
    (0, 80,   212, 918,  37,  998, -497, -404),
    (0, 120,  220, 940,  52,  770, -485, -232),
    (0, 200,  228, 960,  78,  539, -428,  -93),
    (0, 1200, 240, 989, 334,  166, -214,   55),
    (1, 100,  204, 891,  24, 1329, -548, -628),
    (1, 130,  210, 911,  30, 1131, -566, -457),
    (1, 200,  220, 936,  44,  859, -555, -268),
    (1, 400,  230, 962,  78,  546, -480,  -62),
    (1, 1200, 238, 983, 187,  262, -314,   51),
]


def check(cond, info=None):
    if not cond:
        raise ArithmeticError(info)


def lower(x):
    return Q(isqrt(x.numerator*10**16//x.denominator), 10**8)


def upper(x):
    return lower(x) + Q(1,10**8)


def row_test(row):
    signed, den, num, level, n, u0, u1, u2 = row
    b, M, s = Q(1,den), Q(num,100), Q(level,1000)
    C, lo = upper(M), -signed*b
    r, t = (b-lo)/2, (b+lo)/2
    total = Q(0)
    check(0 < s < 1 and s-t > (2*n-1)*r)
    for j in range(n):
        x = Q(j,n)
        a = s+(1-s)*max(10, u0+x*(u1+x*u2))/10000
        d = s-t-j*r
        p = j*r*r/d
        e = b+p
        q2 = (s-lo)*(s-t+(2*j-1)*r)*j*r*r/(d*d)
        check(0 < e < s < a < 1)
        z, R = lower(1-s/a), lower(1-e/a)
        w = (1-z)/(1+z)
        check(1+C/a < ((1+w)/(1-w))**2)
        check(0 < R*(R+z)**2/(1+R)**2 < Q(2,5))
        amount = 1-a-p-q2/(1-s)-(1+2*w)*e*C/(4*a)
        total += amount*a*R*(R+z)**2/(1+w*C/(4*a))
    c = t+n*r
    v = (n-1)*r/(s-b)
    check(0 < v < 1 and c < s)
    g = Q(1,2)+v/3+v*v/(4*(1-v))
    p = (n-1)*r*r/(s-c)
    A = (s-lo+2*b+p)*(s-lo)*g/(s-b)**2
    B = (s-lo)/(s-c)
    U = Q(42,100)
    x0 = (1-U)*(1-c)
    check(2*U*U < M-2*x0 and U*U*(M-2*x0-U*U) < x0*x0)
    cost = A*(M-U*U)+max(0,B-2*A)*M/4
    check(A > Q(2,5) and total > cost, (row, total-cost))
    return b, b+r, s, M


def norm_bound(h, k, q):
    # Maximize a quadratic on [0,1] after bounding the square root.
    c = 1/(1-q)
    p = Q(22,100)
    d = Q(4,3)*(h+k)*c**3/p
    A = 2*(h+k)*c*c+p-d
    B = 4*h*k*c+d
    v = -B/(2*A) if 2*A+B < 0 else Q(1)
    return min(Q(5,2),upper((1+v*(B+A*v))/(1-2*h)))


def verify(params):
    b, d, s, M = params
    a = s-d
    H = Q(41,100)
    check(a > 0 and M < 4*a*a*H/(1-H))
    rad = M-2*s*(s-b)
    check(0 < rad < Q(3,4)**2 and 2*s-b > Q(17,10))
    boxes = depth = 0
    work = [(Q(0), H, Q(0), H, 0)]
    while work:
        l, h, j, k, n = work.pop()
        depth = max(depth,n)
        boxes += 1
        if j > h or l+j > H:
            continue
        low = max(l,j)+j
        if low > H:
            continue
        tau = low/(1-low)
        R = rad-2*a*tau*(a*tau+b)
        if R < 0:
            continue
        hh, kk = min(h,H-j), min(h,k,H-max(l,j))
        q = min(H/2,upper(hh*kk))
        Y = norm_bound(hh,kk,q)
        # Maximize sqrt(R)*y - (1-s)*y^2/2 on [0,Y].
        u = upper(R)
        y = min(Y,u/(1-s)) if s < 1 else Y
        if (1+s)/2 > (b+a*q)/(1-q)+y*(u-(1-s)*y/2):
            continue
        check(n < 32,(params,l,h,j,k))
        boxes -= 1
        if h-l >= k-j:
            mid = (l+h)/2
            work.extend([(l,mid,j,k,n+1),(mid,h,j,k,n+1)])
        else:
            mid = (j+k)/2
            work.extend([(l,h,j,mid,n+1),(l,h,mid,k,n+1)])
    return boxes, depth


if __name__ == "__main__":
    for row in ROWS:
        case = row_test(row)
        count, depth = verify(case)
        print("OK:", "signed" if row[0] else "positive", "1/"+str(row[1]),
              row[4], "rows,", count, "terminal boxes, depth", depth)
    count, depth = verify((Q(0),Q(0),Q(1),Q("2.44")))
    print("OK: normalized residual,", count, "terminal boxes, depth", depth)
