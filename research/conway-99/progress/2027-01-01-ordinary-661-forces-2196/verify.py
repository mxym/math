"""Exact local lower bounds. No external tables or packages."""
from math import comb

if not __debug__:
    raise RuntimeError("run with assertions")


def up(n, d):
    return -((-n)//d)


def stars(e):
    # For e=7 retain the whole range e>=7.
    max_m = (0,0,0,0,1,0,3,6,8,11,15,18,22,23,23)
    for k in range(4, 15):
        for j in range(max(0, k-7), k//2+1):
            u = 14-k
            w0 = 7-k+j
            B = comb(u, 2)-w0
            for m in range(1, max_m[k]+1):
                if k == 11 and j == 5 and m > 17:
                    continue
                for s in range(5, min(5*m, comb(k, 2)-j-m, 84-2*m-B)+1):
                    if k == 12:
                        if j == 6 and s+4*m > 108:
                            continue
                        if m in (21, 22) and s < 2*m-8:
                            continue
                    P = max(5*m*i - comb(i+1, 2)*s for i in range(6))
                    if (k, m) == (13, 23):
                        if s < 37:
                            continue
                        assert s in (37, 38)
                        P = max(P, 130 if s == 37 else 121)

                    C = 19012*k + 292*P - 13133*m
                    U = 84-2*m-s
                    G = comb(k, 2)-j-m-s
                    cap = min(m, 12, k-int(w0 == 0))
                    for b in range(max(0, e-U), 1+(u if e == 7 else min(u, e))):
                        d = u-b
                        w = min(w0, d//2)
                        v = comb(d, 2)-w
                        z = min((84-m-s-12*b+comb(b, 2))//2,
                                (G+12*d)//2, G+2*v+12*w)
                        if z < 0:
                            continue
                        pi = min(m, U-B)
                        if e != 7:
                            pi = min(pi, e-b)
                        assert pi >= 0
                        yield m, P, C, 2*z-m+pi, 2*pi-b*cap


K0 = 2354099
correction = 392496
Kmax = 661*2399 + correction
assert Kmax == 1978235 and K0-Kmax == 375864
for e, t, r, target in ((5, 905, 0, -15745),
                         (6, 900, 100, -15275),
                         (7, 920, 435, -12405)):
    assert t >= 2*r >= 0
    q = min(C-t*B+r*J for m,P,C,B,J in stars(e))
    assert q == target < 0
    limit = K0 + up((99-e)*q, 4)
    assert limit > Kmax
    print('empty', e, 'or more' if e==7 else '', q, limit)

scale = 10**8
rates = (
    (0, 82595, 68581748, 0, 736455140, 752114046),
    (1, 82550, 60261803, 23177616, 0, 639567848),
    (0, 489724, 438083182, 0, 3675104898, 653685344),
    (1, 1101623, 1015439562, 390553678, 0, -9214570684),
)
result = []
for i,(e,a,t,r,h,target) in enumerate(rates):
    assert t >= 2*r >= 0 and min(a,h) >= 0 and (not e or not h)
    q = min(scale*(m if i < 2 else P-m) + a*C - t*B + r*J + h*(m == 1)
            for m,P,C,B,J in stars(e))
    assert q == target
    vals = [up((99-e)*q + 4*a*(K0-Kmax+964*n) - 2*h,
               scale*(16 if i < 2 else 4)) for n in range(3)]
    result.append(vals)
    print('D' if i<2 else 'X', e, q, vals)
assert result == [[124,124,124],[117,117,118],
                  [1985,1989,1994],[1884,1894,1905]]
for e in (0,1):
    D, X = result[e][0], result[2+e][0]
    print('empty', e, 'square pairs', 4*D+X,
          'heavy', X, '024', X+comb(26,2)-13)
print('PASS')
