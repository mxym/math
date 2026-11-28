#!/usr/bin/env python3
"""High-precision finite Fourier fixtures (Python 3 + mpmath)."""
import mpmath as m

m.mp.dps = 90
pi = m.pi
half = m.mpf("0.5")


def g(r, x):
    b = abs(m.cos(pi*r/2))
    return b*m.cosh(pi*x)/(m.sinh(pi*x)**2+b*b)


def gprime(r, x):
    b = abs(m.cos(pi*r/2))
    z = m.sinh(pi*x)
    return -pi*b*z*(z*z+2-b*b)/(z*z+b*b)**2


def constants(r):
    a = r-1
    even = 2*m.fsum(g(r, (j+half)*a) for j in range(192))
    odd = -2*m.fsum((-1)**j*gprime(r, (j+half)*a) for j in range(192))
    assert even > 0 and odd > 0
    return even, odd


def circle_spot_checks():
    count = 0
    for r in map(m.mpf, ("1.125", "1.5", "2", "3.4", "4", "4.75")):
        a = r-1
        e, o = constants(r)
        b = abs(m.cos(pi*r/2))
        last = None
        for j in range(56):
            z = m.sinh(pi*(a/2+j/19))**2
            assert z*z+6*(1-b*b)*z+b**4-2*b*b > 0
            new = gprime(r, a/2+j/19)
            assert new < 0 and (last is None or last < new)
            last = new
            count += 1
        # Pair adjacent aliases explicitly; this list is closed under reflection.
        def fold(x, alternating):
            return m.fsum(((-1)**j if alternating else 1)*g(r, abs(x+j*a))
                          for j in range(-192,192))
        assert abs(fold(a/2, True)) < m.mpf("1e-80")
        assert abs(fold(a/2, False)-e)/e < m.mpf("1e-70")
        d = m.mpf("1e-18")
        assert abs(fold(a/2-d, True)/(d*o)-1) < m.mpf("1e-30")
    return count


def theta(T, x, span=2):
    return m.fsum(m.exp(-pi*T*(x+j)**2) for j in range(-span,span+1))


def quotient(r, T, q, span=2):
    norm = theta(T,0,span)/theta(r*T,0,span)
    return [norm*theta(r*T,m.mpf(i)/q,span)/theta(T,m.mpf(i)/q,span)
            for i in range(q//2+1)]


def correction(q, z, j):
    ans = z[0]+2*m.fsum(z[i]*m.cos(2*pi*(i*j%q)/q)
                       for i in range(1,(q+1)//2))
    return (ans+(z[-1]*(-1)**j if q%2 == 0 else 0))/q


def configure(r, q, offset):
    a = r-1
    beta = 1+(q%2)
    s = m.sign(m.cos(pi*r/2))
    y = m.mpf(q%2)/2
    if (-1)**(q//2)*s == 1:
        y += 1
    e, o = constants(r)
    pol = e if beta == 1 else o*y
    xc = 2/pi*m.log(2*m.cosh(pi*y)/(m.sqrt(a)*pol))
    xi = xc+offset
    start = m.mpf(q)/a
    T = m.findroot(lambda T: q-a*T-(2*beta-1)*m.log(T)/pi-xi,
                   (start-5, start-2))
    assert T>10 and s*(-1)**int(q/2-y)==-1
    return T, y, xc, xi, pol, beta


def window_checks():
    cases=entries=0
    for r in map(m.mpf, ("1.5", "2", "3.4", "4")):
        for q in (52,53,54,55):
            for gap in (-1,1):
                T,y,_,_,_,_ = configure(r,q,gap)
                z=quotient(r,T,q)
                z_wide=quotient(r,T,q,4)
                assert max(abs(x-y) for x,y in zip(z,z_wide))<m.mpf("1e-70")
                if gap<0:
                    values=[correction(q,z,j) for j in range(q//2+1)]
                    assert min(values)>m.mpf("1e-60")
                    assert abs(values[0]+2*sum(values[1:(q+1)//2])+
                               (values[-1] if q%2==0 else 0)-1)<m.mpf("1e-70")
                    entries+=len(values)
                else:
                    assert correction(q,z,int(q/2-y))<-m.mpf("1e-60")
                    entries+=1
                cases+=1
    return cases,entries


def near_limit_profile():
    r=m.mpf(2)
    checked=0
    for q in (100,101,102,103,140,141,142,143):
        T,y,xc,xi,pol,beta=configure(r,q,1)
        z=quotient(r,T,q)
        output=correction(q,z,int(q/2-y))*T**beta*m.exp(pi*(r-1)*T/4)
        core=2*m.exp(-pi*xi/2)*m.cosh(pi*y)/m.sqrt(r-1)
        assert abs(output-(core-pol)) < m.mpf("0.15")*(core+pol)
        checked+=1
    return checked


def coarse_examples():
    checked=0
    for q in (1,2,15,16,75,76):
        z=quotient(m.mpf(2),m.mpf(48),q)
        c=[correction(q,z,j) for j in range(q//2+1)]
        if q<48:
            assert min(c)>0
        else:
            assert min(c)<0
        checked+=len(c)
    return checked


if __name__ == "__main__":
    print("convex pole and antisymmetric folds:",circle_spot_checks())
    print("critical windows / Fourier coefficients:",window_checks())
    print("normalized profile comparisons:",near_limit_profile())
    print("coarse regime coefficients:",coarse_examples())
