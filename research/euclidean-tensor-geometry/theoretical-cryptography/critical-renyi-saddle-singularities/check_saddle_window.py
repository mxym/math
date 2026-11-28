#!/usr/bin/env python3
"""Numerical replay of two finite laws; the analytic proof supplies global bounds."""
from decimal import Decimal as D, getcontext
from math import exp, fsum, lgamma, log, sqrt, ceil

def binomial_part(n,p,alpha):
    v=p*(1-p)
    m=n*p
    radius=ceil(14*sqrt(n*v))
    normalizer=fsum(exp(-(j-m)**2/(2*n*v))
                    for j in range(int(m)-radius,int(m)+radius+2))
    ell=lgamma(n+1)
    ll=log(p); rr=log(1-p)
    logz=log(normalizer)
    logs=[alpha*(ell-lgamma(k+1)-lgamma(n-k+1)+k*ll+(n-k)*rr)
          +(alpha-1)*(logz+(k-m)**2/(2*n*v)) for k in range(n+1)]
    hi=max(logs)
    return exp(hi)*fsum(exp(x-hi) for x in logs)


trials=0
for p in (1/8,1/5,1/4):
    c=(1-2*p)/(2*log((1-p)/p))
    v=p*(1-p)
    a=c/(c-v)
    w=(1-2*p)**2/(2*v*a)
    for s in (-4,0,3):
        limit=1+exp(s*w)
        e1=abs(binomial_part(2048,p,a+s/2048)/limit-1)
        e2=abs(binomial_part(32768,p,a+s/32768)/limit-1)
        assert e2<0.012 and e2<e1/3
        trials+=1


getcontext().prec=82
one=D(1)
eps=one/1000
gamma=one/4

def solve(a,b):
    w=[list(r)+[z] for r,z in zip(a,b)]
    n=len(b)
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(w[j][i]))
        assert w[k][i]!=0
        w[i],w[k]=w[k],w[i]
        w[i]=[u/w[i][i] for u in w[i]]
        for j in range(n):
            if i!=j:
                v=w[j][i]
                w[j]=[z-v*t for z,t in zip(w[j],w[i])]
    return [r[-1] for r in w]

def falling(n,k):
    z=1
    for u in range(k):
        z*=n-u
    return z

def power(x,k):
    return x**k if k else one

# A quartic contact at t=1 (and -1). The radial Hermite part alone is
# sufficient in one dimension here, since each nonzero sphere is a pair.
P=[one]+solve([[D(falling(i,j)) for i in range(1,5)] for j in range(4)],
              [gamma.exp()-one]+[gamma**j*gamma.exp() for j in range(1,4)])
pi=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628')
vsmall=one/2
norm=(2*pi).sqrt()
normsmall=(2*pi*vsmall).sqrt()
def density(x):
    # Recursion for derivatives of a Gaussian with sign (-D)^j.
    h=[one,x/vsmall]
    for j in range(1,8):
        h.append((x*h[-1]-j*h[-2])/vsmall)
    return ((1-eps)*(-x*x/2).exp()/norm
            +eps*sum(a*h[2*j] for j,a in enumerate(P))
                 *(-x*x/(2*vsmall)).exp()/normsmall)

L=128
grid=[D(j)/8 for j in range(L+1)]
masses=[density(x)/8*(1 if j==0 else 2) for j,x in enumerate(grid)]
assert min(masses)>0
nodes=tuple(D(j) for j in range(1,8))

def features(x):
    e=x.exp()
    em=(-x).exp()
    return [one,x*x]+[(e+(-1)**i*em)*power(x,i)/2 for i in range(5)]

def targetv():
    # (d/du)(1-exp(-gamma*u)*P(u)) at u=0.
    return one-2*eps*(gamma-P[1])

def gaussian_derivatives(t,m):
    h=[one,t]
    for i in range(1,m):
        h.append(t*h[-1]+i*h[-2])
    return [z*(t*t/2).exp() for z in h]

# The first four contact jets equal the Gaussian ones. The fifth row
# [order four] is computed from M(t)=e^(t^2/2)*(1-eps*U(t)).
p4=4*3*2*P[4]
# At u=1 the lower-order differences vanish; fourth derivative in t
# equals 2^4 times the fourth derivative in u.
U_t4=16*(gamma**4-(-gamma).exp()*p4)
g=gaussian_derivatives(one,4)
rhs=[one,targetv()]+g[:4]+[g[4]-eps*g[0]*U_t4]
H=list(zip(*(features(x) for x in grid)))
change=solve(list(zip(*(features(x) for x in nodes))),
             [w-sum(a*z for a,z in zip(row,masses)) for w,row in zip(rhs,H)])
for x,z in zip(nodes,change):
    j=int(x*8)
    assert abs(z)<masses[j]/(10**20)
    masses[j]+=z
assert min(masses)>0
assert all(abs(w-sum(a*z for a,z in zip(row,masses)))<D('1e-69')
           for w,row in zip(rhs,H))

def deficit(t):
    return one-(-t*t/2).exp()*sum(z*((t*x).exp()+(-t*x).exp())/2
                                   for x,z in zip(grid,masses))
panels=0
for i in range(-256,257):
    t=D(i)/16
    u=deficit(t)
    if t in (-one,D(0),one):
        assert abs(u)<D('1e-69')
    else:
        assert u>0
        panels+=1

c4=eps*U_t4/D(24)
assert c4>0
assert abs(deficit(one+D('0.00001'))/D('0.00001')**4/c4-one)<D('0.0001')
assert abs(deficit(one-D('0.00001'))/D('0.00001')**4/c4-one)<D('0.0001')
print("Bernoulli order windows / positive atoms / matched rows / positive tilt panels:",
      trials,2*L+1,len(rhs),panels)
