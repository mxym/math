#!/usr/bin/env python3
"""Exact partial fractions and logarithmic derivative degree accounting."""
from math import comb,factorial
from random import Random
from sympy import Matrix, Poly, Rational, Symbol, diff, eye, expand, zeros

y,w,t=map(Symbol,"ywt")

def wd(p,D=1):
    p=Poly(p,y,w)
    return max((a+D*b for (a,b),q in p.terms() if q),default=0)


def ledger(M,C,roots,suby=y,D=1):
    """roots is an ordered list (root expression in suby variable, multiplicity)."""
    d=M.rows
    L=w*eye(d)-M
    chi=expand(L.det())
    num=expand((C*L.adjugate()).trace())
    ps=Poly(chi,w).sqf_part().as_expr()
    assert wd(chi,D)<=D*d and wd(num,D)<=D*d
    ev=lambda B,a: expand(B.subs({y:suby,w:a},simultaneous=True))
    selected=[(a,m) for a,m in roots if a!=0]
    rr=len(selected)
    reconstruct=amplitudes=derivative_panels=0
    for n in (d,d+2,d+4):
        total=0
        for a,m in selected:
            c=[expand(diff(chi,w,m+j)/factorial(m+j)) for j in range(m)]
            N=[expand(diff(num,w,j)/factorial(j)) for j in range(m)]
            bs=[]
            for k in range(m):
                bs.append(expand(N[k]*c[0]**k-sum(c[j]*bs[k-j]*c[0]**(j-1)
                                                  for j in range(1,k+1))))
            A=[expand(bs[k]*c[0]**(m-k-1)*w**k) for k in range(m)]
            A0=expand(sum(comb(n,m-k-1)*A[k] for k in range(m)))
            Om=w**m*c[0]**m*diff(ps,w)
            U=expand(A0*w*diff(ps,w))
            V=expand(-diff(ps,y)*w**(m-1)*c[0]**m)
            lim=3*D*d*m
            assert max(wd(Om,D),wd(U,D),wd(V,D))<=lim
            assert ev(Om,a)!=0
            f=ev(U,a)*a**n/ev(Om,a)
            total+=f
            amplitudes+=1
            if n==d and a in (1+y,1-y,1+t,1-t):
                strict=U
                def Opartial(z):
                    return expand((w**m*c[0]**m)*
                                  (diff(ps,w)*diff(z,y)-diff(ps,y)*diff(z,w)))
                for j in range(1,rr):
                    strict=expand(Opartial(strict)*Om-(2*j-1)*strict*Opartial(Om)
                                  +n*V*strict*Om)
                    assert wd(strict,D)<=(1+3*j)*lim
                    zz=t if suby==t*t else y
                    dc=1/(2*t) if zz==t else 1
                    ref=f
                    for _ in range(j):
                        ref=dc*diff(ref,zz)
                    actual=ev(strict,a)*a**n/ev(Om,a)**(1+2*j)
                    assert expand((ref-actual).cancel())==0
                    derivative_panels+=1
        assert expand((total-(C*M**n).trace().subs(y,suby)).cancel())==0
        reconstruct+=1
    return reconstruct,amplitudes,derivative_panels


fixtures=[]
rng=Random(411)
for roots in [[(1+y,2),(1-y,1)],[(1+y,1),(1-y,2)],
              [(1+y,1),(1-y,1),(-1+2*y,1)],
              [(1+y,1),(1-y,1),(0,2)],
              [(2+y+y*y,2),(1-y*y,1)]]:
    d=sum(m for a,m in roots)
    diag=[a for a,m in roots for i in range(m)]
    M=Matrix([[diag[i] if i==j else rng.randint(-1,1)+rng.randint(-1,1)*y if i<j else 0
               for j in range(d)] for i in range(d)])
    C=Matrix([[rng.randint(-1,1)+rng.randint(-1,1)*y for j in range(d)] for i in range(d)])
    fixtures.append((M,C,roots,y,2 if any(a.has(y*y) for a,m in roots if hasattr(a,'has')) else 1))
fixtures.append((Matrix([[1,1],[y,1]]),Matrix([[1,y],[2,1]]),[(1+t,1),(1-t,1)],t*t,1))
stats=[ledger(*panel) for panel in fixtures]
print("Spectral ledger panels / exact powers / amplitudes / derivative columns:",
      len(fixtures),*[sum(v) for v in zip(*stats)])


# Exponential formula includes vanishing, ramified and permanent-zero roots.
# Check Taylor coefficients in time against the matrix exponential series.
from sympy import exp, series
v=Symbol("v")
cont=ctterms=ctlog=0
data=fixtures[:2]+[fixtures[3],
    (Matrix([[0,1],[y,0]]),Matrix([[1,y],[2,1]]),[(t,1),(-t,1)],t*t,1)]
for M,C,roots,suby,D in data:
    d=M.rows
    K=w*eye(d)-M
    chi=expand(K.det())
    num=expand((C*K.adjugate()).trace())
    ps=Poly(chi,w).sqf_part().as_expr()
    ev=lambda x,z: expand(x.subs({y:suby,w:z},simultaneous=True))
    coefs=[]
    for z,m in roots:
        c0=diff(chi,w,m)/factorial(m)
        nz=ev(num,z+v)
        cz=expand(ev(chi,z+v)/v**m)
        pp=Poly(series(nz/cz,v,0,m).removeO().expand(),v)
        assert (ev(c0,z)-cz.subs(v,0)).expand()==0
        terms=[pp.nth(m-r) for r in range(1,m+1)]
        coefs.append((z,terms))
        Om=c0**m*diff(ps,w)
        assert ev(Om,z)!=0
        theta=ev(-diff(ps,y)*c0**m,z)/ev(Om,z)
        zd=(diff(z,t)/(2*t) if suby==t*t else diff(z,y))
        assert expand((theta-zd).cancel())==0
        total=sum(2**j*c/factorial(j) for j,c in enumerate(terms))
        f=total*exp(2*z)
        derivative=(diff(f,t)/(2*t) if suby==t*t else diff(f,y))
        dtotal=(diff(total,t)/(2*t) if suby==t*t else diff(total,y))
        assert expand((derivative*exp(-2*z)-dtotal-2*theta*total).cancel())==0
        ctlog+=1
    for k in range(0,2*d+1):
        value=sum(sum(c*z**(k-j)/(factorial(j)*factorial(k-j))
                      for j,c in enumerate(terms) if j<=k) for z,terms in coefs)
        expected=(C*M**k).trace().subs(y,suby)/factorial(k)
        assert expand((value-expected).cancel())==0
        ctterms+=1
    cont+=1
print("Exponential panels / time Taylor identities / logarithmic derivative checks:",
      cont,ctterms,ctlog)
