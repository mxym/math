#!/usr/bin/env python3
"""Synthetic exact identities for finite codifferent coverings.

This tests fractional ramps, relative trace identities and small rational
rounding fixtures.  No target observations, deployed parameters, or Gaussian
sample transformation are used.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
from random import Random
import sympy as S

X=S.Symbol("x")
RNG=Random(37149)


def ramp_checks():
    count=wrap=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        f=S.Poly(S.cyclotomic_poly(p,X),X,domain=S.QQ)
        x0=S.Poly(sum(S.Rational(j,p)*X**j for j in range(p)),X,domain=S.QQ)
        assert ((S.Poly(1-X,X,domain=S.QQ)*x0+1)%f).is_zero
        for c in range(1,p):
            for trial in range(9):
                choices=[RNG.randrange(-3,4) if trial else 0 for j in range(p)]
                v=[Q(c*j,p)+choices[j] for j in range(p)]
                assert len({v_j%1 for v_j in v})==p
                mu=sum(v)/p
                ss=sum((x-mu)**2 for x in v)
                assert ss>=Q(p*p-1,12*p)
                # Integer trace/Ramanujan expression for power-basis Parseval.
                trace=sum(v[i]*v[j]*(p-1 if i==j else -1)
                          for i in range(p) for j in range(p))
                assert trace==p*ss and trace/(p-1)>=Q(p+1,12)
                count+=1
        for B in (1,2,3,6,10,15):
            if B%p==0: continue
            for _ in range(5):
                z=[RNG.randrange(2) for j in range(p)]
                elem=x0-S.Poly(B*sum(z[j]*X**j for j in range(p)),
                                X,domain=S.QQ)
                u=((1-X)*elem.as_expr())
                U=S.Poly(u,X,domain=S.QQ)%f
                assert all(v.q==1 for v in U.all_coeffs())
                assert U.eval(1)%p==p-1
                assert all((U+1).nth(j)%B==0 for j in range(p))
                norm=abs(int(f.resultant(U)))
                q=(p**2)*B**3
                assert gcd(norm,q)==1
                wrap+=1
    return count,wrap


def relative_trace_checks():
    count=0
    for p,a,b in ((3,1,0),(3,1,1),(3,2,2),(3,3,1),(5,2,1),
                  (5,1,3),(7,1,2),(7,2,0),(11,1,2)):
        m=p**a*2**b
        D=p**(a-1)
        T=2**max(0,b-1)
        L=T*p**a
        f=S.Poly(S.cyclotomic_poly(m,X),X,domain=S.QQ)
        n=f.degree()
        assert n==(p-1)*D*T
        pol=S.Poly(L,X,domain=S.QQ)
        pi=S.Poly(1-X**(m//p),X,domain=S.QQ)
        # Quotient (different derivative)*(1-xi)/L is a unit.
        unit=(f.diff()*pi*(S.Rational(1,L)))%f
        assert all(v.q==1 for v in unit.all_coeffs())
        assert abs(f.resultant(unit))==1
        monom=[i*(m//(2**b))+j*(m//(p**a))
               for i in range(T) for j in range(D)]
        ds={u-v for u in monom for v in monom}
        for tau in range(1,p):
            exts=[k for k in range(m) if gcd(k,m)==1 and k%p==tau]
            assert len(exts)==D*T
            for delta in ds:
                tab={}
                for k in exts:
                    r=k*delta%m
                    tab[r]=tab.get(r,0)+1
                g=S.Poly.from_dict({(r,):a for r,a in tab.items()},X,domain=S.QQ)
                assert g%f==S.Poly(D*T if delta==0 else 0,X,domain=S.QQ)
                count+=1
    return count


def dyadic_rounding_check():
    total=0
    for n in range(2,8):
        for _ in range(8):
            A=[[Q(RNG.randrange(-5,6),5) for j in range(n)]
               for i in range(n+1)]
            original=[Q(RNG.randrange(32),32) for i in range(n)]
            x=original[:]
            budget=Q(0)
            for k in range(5,0,-1):
                ii=[i for i in range(n) if (x[i]*2**k)%2==1]
                def disc(sign):
                    return max(abs(sum(row[j]*e for j,e in zip(ii,sign)))
                               for row in A)
                sig=min(product((-1,1),repeat=len(ii)),key=disc)
                budget+=disc(sig)*Q(1,2**k)
                for j,e in zip(ii,sig): x[j]+=Q(e,2**k)
                assert all(0<=v<=1 and (v*2**(k-1)).denominator==1 for v in x)
                total+=1
            assert max(abs(sum(a*(v-u) for a,v,u in zip(row,x,original)))
                       for row in A)<=budget
    return total


if __name__=="__main__":
    print("PASS fractional classes / support covers",ramp_checks(),flush=True)
    print("PASS relative trace identities / carry levels",
          relative_trace_checks(),dyadic_rounding_check(),flush=True)
