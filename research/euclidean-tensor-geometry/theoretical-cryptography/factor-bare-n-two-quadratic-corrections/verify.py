"""Finite exact synthetic controls for the algebraic inequalities, no input."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def quad_controls(H, n, D, Gamma, x, y, cx, cy):
    m, M = min(x, y), x*y
    assert 2 <= x and 2 <= y and max(x, y) <= H*m and n % M == 0
    assert m > 128*H**8
    W = M*M*(Gamma * F(n, M**D) - 1)
    E = 4*H**3*m
    assert (M-10*H*H)**D <= Gamma*n <= (M+10*H*H)**D
    assert abs(W-cy*x*x-cx*y*y) <= E
    return M, m, W, E


def square_class(M, W, H, x, y, k, a, b):
    S = b*x+a*y
    T = max(0, W/k+2*a*b*M)
    d = 2*H**3
    assert max(0,S-d)**2 <= T <= (S+d)**2
    assert S*S-4*a*b*M == (b*x-a*y)**2


def mixed_sign(M, W, H, x, y, cx, cy):
    if cx < 0:
        x,y,cx,cy = y,x,cy,cx
    assert cx > 0 > cy and x > 2*H**3
    d = 2*H**3
    def eval_F(j):
        return cx*F(M*M,j*j)+cy*j*j
    assert eval_F(x-d) >= W >= eval_F(x+d)


def positive_sqrt_between(J, lo, hi):
    assert J >= 0 and hi >= 0 and J <= hi*hi
    assert lo <= 0 or lo*lo <= J


def noncritical(M, m, W, H, x, y, cx, cy):
    A, B = abs(cy), abs(cx)
    T = W if cx > 0 else -W
    d0 = A*x*x-B*y*y
    d = abs(d0)
    assert d >= F(m*m,H)
    J = T*T-4*A*B*M*M
    assert T > 0 and J > 0
    assert 4*abs(J-d*d) <= d*d
    de = 32*H**7*m
    positive_sqrt_between(J, d-de, d+de)
    e = 18*H**7*m
    lo,hi = 2*A*(x*x-e)-T, 2*A*(x*x+e)-T
    if d0 < 0:
        lo,hi = -hi,-lo
    positive_sqrt_between(J,lo,hi)


def raw_poly_block(x, D, c, d):
    assert D >= 4
    return x**D+c*x**(D-2)+d*x**(D-3)


sc = mc = nc = 0
X = 1 << 100
for D, d1, d2 in product((4,9,20), (-5,0,3), (-4,0,5)):
    for r1,r2 in ((1,1),(1,2),(3,2),(2,1)):
        x,y = r1*X+1, r2*X+19
        H = 7
        for k,a,b in ((-1,1,2),(1,2,1),(-3,1,1),(2,1,1)):
            cx,cy = k*a*a,k*b*b
            N = raw_poly_block(x,D,cx,d1)*raw_poly_block(y,D,cy,d2)
            M,m,W,E = quad_controls(H,N,D,F(1),x,y,cx,cy)
            square_class(M,W,H,x,y,k,a,b)
            sc += 1
        for cx,cy in ((1,-6),(-4,3)):
            N = raw_poly_block(x,D,cx,d1)*raw_poly_block(y,D,cy,d2)
            M,m,W,E = quad_controls(H,N,D,F(1),x,y,cx,cy)
            mixed_sign(M,W,H,x,y,cx,cy)
            mc += 1
        for cx,cy in ((2,3),(-2,-3),(5,1),(-1,-5)):
            m=min(x,y)
            if abs(abs(cy)*x*x-abs(cx)*y*y)*H < m*m:
                continue
            N = raw_poly_block(x,D,cx,d1)*raw_poly_block(y,D,cy,d2)
            M,m,W,E = quad_controls(H,N,D,F(1),x,y,cx,cy)
            noncritical(M,m,W,H,x,y,cx,cy)
            nc += 1

# Same-sign unequal square classes can approach the excluded critical locus.
y = 1 << 100
x = isqrt(2*y*y//3)
assert abs(3*x*x-2*y*y)*7 < x*x

# Orders and p-part divisibility; no external group or modulus.
def group_value(n,q,unitary,projective):
    tail = prod(q**j - ((-1)**j if unitary else 1) for j in range(2,n+1))
    t = n*(n-1)//2
    d = gcd(n,q + (1 if unitary else -1)) if projective else 1
    assert gcd(q,d) == 1 and tail % d == 0
    v = q**t*(tail//d)
    err = F(d*v,q**(n*n-1)) - (1-F(1,q*q))
    assert abs(err) <= F(4,q**3)
    return v,d


assert group_value(2,2,False,True)[0] == 6
assert group_value(2,3,True,True)[0] == 12
assert group_value(3,2,False,False)[0] == 168
assert group_value(3,2,True,False)[0] == 216
assert group_value(3,2,True,True)[0] == 72
gc=big=0
choices=((False,False),(False,True),(True,False),(True,True))
for n in (2,3,4,8,12,30):
    for x,y in ((2,3),(4,8),(5,7),(27,13),(101,8),(1<<128,3**81)):
        for fx,fy in product(choices, repeat=2):
            U,a = group_value(n,x,*fx)
            V,b = group_value(n,y,*fy)
            N = U*V
            assert 1<U<N and 1<V<N and N%U==N%V==0
            assert U%x==V%y==0
            D = n*n-1
            assert n*(n-1) <= N.bit_length()
            assert a*b <= n*n
            if min(x,y) > 128*32**8:
                M,m,W,E = quad_controls(32,N,D,F(a*b),x,y,-1,-1)
                square_class(M,W,32,x,y,-1,1,1)
                big+=1
            gc+=1
print("PASS: square classes / mixed signs / noncritical / order pairs / large order pairs =",sc,mc,nc,gc,big)
