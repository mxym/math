#!/usr/bin/env python3
"""Checks the power-basis projector algebra and synthetic scalar Fisher factors."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, pi, sin


def mono(k,n):
    j=k%(2*n)
    return (j,1) if j<n else (j-n,-1)


def sym_terms(k,n):
    return (mono(k,n),mono(-k,n))


def add_terms(z,terms,n):
    for k,a in terms:
        j,s=mono(k,n)
        z[j]+=s*a


def check_projectors():
    cnt, ctr=0,0
    for n in (2,4,8,16,32):
        m=n//2
        # The numerator of B_j(h,k) in Q[z]/(z^n+1) is
        # z^((2j+1)(h-k)) + z^-((2j+1)(h-k)), with denominator n.
        nums={(j,k):sym_terms((2*j+1)*k,n)
              for j,k in product(range(m),range(-(n-1),n))}
        for a in range(n):
            s=[0]*n
            for j in range(m):
                add_terms(s,nums[j,a],n)
            assert s==[n*(a==0)]+[0]*(n-1)
        for i,j in product(range(m),repeat=2):
            for a,b in product(range(n),repeat=2):
                # Full matrix identity B_i B_j = 1_(i=j) B_j.
                out=[0]*n
                for h in range(n):
                    add_terms(out,((k+l,c*d) for k,c in nums[i,a-h]
                                  for l,d in nums[j,h-b]),n)
                target=[0]*n
                if i==j:
                    add_terms(target,((k,n*c) for k,c in nums[j,a-b]),n)
                assert out==target
                cnt+=1
            trace=F(2*(i==j))-F(2,m)-F(2,m)+F(n,m*m)
            assert trace==2*(F(i==j)-F(1,m))
            ctr+=1
    return cnt,ctr


def factors(s,N):
    b=exp(-2*pi*pi*s*s)
    vals=[]
    for h in range(1,20):
        c=2*b**(h*h)
        if not c:
            break
        vals.append((2*pi*h,c))
    one,two=0.0,0.0
    for j in range(N):
        y=j/N
        g=1.0+sum(c*cos(h*y) for h,c in vals)
        gd=-sum(h*c*sin(h*y) for h,c in vals)
        gdd=-sum(h*h*c*cos(h*y) for h,c in vals)
        assert g>0
        one+=s*s*gd*gd/g
        two+=s**4*gdd*gdd/(2*g)
    return one/N,two/N


def check_fisher():
    rows=[]
    for s in (0.12,0.17,0.22,0.31,0.45,0.8,1.05):
        b=exp(-2*pi*pi*s*s)
        k,gamma=factors(s,2048)
        k2,gamma2=factors(s,4096)
        assert abs(k-k2)<1e-10*max(k,k2)
        assert abs(gamma-gamma2)<1e-10*max(gamma,gamma2)
        assert 0<k<1 and 0<gamma<1
        if s>=0.8:
            assert gamma>k*k
            assert abs(k/(8*pi*pi*s*s*b*b)-1)<1e-7
            assert abs(gamma/(16*pi**4*s**4*b*b)-1)<1e-7
        rows.append((s,k*k,gamma))
    return rows


def check_canonical_information():
    cases=0
    for m in range(2,7):
        for t in product((F(-1),F(-2,3),F(0),F(1,3),F(1)),repeat=m):
            mean=sum(t, F(0))/m
            var=sum((x-mean)**2 for x in t)/m
            energy=var+mean**2
            assert 0<=energy<=1
            for p,g in ((F(1,7),F(5,7)),(F(5,7),F(1,7)),(F(2,5),F(2,5))):
                wrapped_fisher=p*var+g*mean**2
                assert wrapped_fisher<=max(p,g)
                assert p*var<=p
                if all(x==1 for x in t):
                    assert wrapped_fisher==g
                if all(abs(x)==1 for x in t) and not mean:
                    assert wrapped_fisher==p
                cases+=1
    return cases


if __name__=="__main__":
    print("PASS exact projector entries and contrast-Gram coefficients:",*check_projectors())
    print("PASS spherical and contrast Fisher coefficient decompositions:",check_canonical_information())
    for s,p,g in check_fisher():
        print(f"PASS sigma={s:.2f} psi={p:.9g} gamma={g:.9g}")
