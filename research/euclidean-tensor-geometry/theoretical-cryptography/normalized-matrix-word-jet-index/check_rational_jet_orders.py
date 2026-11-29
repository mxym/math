#!/usr/bin/env python3
"""Exact rational examples for uniform jet orders (requires SymPy)."""
import math
import sympy as S

t, w = S.symbols("t w")
I = S.eye
Z = S.zeros

def E(d, i, j):
    a = Z(d)
    a[i, j] = 1
    return a

def order(f):
    f = S.cancel(f)
    if not f:
        return math.inf
    a, b = S.fraction(f)
    return min(m[0] for m,_ in S.Poly(a,t).terms()) - min(m[0] for m,_ in S.Poly(b,t).terms())

def mop(A):
    return min(map(order,A))

def eq(A,B):
    return all(S.cancel(v)==0 for v in A-B)

def comm(A,B):
    return (A*B*A.inv()*B.inv()).applyfunc(S.cancel)

def interp_inverse(P, factors):
    d = P.rows
    roots = S.prod(f for f,m in factors)
    z = S.symbols("z:"+str(d))
    g = sum(z[j]*w**j for j in range(d))
    r = S.rem(w*g-1,roots,w)
    equations = S.Poly(r,w).all_coeffs()
    for f,m in factors:
        for j in range(1,m):
            equations += S.Poly(S.rem(S.diff(g,w,j),f,w),w).all_coeffs()
    ans, = S.linsolve(equations,z)
    A = Z(d)
    for j,x in enumerate(ans):
        A += x*(P**j)
    return A.applyfunc(S.cancel)

scalar = 0
for s in range(1,8):
    for D in range(1,5):
        coeff = [(-1)**(s-i)*math.comb(s,i) for i in range(1,s+1)]
        assert [sum(c*i**j for i,c in enumerate(coeff,1)) for j in range(1,s+1)] == [0]*(s-1)+[math.factorial(s)]
        A = S.prod((1+i*t**D)**max(c,0) for i,c in enumerate(coeff,1))
        B = S.prod((1+i*t**D)**max(-c,0) for i,c in enumerate(coeff,1))
        assert order(A-B)==s*D
        scalar += 1

ramified = mixed = with_pole = 0
for a in range(1,4):
    for b in range(1,4):
        u, v = 1, 1+t**(a+b+1)
        P = S.Matrix([[u,t**a,0],[0,v,t**b],[0,0,u]])
        U = (P*interp_inverse(P,[(w-u,2),(w-v,1)])).applyfunc(S.cancel)
        S0 = (u*I(3)+(P-u*I(3))**2/(v-u)).applyfunc(S.cancel)
        assert eq(S0*U,P) and eq(S0*U,U*S0)
        assert eq((U-I(3))**2,Z(3)) and eq((S0-u*I(3))*(S0-v*I(3)),Z(3))
        assert order(S0[0,2])==-1 and mop(P/(1+t**2)-I(3))>=1
        with_pole += 1
for h in range(1,4):
    A = S.Matrix([[1+t**h,t**h],[t**(h+1),1-t**h]])
    f = (w-1)**2-t**(2*h)*(1+t)
    assert S.expand((w*I(2)-A).det()-f)==0
    P = A.row_join(t*A).col_join(Z(2).row_join(A))
    U = (P*interp_inverse(P,[(f,2)])).applyfunc(S.cancel)
    S0 = A.row_join(Z(2)).col_join(Z(2).row_join(A))
    assert eq(S0*U,P) and eq(U-I(4),t*(Z(2).row_join(I(2)).col_join(Z(4)[:2,:])))
    for n in [1,2,5]:
        assert eq(P**n,S0**n*(I(4)+n*(U-I(4))))
        ramified += 1

for d in range(2,8):
    for D in range(1,5):
        G = [I(d)+t**D*E(d,i,i+1) for i in range(d-1)]
        C = G[0]
        for B in G[1:]:
            C = comm(C,B)
        assert eq(C,I(d)+t**(D*(d-1))*E(d,0,d-1))
        mixed += 1

def vec(A, k):
    return [S.expand(a).coeff(t,j) for j in range(1,k) for a in A]

lie = positive = infinite = 0
for r in range(3,12):
    a,b = t*E(3,0,1),t*E(3,1,2)
    z = E(3,0,2)
    c = (t**2+t**r)*z
    A,B,C = I(3)+a,I(3)+b,I(3)+c
    T = comm(A,B)
    assert eq(T,I(3)+t**2*z)
    assert mop(C*B*A-A*B)==mop(C*T.inv()-I(3))==r
    positive += 1
    basis = [a,b,c,a*b-b*a]
    coeff = S.Matrix([vec(F,r+2) for F in basis]).T
    rank = coeff.rank()
    defects = [rank-coeff[:(q-1)*9,:].rank() for q in range(1,r+2)]
    assert rank==4 and max(q for q,x in enumerate(defects,1) if x)==r
    lie += 1
P = S.diag(1+t,1)
G = I(2)+t*E(2,0,1)
for j in range(1,17):
    assert eq(G,I(2)+t**j*E(2,0,1)) and mop(G-I(2))==j
    G = comm(P,G)
    infinite += 1

print("Scalar exact indices / Hermite pole panels / ramified power panels / sharp unipotent panels:",scalar,with_pole,ramified,mixed)
print("Rational Lie indices / matching positive-word contacts / increasing commutator contacts:",lie,positive,infinite)
