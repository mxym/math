"""Exact nonspecialised checks of the passive-environment design floor."""
import itertools as it
import random
from fractions import Fraction

if not __debug__:
    raise RuntimeError("run with normal python3")

Z = (0, 0)
O = (1, 0)

def add(a, b):
    return (a[0]+b[0], a[1]+b[1])

def scale(a, s):
    return (a[0]*s, a[1]*s)

def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def cj(a):
    return (a[0], -a[1])

def gs(xs):
    ans = Z
    for t in xs:
        ans = add(ans, t)
    return ans

def n2(a):
    return a[0]**2+a[1]**2

def effect(columns):
    n = len(columns[0])
    return [[gs(mul(c[i], cj(c[j])) for c in columns)
             for j in range(n)] for i in range(n)]

def invariants(E, d):
    t = gs(E[i][i] for i in range(d*d))
    assert t[1] == 0
    h = sum(n2(x) for row in E for x in row)
    a = sum(n2(gs(E[i*d+s][j*d+s] for s in range(d)))
            for i in range(d) for j in range(d))
    b = sum(n2(gs(E[s*d+i][s*d+j] for s in range(d)))
            for i in range(d) for j in range(d))
    D = t[0]**2+h-a-b
    assert D >= 0
    return t[0], h, D

def moment(E, d):
    t, h, D = invariants(E, d)
    return (Fraction(t*t+h, d*(d+1))
            + Fraction(D, d*(d*d-1)))

def index_moment(E, d):
    # Direct monomial Weingarten evaluation, without reduced matrices.
    terms = [(a,b,c,e,E[a*d+b][c*d+e])
             for a,b,c,e in it.product(range(d), repeat=4)
             if E[a*d+b][c*d+e] != Z]
    tot = Z
    for a,b,c,e,u in terms:
        for f,g,h,j,v in terms:
            outs = (a == c and f == h, a == h and f == c)
            ins = (b == e and g == j, b == j and g == e)
            weight = d*(outs[0]*ins[0]+outs[1]*ins[1]) - (
                outs[0]*ins[1]+outs[1]*ins[0])
            if weight:
                tot = add(tot, scale(mul(u,v), weight))
    assert tot[1] == 0
    return Fraction(tot[0], d*(d*d-1))

def quaternion_moment(E):
    # SU(2)'s 48 binary octahedral elements in Gaussian coordinates.
    # A support of size s is divided by sqrt(s).
    sol = Fraction(0)
    count = 0
    for s in [1,2,4]:
        for supp in it.combinations(range(4),s):
            for sign in it.product([-1,1], repeat=s):
                a,b,c,d = [dict(zip(supp,sign)).get(j,0) for j in range(4)]
                v = [(a,b),(c,d),(-c,d),(a,-b)]
                u = gs(mul(mul(cj(v[i]), E[i][j]), v[j])
                       for i,j in it.product(range(4), repeat=2))
                assert u[1] == 0
                sol += Fraction(u[0],s)**2
                count += 1
    assert count == 48
    return sol/count

rng = random.Random(51172)
ni = nq = 0
for d in range(2,5):
    for R in range(1,d+1):
        for _ in range(4):
            columns = [[(rng.randrange(-2,3),rng.randrange(-2,3))
                        for _ in range(d*d)] for j in range(R)]
            E = effect(columns)
            t,h,D = invariants(E,d)
            assert R*h >= t*t
            assert moment(E,d) == index_moment(E,d)
            ni += 1
            if d == 2:
                assert moment(E,d) == quaternion_moment(E)
                nq += 1

# Product or genuinely entangled ranges, including non-full rank.
E = effect([[(2,0), (2,0), (0,0), (0,0)]])
assert invariants(E,2) == (8,64,0)
E = effect([[O,Z,Z,O]])
assert invariants(E,2) == (2,4,4)
E = effect([[O,Z,Z,Z],[Z,Z,Z,O]])
assert invariants(E,2) == (2,2,2)

exact_measurements = effects = 0
phs = [O, (0,1), (-1,0), (0,-1)]
for d in [2,4,8]:
    for b in [1,2,4]:
        for R in [1,2,4,8]:
            if d % R:
                continue
            for kind in range(3):
                # Analogues of arbitrary uneven nonzero Schmidt weights,
                # with exact zeros when the passive register is oversized.
                weights = [1+kind*j if a < min(b,d) else 0
                           for a,j in enumerate(range(d))]
                if kind == 2:
                    weights[min(b,d)-1] = 0 if min(b,d) > 1 else 1
                scale2 = b*sum(w*w for w in weights)
                M = d*b//R
                m2 = Fraction(0)
                for start in range(0,d,R):
                    for s in range(b):
                        # Schmidt amplitudes and the Fourier measurement,
                        # kept unnormalised until the final comparison.
                        pole = [scale(phs[(4*s*j//b)%4], w)
                                for j,w in enumerate(weights)]
                        columns = [[pole[j] if i == row else Z
                                   for i,j in it.product(range(d),repeat=2)]
                                   for row in range(start,start+R)]
                        E = effect(columns)
                        t,h,D = invariants(E,d)
                        assert Fraction(t,scale2) == Fraction(R,b)
                        assert R*h == t*t and D == 0
                        m2 += moment(E,d)/(scale2**2)
                        effects += 1
                assert M*m2-1 == Fraction(d-R,R*(d+1))
                exact_measurements += 1
assert (ni,nq,exact_measurements) == (36,8,81)
print("Weingarten index contractions:",ni,"quaternion contractions:",nq)
print("attaining measurements:",exact_measurements,"effects:",effects)
print("passive-ancilla sharp design floor: exact checks pass")
