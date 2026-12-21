"""Rational enclosures for the odd angular tests in SpectralWindow.md.

Run with python-flint 0.9.0. Arb is used only for upper endpoints, which
are rounded out to dyadic rationals. All mesh sums then use integers.
"""
from collections import defaultdict
from math import isqrt
from flint import arb, ctx, fmpq, fmpz_poly

ctx.prec = 240
D = 240
N = 12*D
LOW, HIGH = -8*D, 12*D
G = 1 << 64
M = 1 << 100
# M * G**3 and M * G**2 are perfect squares.

a,beta = fmpq(3,4),fmpq(4,3)


def norm(x):
    return (-arb.const_euler()*x).exp()/arb(x).gamma()


C = arb(945)/10000
assert ((arb(1)/5000)**fmpq(1,12) * norm(a) *
        (norm(beta)*359/2000).sqrt() * (arb(1000)/499)**fmpq(1,4)) < C
d = arb(1)/D
r = d.exp()


def upper(t, scale=G):
    return int((scale*t).upper().ceil().unique_fmpz())


def profile(kind):
    if kind == 2:
        points = [5,6,8,10,14,20,28,36,44,52,58,62,64]
        values = [71948,49512,37442,26552,15170,6620,1920,-365,
                  -2254,-4849,-8404,-13869]
    elif kind == 1:
        points = [4,5,6,8,10,14,20,28,36,44,52,58,62,64]
        values = [74075,55039,43115,32897,22760,12332,4957,
                  1225,-428,-1824,-4006,-7254,-12278]
    else:
        assert kind == 0
        points = [2,3,4,5,6,8,10,14,20,28,36,44,52,58,62,64]
        values = [89500,64379,51073,41874,31519,21952,13286,5809,
                  1679,111,-365,-818,-2018,-4580,-8981]
    v = [fmpq(t, 100000) for t in values]
    a = [fmpq(y-x,4) for x,y in zip(points,points[1:])]
    b = [fmpq(y*y-x*x,32) for x,y in zip(points,points[1:])]
    dot = lambda c: sum(x*y for x,y in zip(v,c))
    # Enforce F(16)=F'(16)=0 from F(0)=0, F'(0)=-1.
    u, w = 1-dot(a), -dot(b)
    det = a[0]*b[-1]-a[-1]*b[0]
    v[0] += (u*b[-1]-w*a[-1])/det
    v[-1] += (w*a[0]-u*b[0])/det
    assert dot(a) == 1 and dot(b) == 0
    assert all(sum(x*y for x,y in zip(v,a[:i])) >= 0 for i in range(len(a)+1))
    assert 2*sum(x*x*y for x,y in zip(v,a)) <= fmpq(121,100)  # ||F''||_2 <= 1.1
    assert 1+sum(abs(x)*y for x,y in zip(v,a)) <= 4
    jumps = [y-x for x,y in zip([0]+v, v+[0])]
    assert 2*sum(abs(x) for x in jumps) <= 6
    cos = defaultdict(fmpq)
    for x,u in zip(points,jumps):
        for y,w in zip(points,jumps):
            cos[abs(x-y)] += 2*u*w
            cos[x+y] += 2*u*w
    print("h =", fmpq(points[0],20000), "endpoint curvatures",v[0],v[-1],
          flush=True)
    return {i:arb(c) for i,c in cos.items() if c}


def primitive(x, cos):
    """Primitive of |Fhat(x)|^2/pi, vanishing at zero."""
    total = arb(0)
    for i, coeff in cos.items():
        t = x*i/4
        s,c = t.sin_cos()
        a = -c-t*t.si()
        for m in (4,6):
            a = (-c + t*(s-t*a)/(m-2))/(m-1)
        total += coeff*a
    return total/(x**5*arb.pi())


def masses(cos):
    # Fold all frequencies below the first bin into that bin.
    start = arb(0)
    masses = []
    for k in range(LOW,HIGH):
        if k < 4*D:
            end = primitive(((k+1)*d).exp(),cos)
            v = end-start
            start = end
        else:
            # Integrate the upper envelope 36/(pi xi^6).
            v = 36*(-5*k*d).exp()*(1-(-5*d).exp())/(5*arb.pi())
        assert v >= 0
        masses.append(upper(v,M))
    return masses


def multipliers():
    kernels, shifts = [], []
    for k in range(LOW-N,HIGH):
        z = 5*((k+1)*d).exp()
        h = abs(z.cos())*d+z*r*d**2/2
        e = ((z.ci()+min(d,h))*3/2).exp()
        t = z*(r-1)
        q = 2*(1-z.cos())+2*abs(z.sin())*t+t*t
        kernels.append(upper(e))
        shifts.append(min(4*G, upper(q), upper((z*r)**2)))
    # At k=LOW in the mass array the lower part was also included.
    # Ci is increasing there. Use Q <= (zr)^2 for all those shifts.
    for i in range(N+1):
        zmax = 5*((LOW-N+i+2)*d).exp()
        assert zmax < 1
        shifts[i] = max(shifts[i],upper(zmax**2))
    return kernels,shifts


def receipt(kind, kernels, shifts):
    mass = masses(profile(kind))
    m = len(mass)
    # All frequencies beyond exp(12) have mass below 36 exp(-60)/(5 pi).
    # Include the complete worst-case multiplier (5*4*4).
    tail = upper(80*36*arb(-60).exp()/(5*arb.pi()),M)
    qs = fmpz_poly(shifts)
    sums = [0,0,0]
    for i in range(N+1):
        # s in [s0,s1] on log mesh. Row N is the singleton s=5.
        s0 = 5*((i-N)*d).exp()
        s1 = s0*r if i<N else s0
        cost = upper(C * s0**fmpq(-17,12))
        rem = upper(arb(1)/500 + 20*(s1/5000)**fmpq(3,4))
        row = [x*(y+rem) for x,y in zip(mass,kernels[i:i+m])]
        if i==N:
            sums[0] = cost*(isqrt((sum(row)+tail*G)*G**2)+1)
            row = [x*G for x in row]
        else:
            row = [x*y for x,y in zip(row,shifts[i:i+m])]
        # Coefficient m-1+j is the dot product with shifts[j:j+m].
        prod = fmpz_poly(row[::-1])*qs
        roots = [isqrt(int(prod[m-1+j])+tail*G**3)+1
                 for j in range(min(i+1,N))]
        if i==N:
            sums[1] = cost*sum(roots)
        else:
            # Exactly half the log-square lies in x <= s on the diagonal.
            sums[2] += cost*(2*sum(roots)-roots[-1])
    den = G*isqrt(M*G**3)
    assert den**2 == M*G**5
    out = [fmpq(t,den*q) for t,q in zip(sums,[1,D,2*D**2])]
    b = 5*arb(-12).exp()
    p = arb(12)/7 + arb(12)/5
    small = C * arb(203)/100 * (
         arb(5)**fmpq(-17,12)*24*b + p*fmpq(11,10)*b**fmpq(7,12))
    out.append(fmpq(upper(small),G))
    print("Upper endpoints in millionths",
          [int((x*10**6).ceil()) for x in out], flush=True)
    v = int((sum(out)*10**6).ceil())
    print("total in millionths",v,flush=True)
    assert v <= (480377,545188,573685)[kind]


if __name__ == "__main__":
    k,q = multipliers()
    for kind in (2,1,0):
        receipt(kind,k,q)
