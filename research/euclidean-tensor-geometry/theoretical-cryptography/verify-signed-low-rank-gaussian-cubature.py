#!/usr/bin/env python3
"""Finite exact/algebraic and high-precision checks for signed Gaussian cubature."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from math import prod
getcontext().prec=75
PI=D('3.14159265358979323846264338327950288419716939937510582097494459230781640628620899')
TOL=D('2e-54')

def dec(a):
    if isinstance(a,F):return D(a.numerator)/a.denominator
    return D(a)

def e(a):return (-PI*a).exp()

def cis(a):
    a=2*PI*(a-a.to_integral_value(rounding='ROUND_HALF_EVEN'))
    x,y=a,D(1);u,v=x,y
    for j in range(1, ninety):
        x*=-a*a/D((2*j)*(2*j+1))
        y*=-a*a/D((2*j)*(2*j-1))
        u+=x;v+=y
    return v,u
ninety=90

def add(x,y):return x[0]+y[0],x[1]+y[1]

def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def scale(a,x):return a*x[0],a*x[1]

def sumphase(xs):
    out=(D(0),D(0))
    for a,t in xs:out=add(out,scale(a,cis(t)))
    return out

def close(a,b,scale=D(1)):
    assert max(abs(x-y) for x,y in zip(a,b))<=TOL*max(scale,D(1)),(a,b)

def alias_checks():
    count=0
    for h,y,z in product((1,2,3,5),(F(-17,5),F(-1,7),F(1,2),F(11,4)),
                         (F(-7,3),0,F(2,11),F(13,6))):
        y,z=dec(y),dec(z)
        H=D(h)
        # A single W atom. Positive directions use real-space periodization.
        P=scale(1/H,sumphase((e((D(k)/H)**2),y*D(k)/H)
                                for k in range(-12*h,12*h+1)))
        Q=sum(e((y-D(k)*H)**2) for k in range(-30,31))
        close(P,(Q,D(0)))
        # Negative directions are a translated real Gaussian in the quadrature.
        # Normalize by exp(pi z^2) so the Fourier alias comparison is relative.
        R=sum(e((D(k)/H-z)**2) for k in range(-14*h,14*h+1))/H
        Z=sumphase((e((D(k)*H)**2),-D(k)*H*z) for k in range(-22,23))
        close((R,D(0)),Z)
        close(scale(R,P),scale(Q,Z))
        count+=1
    return count

def theta_rows(d,c):
    lo=int(c.to_integral_value(rounding='ROUND_HALF_EVEN'))
    return [(D(j)+lo-c,e(d*(D(j)+lo-c)**2)) for j in range(-34,35)]

def one_site(d,c,s,l):
    rows=theta_rows(d,c)
    denom=sum(w for _,w in rows)
    return scale(1/denom,sumphase((w*e(-2*l*x),s*x) for x,w in rows))

def factor_checks():
    count=0
    for vals in ((F(1,4),2,F(1,6),F(-11,4),F(1,3),F(-2,5),F(1,3),F(2,3)),
                 (1,1,F(1,2),F(1,2),F(2,7),F(1,2),F(2,5),F(-1,2)),
                 (7,F(1,5),F(-3,4),0,F(-3,4),F(1,10),F(2,3),F(1,4)),
                 (32,3,F(327,13),F(1,2),F(-3,4),F(2,5),F(7,10),F(7,12)),
                 (F(1,8),5,0,F(-5,4),F(2,3),F(3,4),F(1,10),F(3,5))):
        d1,d2,c1,c2,u1,u2,w1,w2=map(dec,vals)
        ds,cs,us,ws=(d1,d2),(c1,c2),(u1,u2),(w1,w2)
        S=1-sum(w*w/d for w,d in zip(ws,ds))
        C=sum(u*w/d for u,w,d in zip(us,ws,ds))
        assert S>0
        for t,v,bp,bm in product(map(dec,(F(-2,3),0,F(3,7))),
                       map(dec,(F(-3,4),0,F(11,18))),map(dec,(0,F(-2,5))),
                       map(dec,(F(1,4),))):
            exact=scale(e(t*t+v*v+2*v*bm),cis(-t*bp))
            shifted=scale(e(t*t+v*v*S+2*v*bm),cis(t*(C*v-bp)))
            for d,c,u,w in zip(ds,cs,us,ws):
                exact=mul(exact,one_site(d,c,t*u,v*w))
                alpha=v*w/d
                ratio=sum(z for _,z in theta_rows(d,c+alpha))/sum(z for _,z in theta_rows(d,c))
                shifted=mul(shifted,scale(ratio,one_site(d,c+alpha,t*u,D(0))))
            close(exact,shifted,max(abs(z) for z in exact))
            count+=1
    return count

def mean_checks():
    n=0
    for d,c,step in product(map(dec,(F(1,4),1,2,9,64)),
                            map(dec,(F(-7,5),F(-1,2),0,F(1,19),F(3,2),F(20,3))),
                            map(dec,(F(-3,7),F(1,6),F(5,4)))):
        rows=theta_rows(d,c)
        z=sum(w for _,w in rows)
        mom=sum(x*w for x,w in rows)/z
        assert abs(mom)<=D('0.5')+TOL
        ratio=sum(w for _,w in theta_rows(d,c+step))/z
        assert e(d*abs(step))<=ratio+TOL*max(ratio,D(1))
        assert ratio<=e(-d*abs(step))+TOL*max(ratio,D(1))
        n+=1
    return n

def metric_charts():
    n=0
    for ds in product((F(1,2),F(2,3),F(7,5)),repeat=3):
        V=((1,1,0),(1,0,1))
        G=tuple(tuple(sum(F(x*y,d) for x,y,d in zip(a,b,ds)) for a in V) for b in V)
        vs=((F(1),F(0)),(-G[0][1]/G[0][0],F(1)))
        def gv(v):return tuple(sum(x*y for x,y in zip(r,v)) for r in G)
        def qs(v,w):return sum(x*y for x,y in zip(v,gv(w)))
        assert qs(vs[0],vs[1])==0
        ns=[qs(v,v) for v in vs]
        for lam in ((F(2,3),F(-5,7)),(F(3,8),F(-3,4))):
            M=tuple(tuple(sum(s*v[i]*v[j]/h for s,v,h in zip(lam,vs,ns))
                                       for j in range(2)) for i in range(2))
            for v,s in zip(vs,lam):
                assert tuple(sum(x*y for x,y in zip(r,gv(v))) for r in M)==tuple(s*x for x in v)
            S=1+lam[1]
            assert 0<S<1
            z=[tuple(sum(c*V[i][j] for i,c in enumerate(v)) for j in range(3)) for v in vs]
            B1=tuple(tuple(sum(V[i][j]*M[i][h]*V[h][k] for i,h in product(range(2),repeat=2))
                           for k in range(3)) for j in range(3))
            B2=tuple(tuple(sum(lam[i]*z[i][j]*z[i][k]/ns[i] for i in range(2))
                           for k in range(3)) for j in range(3))
            assert B1==B2
            assert sum(z[0][i]*z[1][i]/ds[i] for i in range(3))==0
            n+=1
    return n

if __name__=="__main__":
    print("PASS: mixed aliases, mixed one-site factorization, mean/Lipschitz, signed metric charts:",
          alias_checks(),factor_checks(),mean_checks(),metric_charts())
