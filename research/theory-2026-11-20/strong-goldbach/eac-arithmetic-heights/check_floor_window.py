"""Rational enclosures for the odd angular tests in FloorWindow.md.

Run with python-flint 0.9.0. Arb is used only for upper endpoints, which
are rounded out to dyadic rationals. All mesh sums then use integers.
"""
from collections import defaultdict
from math import isqrt
from flint import arb, ctx, fmpq, fmpz_poly

ctx.prec = 240
D = 240
N = 16*D
LOW, HIGH = -10*D, 12*D
G = 1 << 64
M = 1 << 100
# M * G**3 and M * G**2 are perfect squares.

a,beta = fmpq(3,4),fmpq(4,3)


def norm(x):
    return (-arb.const_euler()*x).exp()/arb(x).gamma()


def constant(v):
    return (arb(1)/5000)**fmpq(1,12)*norm(a)*(norm(beta)*v/2000).sqrt()*(
        arb(2500)/1241)**fmpq(1,4)


C = constant(400)
d = arb(1)/D
r = d.exp()


def upper(t, scale=G):
    return int((scale*t).upper().ceil().unique_fmpz())


def profile(kind):
    points, values = {
        5: ([5,8,9,10,11,12,14,16,18,20,24,28,33,38,44,50,58,68,80,94,110,128,148,168,188,192],
            [315457,237655,221402,203929,188985,168474,145173,126002,110182,90116,69362,52423,38674,27952,19684,13135,7576,3569,1061,-291,-993,-1693,-3638,-12874,-32286]),
        8: ([8,9,10,11,12,14,16,18,20,24,28,33,38,44,50,58,68,80,94,110,128,148,168,188,192],
            [325497,252210,227932,210025,188487,165748,147656,132815,113135,91860,73350,57303,43904,32849,23446,14940,8266,3630,711,-1134,-2952,-6569,-17651,-38329]),
        4: ([4,8,9,10,11,12,14,16,18,20,24,28,33,38,44,50,58,68,80,94,110,128,148,168,188,192],
            [322312,229954,214615,196508,180826,159227,134888,115115,99071,79276,59389,43704,31373,22056,15090,9743,5310,2236,404,-497,-903,-1306,-2659,-11032,-30010]),
        10: ([10,11,12,14,16,18,20,24,28,33,38,44,50,58,68,80,94,110,128,148,168,188,192],
            [304429,237570,206826,179288,159791,144477,124627,103202,84262,67476,53054,40795,30015,19936,11689,5668,1627,-1112,-3778,-8399,-20454,-42089]),
    }[kind]
    v = [fmpq(t, 1000000) for t in values]
    a = [fmpq(y-x,4) for x,y in zip(points,points[1:])]
    b = [fmpq(y*y-x*x,32) for x,y in zip(points,points[1:])]
    dot = lambda c: sum(x*y for x,y in zip(v,c))
    # Enforce F(48)=F'(48)=0 from F(0)=0, F'(0)=-1.
    u, w = 1-dot(a), -dot(b)
    det = a[0]*b[-1]-a[-1]*b[0]
    v[0] += (u*b[-1]-w*a[-1])/det
    v[-1] += (w*a[0]-u*b[0])/det
    assert dot(a) == 1 and dot(b) == 0
    assert all(sum(x*y for x,y in zip(v,a[:i])) >= 0 for i in range(len(a)+1))
    assert 2*sum(x*x*y for x,y in zip(v,a)) <= fmpq(121,100)  # ||F''||_2 <= 1.1
    assert 1+sum(abs(x)*y for x,y in zip(v,a)) <= 4
    jumps = [y-x for x,y in zip([0]+v, v+[0])]
    assert 2*sum(abs(x) for x in jumps) <= fmpq(3,2)
    cos = defaultdict(fmpq)
    for x,u in zip(points,jumps):
        for y,w in zip(points,jumps):
            cos[abs(x-y)] += 2*u*w
            cos[x+y] += 2*u*w
    print("h =", fmpq(points[0],20000), "endpoint curvatures",v[0],v[-1],
          flush=True)
    return {i:arb(c) for i,c in cos.items() if c}


def integrals(x, cos):
    """Primitives of |Fhat|^2/pi and xi |Fhat|^2/pi."""
    i5,i6 = arb(0),arb(0)
    for i, coeff in cos.items():
        t = x*i/4
        s,c = t.sin_cos()
        a = -c-t*t.si()
        b = (-c+t*(s-t*(t.ci() if i else 0)))/2
        for m in (4,6):
            a = (-c+t*(s-t*a)/(m-2))/(m-1)
        b = (-c+t*(s-t*b)/3)/4
        i5 += coeff*b
        i6 += coeff*a
    return i6/(x**5*arb.pi()), i5/(x**4*arb.pi())


