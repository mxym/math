#!/usr/bin/env python3
"""Finite generated checks; requires Python 3 and mpmath for test integrals."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, factorial, floor
from random import Random
import mpmath as mp

mp.mp.dps = 48


def cut(lo,hi,costs):
    pts={lo,hi}
    for a,b in costs:
        if b:
            x=-a/b
            if lo<x<hi:
                pts.add(x)
    return list(zip(sorted(pts),sorted(pts)[1:]))


def wall_tests():
    rr=Random(584682)
    cells=affines=tiecases=0
    for v in range(48):
        w=Q(1,2**(v%12))
        R=Q(4 if v%3 else 1)
        A=[(Q(rr.randrange(-5,6),10),Q(rr.randrange(-7,8),3)) for _ in range(3)]
        A.append((Q(1,2),Q()))
        walls=[]
        for a,b in A:
            ll,hh=sorted((a-b*R,a+b*R))
            for k in range(ceil(ll-Q(1,2)),floor(hh-Q(1,2))+1):
                walls.append((a-k-Q(1,2),b))
        for lo,hi in cut(-R,R,walls):
            mid=(lo+hi)/2
            N=[floor(a+b*mid+Q(1,2)) for a,b in A]
            assert N[-1]==1
            tiecases+=1
            costs=[]
            for (a,b),n in zip(A,N):
                assert all(abs(a+b*z-n)<=Q(1,2) for z in (lo,mid,hi))
                for j in range(-3,4):
                    costs.append(((j*j-2*j*(a-n))/(2*w),-j*b/w))
            tau=Q(5)
            for u,t in cut(lo,hi,[(a-tau,b) for a,b in costs]):
                z0=(u+t)/2
                for a,b in costs:
                    x=a+b*z0
                    assert min(a+b*u,a+b*t)>=0
                    if x<=tau:
                        assert max(a+b*u,a+b*t)<=tau
                    else:
                        assert min(a+b*u,a+b*t)>=tau
                    affines+=1
                cells+=1
    return cells,affines,tiecases


def energy_tests():
    rr=Random(469971)
    counts=[0,0,0]
    for lam,tau in product(((Q(1,2**62),Q(2**96)),(Q(1),Q(1)),(Q(2**120),Q(1,4))),
                           (1,3,9,100)):
        p=[Q(2)**((a.numerator.bit_length()-a.denominator.bit_length())//2)
           for a in lam]
        assert all(a/4<=b*b<=a for a,b in zip(lam,p))
        h=ceil(tau**.5)
        for _ in range(450):
            u=Q(rr.randrange(0,30),10)
            v=Q(rr.randrange(-30,30),10)
            thick=Q(rr.randrange(0,20),10)
            ell=thick*u
            a,b=u/p[0],v/p[1]
            G=ell+lam[0]*a*a+lam[1]*b*b
            if ell>tau or max(abs(p[0]*a),abs(p[1]*b))>h:
                assert G>tau
                counts[0]+=1
            else:
                assert G<=(1+16*len(lam))*tau
                counts[1]+=1
            U=1+ceil(G)
            assert ell/U+(lam[0]*a*a+lam[1]*b*b)/(U*U)<=1
            counts[2]+=1
    return counts


def simplex_moments():
    # Integrate x^a(1-x)^b on a unit interval two independent ways to
    # verify the rational simplex moments after affine substitution.
    from math import comb
    n=0
    for a,b in product(range(21),repeat=2):
        actual=sum((Q((-1)**i*comb(b,i),a+i+1) for i in range(b+1)),Q())
        expect=Q(factorial(a)*factorial(b),factorial(a+b+1))
        assert actual==expect
        # Integrating first y^c over 0<y<1-x produces this interval integrand.
        for c in range(4):
            p=b+c+1
            t=Q(factorial(a)*factorial(p),factorial(a+p+1))*Q(1,p)
            assert t==Q(factorial(a)*factorial(b+c),factorial(a+b+c+2))
            n+=1
    return n


def integral_examples():
    def norm(t,w):
        return mp.exp(-t*t/(2*w))/mp.sqrt(2*mp.pi*w)
    fixtures=[
        ('0.041',('0.39','-0.21'),('0.112','-0.088')),
        ('0.062',('0.5','-0.5'),('0.07','0.07')),
        ('0.03',('-0.09','0.5'),('0','-0.072')),
        ('0.052',('0','0.2'),('0.2','0')),
        ('0.011',('0.5','0.5'),('0.09','-0.025')),
    ]
    for ws,ys,bs in fixtures:
        w=mp.mpf(ws); y=list(map(mp.mpf,ys)); B=mp.matrix(list(map(mp.mpf,bs)))
        V=w*mp.eye(2)+B*B.T
        inv=V**-1
        ref=mp.mpf(0)
        for i,j in product(range(-8,9),repeat=2):
            t=mp.matrix([y[0]-i,y[1]-j])
            ref+=mp.exp(-(t.T*inv*t)[0]/2)/(2*mp.pi*mp.sqrt(mp.det(V)))
        def f(z):
            t=norm(z,mp.mpf(1))
            for a,b in zip(y,B):
                t*=sum(norm(a-b*z-j,w) for j in range(-8,9))
            return t
        cond=mp.quadts(f,[-12,-6,-2,0,2,6,12])
        assert abs(cond-ref)<mp.mpf("1e-26")*ref
    return len(fixtures)


def dyadic_norm():
    rr=Random(668467)
    count=0
    for n in (2,4,8,16):
        roots=[mp.exp(mp.pi*1j*j/n) for j in range(1,2*n,2)]
        for _ in range(15):
            u=[rr.randrange(-4,5) for _ in range(n)]
            assert any(u)
            norm2=sum(x*x for x in u)
            values=[sum(c*r**i for i,c in enumerate(u)) for r in roots]
            z=mp.fprod(values)
            assert abs(mp.im(z))<mp.mpf("1e-20")*(abs(z)+1)
            nearest=mp.nint(mp.re(z))
            assert abs(z-nearest)<mp.mpf("1e-20")*(abs(z)+1) and abs(nearest)>=1
            bound=(mp.mpf(n)*norm2)**(-mp.mpf(n-2)/2)
            assert min(abs(v)**2 for v in values)>=bound*(1-mp.mpf("1e-40"))
            count+=len(values)
    return count


if __name__=="__main__":
    print("wrap, cost and tie cells",wall_tests())
    print("quadratic rational boxes",energy_tests())
    print("rational simplex moments",simplex_moments())
    print("conditional and direct generated densities",integral_examples())
    print("dyadic norm fixtures",dyadic_norm())
