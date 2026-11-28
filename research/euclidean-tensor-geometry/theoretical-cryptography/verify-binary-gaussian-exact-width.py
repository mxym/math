"""Exact coefficient checks and finite central-threshold precalculations."""
from fractions import Fraction as F
from math import factorial
import sympy as S
import mpmath as mp

y,c,u,G,x=S.symbols("y c u G x")
shape=S.sinh(G*y)/G * S.exp(-c*y-S.pi*u*y*y)
p=S.Poly(S.series(shape,y,0,6).removeO().expand(),y)
coeff=lambda k:S.expand(p.nth(k)*factorial(k))
assert coeff(0)==0 and coeff(1)==1 and coeff(2)==-2*c
assert coeff(3)==3*c*c-6*S.pi*u+G*G
assert coeff(4)==-4*c**3+24*S.pi*c*u-4*c*G*G

half=x+S.Rational(1,2)
assert S.expand(S.bernoulli(2,half))==x*x-S.Rational(1,12)
assert S.expand(S.bernoulli(3,half))==x**3-x/4
assert S.expand(S.bernoulli(4,half))==x**4-x*x/2+S.Rational(7,240)
assert S.bernoulli(5,S.Rational(1,2))==0

base=-S.bernoulli(2,half)/2+c*S.bernoulli(3,half)/3
base-=S.bernoulli(4,half)*coeff(3)/24
base-=S.bernoulli(5,half)*coeff(4)/120
# Leading maximal phase: the signed linear term tilts the half-grid by -c/12.
q=S.Poly(S.expand(base.subs({x:-c/12,G:0})),c,u)
assert q.coeff_monomial(1)==S.Rational(1,24)
assert q.coeff_monomial(u)==7*S.pi/960
assert q.coeff_monomial(c*c)==-S.Rational(1,5760)

B,C,e=S.symbols("B C e", positive=True)
ratio=(1-e*u)**(-S.Rational(3,2))*S.exp(e*C/(4*S.pi))
short=S.expand(S.series(S.series(ratio,u,0,2).removeO(),C,0,2).removeO())
loss=S.Poly(S.expand(S.integrate(short,(e,0,B))/(4*S.pi)),u,C)
assert loss.coeff_monomial(1)==B/(4*S.pi)
assert loss.coeff_monomial(u)==3*B**2/(16*S.pi)
assert loss.coeff_monomial(C)==B**2/(32*S.pi**2)
b0=S.pi/6
assert S.simplify((7*S.pi/960-loss.coeff_monomial(u).subs(B,b0))*4*S.pi)==S.pi**2/120
assert S.simplify(-S.Rational(1,5760)-loss.coeff_monomial(C).subs(B,b0))==-S.Rational(1,960)
r_log_deriv=1/c-c/(4*S.sinh(c/2)**2)
r_small=S.series(r_log_deriv,c,0,6).removeO()
assert r_small.coeff(c,1)==S.Rational(1,12)
assert r_small.coeff(c,3)==-S.Rational(1,240)
assert all(F(2**(2*j+1),factorial(2*j+2))<=F(1,3**j) for j in range(30))

mp.mp.dps=70
def finite_central(t,m,side):
    b0=mp.pi/6
    b2=mp.pi**2/120+mp.mpf(side)/30
    v=t*t+b0+b2/(t*t)
    z=mp.mpf(m)/2 if m%2 else (mp.mpf(m)+1)/2
    a=(z-mp.mpf(m)/2)/v
    b=mp.exp(2*mp.pi*m*a)
    s=mp.sqrt(v)
    def hc(w):
        zw=mp.mpf(m)/2+a*w
        R=mp.sqrt(mp.pi/w)
        return (mp.erfc((zw-m)*R)-b*mp.erfc(zw*R))/2
    j=2*mp.pi*m/(v*s)*mp.exp(-mp.pi*(z-m)**2/v)
    k0=int(mp.ceil(z)); M=int(mp.ceil(13*s))+m+4
    Z=mp.fsum(mp.exp(-mp.pi*k*k/v) for k in range(-M,M+1))
    hd=mp.fsum(mp.exp(-mp.pi*(k-m)**2/v)-b*mp.exp(-mp.pi*k*k/v)
              for k in range(k0,M+1))/Z
    diff=(hc(t*t)-hd)/j*t*t
    return diff

n=0
for m in (1,2,3,6):
    for t in (24,48,96):
        for side in (-1,1):
            z=finite_central(t,m,side)
            wanted=mp.mpf(side)/(120*mp.pi)
            assert z*side>0 and abs(z-wanted)<mp.mpf("0.0004"), (t,m,side,z,wanted)
            n+=1

tail=0
for cc in [mp.mpf("0.05"),mp.mpf("0.2"),mp.mpf("0.5"),1,2,3,8,30,120]:
    cc=mp.mpf(cc)
    a0=1/cc-1/mp.expm1(cc)
    assert 0<a0<1
    geom=cc**2*mp.exp(-cc*a0)*(a0/(1-mp.exp(-cc))
                             +mp.exp(-cc)/(1-mp.exp(-cc))**2)
    r=cc/(1-mp.exp(-cc))*mp.exp(-1+cc/mp.expm1(cc))
    assert abs(r-geom)<mp.mpf("1e-65") and mp.log(r)<cc*cc/24
    tail+=1
print("PASS exact local coefficients, central numerical checks, exponential-tail maximizers:",
      5+4+3+5+30,n,tail)
