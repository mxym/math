"""Artificial checks of the contour, spline, and positivity lemmas; no inputs."""
from fractions import Fraction as Q
from math import comb, factorial
import mpmath as mp

def spline(m,r,x):
    n=m-1-r
    return sum((-1)**j*comb(m,j)*max(Q(0),x+Q(m,2)-j)**n
               for j in range(m+1))/factorial(n)

checks=0
for k in range(1,13):
    m=k+2
    for j in range(-2*m,2*m+1):
        x=Q(j,4)
        for r in range(k+1):
            v=spline(m,r,x)
            assert abs(v)<=2**r
            if r==0:
                assert v>=0
            assert sum(spline(m,r,x-l) for l in range(-2*m,2*m+1))==(1 if r==0 else 0)
            checks+=1
    # Expanding the correction uses this exact binomial multiplicity.
    for d in range(1,k+1):
        z=Q(3,7)
        assert 2+sum(comb(d,r)*z**r for r in range(1,d+1))==1+(1+z)**d

# The positivity comparison can use pi>3, log(1+2/pi)<1,
# 4/(1-exp(-pi*Delta))<5, and sqrt(Delta)<=exp(Delta/2).
mp.mp.dps=48
positive=0
for k in range(1,301):
    D=k+2
    bound=4*mp.sqrt(D)*mp.exp(-3*mp.pi*D/4)*(1+2/mp.pi)**k/(1-mp.exp(-mp.pi*D))
    assert 0<bound<5*mp.exp(-mp.mpf(3)*D/4)<1
    positive+=1

def gt(x,t):
    return mp.exp(-mp.pi*x*x/(t*t))/t

def normalized_at_first(x,t,lam,w):
    U=-1j*w*t*t
    return mp.exp(-mp.pi*w*w*t*t)*mp.quad(
        lambda z:mp.exp(lam*(z-U))*gt(x+z,t),[0,U])

def normalized_at_second(x,t,l1,l2,w):
    U=-1j*w*t*t
    def K(z):
        return (mp.exp(l2*(z-U))-mp.exp(l1*(z-U)))/(l1-l2)
    return mp.exp(-mp.pi*w*w*t*t)*mp.quad(
        lambda z:K(z)*gt(x+z,t),[0,U])

cont=0
for t in (mp.mpf("0.5"),mp.mpf("0.9"),mp.mpf("1.7")):
    for w in (mp.mpf("0.5"),mp.mpf("1"),mp.mpf("-2")):
        # Projected centers need not be integers, but their products with w are.
        h1,h2=-1/w,2/w
        a,b=2*mp.pi*h1/(t*t),2*mp.pi*h2/(t*t)
        for x in (-mp.mpf("0.8"),mp.mpf("0"),mp.mpf("1.1")):
            g=gt(x,t)
            z1=normalized_at_first(x,t,a,w)
            z2=normalized_at_first(x,t,b,w)
            zr=normalized_at_second(x,t,a,b,w)
            side=1 if x>=h1 else -1
            real_tilt=-side*g*mp.quad(
                lambda u:mp.exp(-mp.pi*(u*u+2*abs(x-h1)*u)/(t*t))*
                    (mp.exp(2j*mp.pi*w*(x+side*u))-mp.exp(-mp.pi*w*w*t*t)),
                  [0,mp.inf])
            assert abs(z1-real_tilt)<mp.mpf("1e-40")
            assert abs(zr-(z2-z1)/(a-b))<mp.mpf("1e-40")
            assert abs(z1)<=g/(mp.pi*abs(w)) and abs(zr)<=g/(mp.pi*abs(w))**2
            cont+=1

# The one-dimensional factors appear simultaneously at every center for a
# fixed sample point; Fourier weights have their exact row-mass normalization.
rows=0
for t in (mp.mpf("0.75"),mp.mpf("1.25"),mp.mpf("4")):
    D=5
    sv=t*t+D
    mult=mp.fsum(mp.exp(-mp.pi*sv*k*k) for k in range(-10,11))
    for x in (mp.mpf("0"),mp.mpf("0.4"),mp.mpf("2.1")):
        raw=mp.fsum(gt(j-x,mp.sqrt(D)) for j in range(-40,41))/mult
        residual=mp.fsum(mp.exp(-mp.pi*D*k*k)*
                        (mp.exp(-mp.pi*t*t*k*k)-mp.cos(2*mp.pi*k*x))
                                for k in range(-10,11) if k)/mult
        assert abs(raw+residual-1)<mp.mpf("1e-44")
        rows+=1


geo=0
from itertools import product
for v in (2,3,5):
    A=list(product(range(v),repeat=2))
    diam2=2*(v-1)**2
    for a,b in product(range(-7,8),repeat=2):
        norm2=a*a+b*b
        if not norm2:continue
        m=len({a*x+b*y for x,y in A})
        assert (m-1)**2<=diam2*norm2
        # Exact first part of the geometric domination if Delta>=a0*M_A.
        a0=Q(4); delta=Q(4*(m+2))  # conservative even without sqrt(norm2)
        assert Q((m+2)**2,1)/delta<=delta*norm2/(a0*a0)
        geo+=1

print("PASS spline identities, positivity ratios, vertical contours, exact-row sanity:",
      checks,positive,cont,rows,geo)
