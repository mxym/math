#!/usr/bin/env python3
"""Exact small-matrix checks for marked deletion, over Q(sqrt(2), i)."""
from fractions import Fraction as F
from itertools import product
from random import Random


class K:
    # a + b sqrt(2) + i(c + d sqrt(2))
    def __init__(self, a=0, b=0, c=0, d=0):
        self.v = tuple(map(F, (a, b, c, d)))

    @staticmethod
    def cast(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, y):
        return K(*(a+b for a,b in zip(self.v, K.cast(y).v)))

    __radd__ = __add__

    def __neg__(self):
        return K(*(-a for a in self.v))

    def __sub__(self, y):
        return self+-K.cast(y)

    def __mul__(self, y):
        a,b,c,d = self.v
        e,f,g,h = K.cast(y).v
        return K(a*e+2*b*f-c*g-2*d*h,
                 a*f+b*e-c*h-d*g,
                 a*g+2*b*h+c*e+2*d*f,
                 a*h+b*g+c*f+d*e)

    __rmul__ = __mul__

    def __truediv__(self, n):
        return K(*(a/n for a in self.v))

    def conj(self):
        a,b,c,d = self.v
        return K(a,b,-c,-d)

    def __eq__(self, y):
        return self.v == K.cast(y).v


one, zero, ii, r2 = K(1), K(0), K(c=1), K(b=1)
I = [[one, zero], [zero, one]]
X = [[zero, one], [one, zero]]
Y = [[zero, -ii], [ii, zero]]
Z = [[one, zero], [zero, -one]]
H = [[r2/2, r2/2], [r2/2, -r2/2]]
S = [[one, zero], [zero, ii]]
T = [[one, zero], [zero, (one+ii)*r2/2]]


def dag(A):
    return [[x.conj() for x in col] for col in zip(*A)]


def mat(A, B):
    return [[sum(x*y for x,y in zip(row, col)) for col in zip(*B)]
            for row in A]


def tv(A, v):
    return [sum(x*y for x,y in zip(row, v)) for row in A]


def inner(v, w):
    return sum(x.conj()*y for x,y in zip(v,w))


def kx(A, B):
    return [[A[i][j]*B[s][t] for j,t in product(range(len(A)),range(len(B)))]
            for i,s in product(range(len(A)),range(len(B)))]


def make_diag(entries):
    return [[a if i==j else zero for j in range(len(entries))]
            for i,a in enumerate(entries)]


def scaled(A,c):
    return [[x*c for x in row] for row in A]


def sm(*arr):
    return [[sum(vals) for vals in zip(*rows)] for rows in zip(*arr)]


def chron(gates):
    A = make_diag([one] * len(gates[0]))
    for g in gates:
        A = mat(g,A)
    return A


def conjugate(U, P):
    return mat(dag(U),mat(P,U))


def pair(v,w):
    return [x*y for x in v for y in w]


def coeff(P,M):
    return sum(mat(P,M)[i][i] for i in range(len(P)))/len(P)


cx = [[one if i==(j ^ (j>>1)) else zero for j in range(4)] for i in range(4)]
cs_native = [kx(T,I), kx(I,T), cx, kx(I,dag(T)), cx]
cs = chron(cs_native)
assert cs == make_diag([one,one,one,ii])
P2 = [kx(a,b) for a,b in product((I,X,Y,Z), repeat=2)]


def native_single_deletions():
    rng = Random(1923)
    hard_demo = [H,T,H,S,dag(T),H]
    gp = [H,T,H]
    gn = [H,dag(T),H]
    kg = [dag(S),H,S]
    g = chron(gp)
    k = chron(kg)
    assert k==scaled(sm(Z,Y),r2/2) == conjugate(g,Z)
    for name, prep, tail, mark_at, expected_rate in (
        ("H", [H,S], [H,X,H], 2, K(F(1,2))),
        ("T", [H], gn+kg+gp, 7, r2/4),
    ):
        edited = [item for i,item in enumerate(tail) if i!=mark_at]
        gates = ([kx(I, a) for a in prep] + [kx(a,I) for a in hard_demo]
                 + cs_native + [kx(I, a) for a in tail])
        o = kx(I,Z)
        for gate in reversed(gates):
            o=conjugate(gate,o)
            cc = [c for P in P2 if (c:=coeff(P,o))!=0]
            assert (len(cc)==1 and cc[0]*cc[0]==1) or (
                name=="T" and len(cc)==2 and all(c*c==K(F(1,2)) for c in cc))
        for _ in range(32):
            u=F(rng.randint(-16,16),17)
            cos=(1-u*u)/(1+u*u)
            sin=(2*u)/(1+u*u)
            f=[K(cos),ii*sin]
            v=tv(chron(prep),[one,zero])
            orig = tv(chron(cs_native+[kx(I,a) for a in tail]),pair(f,v))
            dele = tv(chron(cs_native+[kx(I,a) for a in edited]),pair(f,v))
            assert inner(orig,tv(kx(I,Z),orig))==0
            assert inner(dele,tv(kx(I,Z),dele))/2 == expected_rate*sin*sin
        for i in range(len(hard_demo)+1):
            u = chron([kx(a,I) for a in hard_demo[i:]] + cs_native +
                      [kx(I,a) for a in edited])
            edited_o = conjugate(u,kx(I,Z))
            source_q = conjugate(chron(hard_demo[i:] or [I]),Z)
            if name=="T":
                expect=sm(kx(I,scaled(Z,r2/2)),
                          kx(I,scaled(sm(X,Y),r2/4)),
                          kx(source_q,scaled(sm(Y,scaled(X,-one)),r2/4)))
            else:
                expect=sm(kx(I,scaled(sm(X,scaled(Y,-one)),K(F(-1,2)))),
                          kx(source_q,scaled(sm(X,Y),K(F(-1,2)))))
            assert edited_o==expect
    print("64 exact marked-H/T affine readouts, all original native cuts, and edited observable formulas")


def rx(q):
    # Exact unitary with cos(theta)=(1-q^2)/(1+q^2) and sin(theta)=2q/(1+q^2).
    c=(1-q*q)/(1+q*q)
    s=2*q/(1+q*q)
    return sm(scaled(I,K(c)),scaled(X,-ii*s))


def rz(q):
    c=(1-q*q)/(1+q*q)
    s=2*q/(1+q*q)
    return sm(scaled(I,K(c)),scaled(Z,-ii*s))


def weak_affine():
    # Algebraic unitary-group tests (not a Solovay-Kitaev implementation).
    for q in (F(1,512),F(1,461),F(1,300),F(1,257)):
        g=mat(rz(q*q),rx(q))
        m=conjugate(dag(g),Z)
        x,y=coeff(X,m),coeff(Y,m)
        assert x != y
        for u in [F(0), F(1,3), F(2,3), F(1)]:
            # Classical mixture of flag sectors represented by unnormalized
            # sectors in the trace; no square roots are needed.
            zmeans=[]
            for f in ([one,zero],[zero,one]):
                initial=pair(f,tv(H,[one,zero]))
                original=tv(chron(cs_native+[kx(I,dag(g)),kx(I,g)]),initial)
                edited=tv(chron(cs_native+[kx(I,dag(g))]),initial)
                assert inner(original,tv(kx(I,Z),original))==0
                zmeans.append(inner(edited,tv(kx(I,Z),edited)))
            observed=-(zmeans[0]*(1-u)+zmeans[1]*u)/2
            assert observed==-(x+(y-x)*u)/2
    print("16 exact weak-group affine and calibration checks")


if __name__=="__main__":
    native_single_deletions()
    weak_affine()
