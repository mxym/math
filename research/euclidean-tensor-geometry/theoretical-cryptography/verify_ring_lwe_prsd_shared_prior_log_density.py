#!/usr/bin/env python3
"""Generated sanity checks for the formulas and disk geometry; no real observations.

Dependency: Python 3 plus mpmath for independent numerical integral fixtures.
The analytic guarantees are proved in the companion note, not by this test.
"""
from fractions import Fraction as Q
from itertools import product
import mpmath as mp

mp.mp.dps = 105


def S(a, k, b, s):
    v = mp.mpf(k)/2 - a
    base = b + v - s/b
    if base >= 0:
        return mp.mpf(0)
    if v < 0:
        t = (mp.sqrt(v*v+4*s)-v)/2
    else:
        t = 2*s/(mp.sqrt(v*v+4*s)+v)
    return mp.log(t/b)


def F(x, gam, b, s):
    return b*mp.exp(x)+(s/b)*mp.exp(-x)+gam*x


def wt(x,a):
    if a==1:
        return mp.mpf(1)
    return 1/mp.sqrt(-mp.expm1(-x))


def normalized(x,x0,gam,b,s):
    z=x-x0
    A,B=b*mp.exp(x0),(s/b)*mp.exp(-x0)
    return A*mp.expm1(z)+B*mp.expm1(-z)+gam*z


def panels(a,b,d):
    if b-a<=2*d:
        return []
    ans=[]
    for reverse in (False,True):
        h=d
        while h < (b-a)/2:
            t=min(2*h,(b-a)/2)
            l,r=(a+h,a+t) if not reverse else (b-t,b-h)
            n=max(1,(r-l).__ceil__())
            step=(r-l)/n
            ans.extend((l+i*step,l+(i+1)*step) for i in range(n))
            h*=2
    return sorted(ans)


def geometry():
    counter=0
    for l,bw,bits in product((Q(0),Q(1,1024),Q(13,5)),
                             (Q(1,2**100),Q(13,20),Q(1),Q(363,17)),
                             (4,30,110,200)):
        h=l+bw; d=Q(1,2**bits); xs=panels(l,h,d)
        if h-l<=2*d:
            assert not xs
            continue
        assert xs[0][0]==l+d and xs[-1][1]==h-d
        assert all(e==f for (_,e),(f,_) in zip(xs,xs[1:]))
        for u,v in xs:
            r=(v-u)/2; c=(u+v)/2
            assert 0<2*r<=1
            assert l<=c-2*r and c+2*r<=h and c-2*r>=d/2
            counter+=1
    return counter


def normalized_quad(a,k,b,s):
    """Independent numerical comparison, not the certified Taylor algorithm."""
    m=mp.mpf(k)/2
    gam=m-a
    st=S(a,k,b,s)
    F0=F(st,gam,b,s)
    # Integrate in x=z^2, removing the endpoint square-root behavior.
    def v(z):
        if not z:
            return 0 if a==1 else 2*mp.exp(-normalized(0,st,gam,b,s))
        x=z*z
        return 2*z*mp.exp(-normalized(x,st,gam,b,s))*wt(x,a)
    h=mp.sqrt(st)
    ts=sorted({mp.mpf(0),mp.mpf(1),mp.mpf(4),h,mp.sqrt(35)})
    assert ts[-1]==mp.sqrt(35)
    J=mp.quadts(v,ts)
    return (a-m)*mp.log(b)+b-F0+mp.log(J)


def gamma_reference():
    a0, a1=mp.mpf(1)/2, mp.mpf(1)
    cnt=0
    for a,k,bc in product((a0,a1),(1,2,3,8),(0.05,0.5,3.0)):
        b=mp.mpf(bc)
        m=mp.mpf(k)/2
        ref=(a-m)*mp.log(b)+mp.loggamma(a)+mp.log(mp.hyperu(a,a+1-m,b))
        x=normalized_quad(a,k,b,mp.mpf(0))
        assert abs(ref-x)<mp.mpf("1e-55")
        cnt+=1
    return cnt


def normal_laplace():
    cnt=0
    phi=lambda x: mp.erfc(-x/mp.sqrt(2))/2
    for beta, yy in product(("0.02","0.25","1.1","9"),("0","0.5","3","12")):
        b,y=mp.mpf(beta),mp.mpf(yy)
        u=mp.sqrt(2)
        p=u/2*mp.exp(b)*(
            mp.exp(-u*y)*phi(y/mp.sqrt(b)-u*mp.sqrt(b))+
            mp.exp(u*y)*phi(-y/mp.sqrt(b)-u*mp.sqrt(b)))
        v=normalized_quad(mp.mpf(1),1,b,y*y/2)-mp.log(2*mp.pi)/2
        assert abs(v-mp.log(p))<mp.mpf("1e-52")
        cnt+=1
    return cnt


def disks():
    scales = [
        (mp.mpf("0.3"), mp.mpf("0.04"), 1),
        (mp.mpf(2)**-72, mp.mpf(2)**76, 31),
        (mp.mpf(2)**70, mp.mpf(2)**-37, 3),
        (mp.mpf(2)**-36, mp.mpf(0), 1),
        (mp.mpf(2)**-54, mp.mpf(2)**-76, 2**45),
        (mp.mpf(2)**31, mp.mpf(2)**93, 2**25),
        (mp.mpf(2)**-32, mp.mpf(2)**-75, 2**29)
    ]
    checks=0; boundary=0
    for a,(b,s,k) in product((mp.mpf(1)/2,mp.mpf(1)),scales):
        gam=mp.mpf(k)/2-a
        x0=S(a,k,b,s)
        if not x0:
            assert b+gam-s/b>=0
            boundary+=1
        else:
            v=b*mp.exp(x0)
            assert abs(v*v+gam*v-s)<mp.mpf("1e-90")*(v*v+abs(gam*v)+s+1)
        # Trial centers on both sides and extreme endpoint/interior widths.
        bb=b*mp.exp(x0); ss=s/b*mp.exp(-x0)
        dx=min(mp.mpf(1)/10, 1/mp.sqrt(1+bb+ss), 1/(1+abs(bb-ss+gam)))
        for j in range(1,13):
            c=x0+j*dx/2
            R=min(dx, c/2, mp.mpf(1))
            G=lambda x: normalized(x,x0,gam,b,s)
            K=max(mp.mpf(1),G(c-R),G(c+R))
            A=b*mp.exp(c); B=(s/b)*mp.exp(-c)
            assert abs(A-B+gam)*R <= K+mp.eps
            assert (A+B)*R*R <= 2*K+mp.eps
            for j0 in range(12):
                z=R*mp.exp(2j*mp.pi*j0/12)
                val=abs(G(c+z)-G(c))
                assert val<=(1+mp.e)*K+mp.mpf("1e-80")
                assert abs(wt(c+z,a)) <= 2/mp.sqrt(min(mp.mpf(1), c-R))*2
                checks+=1
    assert boundary
    return checks,boundary


if __name__=="__main__":
    print("rational panel geometry",geometry())
    print("confluent-U zero-radius comparisons",gamma_reference())
    print("normal--Laplace comparisons",normal_laplace())
    print("normalized convex energy and complex disks",disks())
