#!/usr/bin/env python3
"""Checks of fractional-grid exponent identities and residue normalization."""
from cmath import exp as cexp
from fractions import Fraction as F
from math import exp,pi,cos

def params(m,T,Delta):
    k=m//2+1
    r=F(k) if not m%2 else F(k*k)/F(4*k-1,4)
    S=r*T+Delta
    D=S-T
    A=S/D
    w=T/A
    a=m*A/2
    return k,r,S,D,A,w,a

def exact_identities():
    completed=seams=0
    for m in range(2,81):
        for Delta in (F(1,10),F(1),F(7,3),F(8)):
            T=F(10000)
            k,r,S,D,A,w,a=params(m,T,Delta)
            R=m//2
            for j in range(k,k+4):
                for q in range(-R,R+1):
                    assert w*A*A*q*q-D*(A*q-j)**2 == T*j*j-S*(q-j)**2
                    if q:
                        assert S*abs(q)-w*A*A*q*q==A*abs(q)*(S-(abs(q)+1)*T)>0
                    completed+=1
            if m%2==0:
                assert a==k-Delta/D
                assert w*(k*k-a*a) > Delta
            else:
                b=a-k
                Ab=F(k*k)/F(2*k-1,2)**2
                ab=F(k*k)/F(2*k-1,2)
                bb=ab-k
                assert 0<b<bb<=F(2,3)
                assert m*(A-1)==2*b+1
                E=S*k-T*k*k
                assert E-D*b*b==S*(k*k-F(m*m,4)*A)==S*F(m*m,4)*(Ab-A)>0
                assert Ab-A==(S/T-r)/((r-1)*(S/T-1))
                assert min(abs(q)+(k-q)**2 for q in range(-R,R+1))==k
                assert ((k+1)**2-ab**2)/r>=F(7,12)>bb**2
                assert w/D*((k+1)**2-a*a)>b*b
            seams+=1
    return completed,seams

def phase_null_checks():
    checks=0
    for m in range(2,20):
        for T in (F(1,17),F(2,9),F(1,3)):
            k,r,S,D,A,w,a=params(m,T,F(3,80))
            # Exact under this finite theta truncation up to Gaussian tails.
            h=[1/(1+2*sum(exp(-pi*float(S)*j*j)*cos(2*pi*j*l/m) for j in range(1,130)))
               for l in range(m)]
            def coeff(q):
                return sum(h[l]*cexp(-2j*pi*q*l/m) for l in range(m)).real/m
            terms=[]
            for q in range(-m//2,m//2+1):
                if abs(q)>m//2:
                    continue
                e=0.5 if not m%2 and abs(q)==m//2 else 1
                f=e*coeff(q)*exp(pi*float(w*A*A*q*q))
                terms.append((f,q*A))
            gamma=a+F(1,7)
            beta=gamma-2*a
            damp=exp(-pi*float(w*(gamma*gamma-beta*beta)))
            # Add an even null pair, independent of the preliminary solution.
            terms.extend([(0.31,gamma),(0.31,-gamma),(-0.31*damp,beta),(-0.31*damp,-beta)])
            for l in range(m):
                sm=sum(c*exp(-pi*float(w*alpha*alpha))*cos(2*pi*float(alpha*l/(m*A)))
                       for c,alpha in terms)
                assert abs(sm-h[l])<2e-10
                # Eq. (2), checked by an independently summed lattice transform.
                vals=[]
                for j in range(-150,151):
                    if j%m!=l:
                        continue
                    b=sum(c*exp(-pi*float(D*(j-alpha)**2)) for c,alpha in terms)
                    vals.append(exp(-pi*float(T*j*j))*b)
                assert abs(sum(vals)-(l==0))<4e-10
                checks+=1
    return checks

def special_diagonals():
    tests=0
    for m in range(3,50,2):
        for T in (F(400),F(1000),F(5000)):
            k,r,S,D,A,w,a=params(m,T,F(4))
            b=a-k
            gam,bet=a+1/D,-a+1/D
            D2=w*(gam*gam-bet*bet)
            assert gam-bet==m*A
            # Scale before evaluating to avoid underflow of the seam coefficient.
            terms=[(1,gam,F(0)),(1,-gam,F(0)),(-1,bet,D2),(-1,-bet,D2)]
            val=sum(s*exp(-pi*float(D*((k-z)**2-b*b)+d)) for s,z,d in terms)
            lead=exp(-pi*float(1/D+2*b))*(1-exp(-2*pi))
            assert abs(val-lead)<1e-11 and val>0
            tests+=1
    return tests

if __name__=="__main__":
    print("PASS exact completed-square / seam rows:",*exact_identities())
    print("PASS grid normalization / redundant residue rows:",phase_null_checks())
    print("PASS scaled positive special diagonals:",special_diagonals())
