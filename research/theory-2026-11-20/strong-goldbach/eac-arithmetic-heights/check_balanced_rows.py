"""Rational bounds for the alternating divisor marker at a polynomial floor."""
from fractions import Fraction as Q
from math import comb, factorial

grid = 10**13
cells = 2048


def down(q):
    return q.numerator*grid//q.denominator


def loglo(r):
    # After reduction to [1,2], each term rounds down, tail < 1/grid.
    if r>2:
        return loglo(Q(2))+loglo(r/2)
    assert 1 <= r <= 2
    t = (r-1)/(r+1)
    a,b = t.numerator,t.denominator
    assert 2*grid*9 < 27*8*3**27
    return Q(sum(2*grid*a**k//(k*b**k) for k in range(1,27,2)),grid)


def three(a):
    h,t = Q(1,2),Q(1,3)
    total = 0
    for l,r in ((a,Q(1,4)),(Q(1,4),t)):
        w = (r-l)/cells
        for i in range(cells):
            x = l + (i+Q(1,2))*w
            u = 1/(1-2*x) if x<Q(1,4) else (1-2*x)/x
            y = 2*(loglo(u)+Q(14,grid))/(x*(1-x))
            total -= down(-y*w)
        total += 1+down(5000*(r-l)*w*w/24)
    return Q(total,grid)


def mass(a):
    # Expand the nonnegative truncated geometric polynomial, then use
    # Dirichlet integrals. No real-power evaluations are needed.
    w = 1-5*a
    r = w/(w+a)
    m = 36
    x,y = r.numerator,r.denominator
    p = [(-1)**j*factorial(j)*sum(comb(i,j)*x**i*y**(m-i)
                                 for i in range(j,m+1)) for j in range(m+1)]
    v = [1]
    for _ in range(5):
        u = [0]*(len(v)+m)
        for i,b in enumerate(v):
            for j,c in enumerate(p):
                u[i+j] += b*c
        v = u
    h = sum(Q(b,factorial(i+4)) for i,b in enumerate(v))
    return w**4*h/(factorial(5)*((a+w)*y**m*(1-r**(m+1)))**5)


def pairs(a):
    step = (Q(1,2)-3*a)/cells
    tot = 0
    for i in range(cells):
        l = Q(1,2)+i*step
        r = l+step
        row = Q(27,12)*loglo((l-a)/a)*(1-r-3*a)**2/(r*(1-l)**3)
        tot += down(row*step)
    return Q(tot,grid)


def stars(a):
    b = Q(1,2)-a
    # Height and base of the two linear pieces of the residual length.
    h = 1-b-4*a
    return Q(5,720)*(1-4*a-Q(1,3))*h**3/4 * (3/a**4)


def check(a):
    C,U,J,K = three(a),mass(a),pairs(a),stars(a)
    assert a >= Q(1499,10000)
    cap = Q(3446,1000)
    h = C+(cap-1)*(6*U-2*J)+2*cap*K
    print(a, "rational enclosures in units of 10^-9")
    print("C upper, mass upper, pair lower, star upper, cost upper")
    print(*[-down(-q)//10000+1 for q in (C,U)],down(J)//10000,
          *[-down(-q)//10000+1 for q in (K,h)])
    h4 = C+3*(6*U-2*J)+8*K
    print("cost at cap 4, upper", -down(-h4)//10000+1)
    assert sum(Q(2**k,factorial(k)*factorial(k-2))/a**k
               for k in range(2,7)) < 2100
    return h,h4


if __name__ == "__main__":
    assert check(Q(1499,10000))[0] < Q(999893,10**6)
    assert check(Q(3,20))[0] < Q(998876,10**6)
    assert check(Q(152,1000))[1] < Q(991088,10**6)
    assert check(Q(31,200))[0] < Q(950551,10**6)