def masses(cos):
    # Split each bin between endpoint nodes, preserving the first moment.
    left = (LOW*d).exp()
    a,b = integrals(left,cos)
    node,cell = [upper(a,M)],[]
    folded = node[0]
    for k in range(LOW,HIGH):
        right = ((k+1)*d).exp()
        node.append(0)
        if k < 6*D:
            p,q = integrals(right,cos)
            v = p-a
            y = (q-b-left*v)/(right-left)
            x = v-y
            a,b = p,q
            assert x>=0 and y>=0
        else:
            v = fmpq(9,4)*(-5*k*d).exp()*(1-(-5*d).exp())/(5*arb.pi())
            x,y = v,v
        node[-2] += upper(x,M)
        node[-1] += upper(y,M)
        cell.append(upper(v,M))
        left = right
    cell[0] += folded
    return node,cell


def factors():
    A,K,U,E = [],[],[],[]
    for j in range(LOW-N,HIGH+1):
        z = 18*((j+arb(1)/2)*d).exp()
        w = z*r*r
        A.append(upper(2*(1-z.cos())))
        K.append(upper((z.ci()*3/2).exp()))
        U.append(upper(min(arb(4),w*w)))
        E.append(upper(d*d*(7+2*w+w*w/2)))
    K0 = []
    for j in range(LOW,HIGH+1):
        z = 18*(j*d).exp()
        K0.append(upper((z.ci()*3/2).exp()))
    return A,K,U,E,K0


def receipt(kind, factors):
    A,K,U,E,K0 = factors
    node,cell = masses(profile(kind))
    m = len(node)
    # Include 81 times the tail for the product and midpoint scaling.
    tail = upper(81*fmpq(9,4)*arb(-60).exp()/(5*arb.pi()),M)
    qA,qU = fmpz_poly(A),fmpz_poly(U)
    sums = [0,0,0]
    for i in range(N+1):
        s = 18*((i-N+arb(1)/2)*d).exp() if i<N else arb(18)
        s1 = s*(d/2).exp() if i<N else s
        v = 376 if s1 < 1.25 else 380 if s1 < 5 else 388 if s1 < 10 else 400
        cost = upper(constant(v)*s**fmpq(-17,12))
        rem = upper(arb(1)/400+(arb(21)/5)*(s1/5000)**fmpq(3,4))
        if i==N:
            row = [x*(y+rem)*G for x,y in zip(node,K0)]
            err = [x*5*y*G for x,y in zip(cell,E[i:])]
            sums[0] = upper(constant(383)*s**fmpq(-17,12))*(
                isqrt((sum(row)+sum(err)+tail*G**2)*G)+1)
            cost = upper(constant(391)*s**fmpq(-17,12))
        else:
            row = [x*(y+rem)*z for x,y,z in zip(node,K[i:i+m],A[i:i+m])]
            err = [x*5*y*z for x,y,z in zip(cell,E[i:i+m],U[i:i+m])]
        # Include the final zero at the upper node in the error array.
        err.append(0)
        prod = fmpz_poly(row[::-1])*qA+fmpz_poly(err[::-1])*qU
        vals = [isqrt(int(prod[m-1+j])+tail*G**3)+1
                for j in range(min(i+1,N))]
        if i==N:
            sums[1] = cost*sum(vals)
        else:
            # Cauchy on a half-cell costs at most 0.708 of full-cell bound.
            sums[2] += cost*(1000*sum(vals)-292*vals[-1])
    den = G*isqrt(M*G**3)
    assert den**2 == M*G**5
    out = [fmpq(t,den*q) for t,q in zip(sums,[1,D,1000*D**2])]
    b = 18*arb(-16).exp()
    p = arb(12)/7+arb(12)/5
    small = C*arb(203)/100*(
         arb(18)**fmpq(-17,12)*42*b+p*fmpq(11,10)*b**fmpq(7,12))
    out.append(fmpq(upper(small),G))
    print("Upper endpoints in millionths",
          [int((x*10**6).ceil()) for x in out], flush=True)
    v = int((sum(out)*10**6).ceil())
    print("total in millionths",v,flush=True)
    return v


if __name__ == "__main__":
    assert fmpq(529,1000) < norm(a) < fmpq(530,1000)
    assert fmpq(518,1000) < norm(beta) < fmpq(520,1000)
    z = sum((1+arb(i+1)/100).log()/(2+arb(i)/100) for i in range(100))/100
    assert arb(3)**a*(1-a*arb(3).log()+a*a*z) < fmpq(3,5)
    f = factors()
    for kind, cap in [(10,578260),(8,554530),(5,514310),(4,498740)]:
        value = receipt(kind,f)
        assert value <= cap
