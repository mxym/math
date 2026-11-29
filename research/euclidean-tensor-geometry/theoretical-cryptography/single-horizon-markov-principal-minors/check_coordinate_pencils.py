"""Rational-function replay for coordinate pencils and spectral coefficients."""
import sympy as sp
from collections import Counter
from itertools import product

x,t,v=sp.symbols('x t v')
QQt=sp.QQ.frac_field(t)

def prob_rows(rows):
    return sp.Matrix([[sp.Rational(x,sum(row)) for x in row] for row in rows])

def pick(d,i):
    return sp.Matrix(1,d,[int(j==i) for j in range(d)])

def degree(f):
    return sp.Poly(f,t).degree()

def trace_coeff(C,W):
    s=C.degree()
    return sum((W * sp.Poly(x**j,x,domain=QQt)).rem(C).nth(j) for j in range(s))

def check_line(P,mu,i,weight,max_n,curves,counts):
    d=P.rows
    z=list(weight); z[i]=t
    Z=sp.diag(*z); one=sp.ones(d,1); I=sp.eye(d)
    M=P*Z
    den=sp.expand((I-v*M).det(method='domain-ge'))
    num=sp.expand((I-v*(P-one*mu)*Z).det(method='domain-ge'))
    g=sp.cancel(num/den)
    u0,d0=sp.fraction(g)
    c=d0.subs(v,0)
    u0=sp.cancel(u0/c); d0=sp.cancel(d0/c)
    assert u0.subs(v,0)==d0.subs(v,0)==1
    s=sp.Poly(d0,v).degree()
    C=sp.expand(x**s*d0.subs(v,1/x))
    V=sp.expand(x**d*u0.subs(v,1/x))
    assert sp.Poly(C,x,t).total_degree()<=s
    assert sp.Poly(V,x,t).total_degree()<=d
    assert sp.Poly(C,t).degree()<=1 and sp.Poly(V,t).degree()<=1
    D=sp.discriminant(C,x); R=sp.resultant(C,V,x)
    if s and D==0:
        # A special line may make different constant component roots
        # coincide; its rejection is part of the genericity condition.
        return False
    assert s>=1 and R!=0
    assert degree(C.subs(x,0))<=1 and degree(D)<=2*s-2 and degree(R)<=s+d
    Cp=sp.Poly(C,x,domain=QQt)
    B=sp.Poly(x**(d-s+1)*sp.diff(C,x),x,domain=QQt)
    W=(sp.Poly(V,x,domain=QQt)*sp.invert(B,Cp)).rem(Cp)
    XP=sp.Poly(x,x,domain=QQt)
    w=(mu*Z).applyfunc(sp.expand)
    for n in range(1,max_n+1):
        direct=sp.expand((w*one)[0])
        if n>=d:
            tr=trace_coeff(Cp,(W*powrem(XP,n,Cp)).rem(Cp))
            assert sp.cancel(tr-direct)==0
            counts["trace"]+=1
        w=(w*M).applyfunc(sp.expand)
    counts["lines"]+=1
    counts["amplitudes"]+=s
    if sp.Poly(u0,v).degree()>s:
        counts["transient"]+=1
    if s<d:
        counts["zero"]+=1
    if curves:
        assert sp.Poly(C,t).degree()==1
        A=sp.Poly(C.subs(t,0),x); B=sp.Poly(C.diff(t),x)
        assert B and sp.gcd(A,B).degree()==0
        cc=sp.Poly(C,x,domain=QQt)
        coeff=[k for k in range(1,s+1) if cc.nth(s-k)!=0]
        g=sp.gcd_list(coeff)
        assert g==curves
        counts["prime pencils"]+=1
    # Independent replay of single-pole coefficients at the stochastic
    # normalization, with a different specialization from the line above.
    G=sp.cancel(sp.expand((I-v*(P-one*mu)).det())/sp.expand((I-v*P).det()))
    assert sp.cancel(G-1/(1-v))==0
    counts["normalization"]+=1
    return True

def powrem(X,n,C):
    out=sp.Poly(1,x,domain=QQt)
    while n:
        if n&1: out=(out*X).rem(C)
        X=(X*X).rem(C); n//=2
    return out

cycle5=sp.Matrix(5,5,lambda i,j:int(j==(i+1)%5))
dense=prob_rows([[1,2,0],[2,0,3],[1,3,1]])
rank1=prob_rows([[1,2,4]]*3)
bip=prob_rows([[0,0,1,2],[0,0,3,2],[1,4,0,0],[4,1,0,0]])
trans=prob_rows([[0,1,0,0],[0,0,1,0],[0,0,0,1],[0,0,0,1]])
split=prob_rows([[0,2,1,0],[2,0,1,0],[0,0,0,2],[0,0,2,0]])
panels=[(cycle5,5),(dense,1),(rank1,1),(bip,2),(trans,0),(split,0)]
counts=Counter()
for P,q in panels:
    d=P.rows
    for i in (0,d-1):
        for k in (0,d-1):
            assert check_line(P,pick(d,k),i,[j+2 for j in range(d)],d+2,q,counts)
print("Exact lines / quotient trace evaluations / amplitudes / pencil primes:",
      *(counts[k] for k in ("lines","trace","amplitudes","prime pencils")))
print("Nilpotent-rank lines / nonconstant polynomial parts / normalized transfers:",
      *(counts[k] for k in ("zero","transient","normalization")))
for d in range(2,4000):
    assert 25*d**5 >= d*d*((2*d-1)*(2*d-2)//2*(12*d-6)+4*d)
print("Normalized degree-threshold panels: 3998")
