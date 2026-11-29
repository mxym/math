#!/usr/bin/env python3
"""Finite forward probability and tilted local-limit normalization checks."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import exp, lgamma, log, pi, sqrt
from random import Random

rng=Random(0x10FA57)
def hashrow(A,x):
    return sum(((a&x).bit_count()&1)<<j for j,a in enumerate(A))
def H(A,p):
    v=defaultdict(F)
    for x,w in p.items(): v[hashrow(A,x)]+=w
    return v
def TV(p,q,B,M):
    return sum(abs(prod(p[i] for i in y)-prod(q[i] for i in y))
               for y in product(range(M),repeat=B))/2
def prod(a):
    out=F(1)
    for x in a:out*=x
    return out

finite_count=0
for m,n,B in ((2,1,4),(3,2,3),(4,2,2)):
    M=1<<n
    maps=list(product(range(1<<m),repeat=n))
    for _ in range(6):
        weights=[rng.randrange(1,31) for _ in range(1<<m)]
        p={x:F(w,sum(weights)) for x,w in enumerate(weights)}
        eps=F(rng.randrange(1,7),8)
        if all(w*M>=eps for w in p.values()):
            eps=min(p.values())*M+F(1,1000)
        heavy={x:p[x] for x in p if p[x]*M>=eps}
        light={x:p[x] for x in p if x not in heavy}
        ph=sum(heavy.values(),F(0))
        assert ph<1
        total_chi,total_pairs=F(0),0
        for A in maps:
            q=H(A,p)
            hr=H(A,heavy)
            tilde={j:hr[j]+(1-ph)/M for j in range(M)}
            chi=sum((q[j]-tilde[j])**2/tilde[j] for j in range(M))
            total_chi+=chi
            assert TV(q,tilde,B,M)**2<=B*chi
            counts=Counter(hashrow(A,x) for x in heavy)
            total_pairs+=sum(n*(n-1)//2 for n in counts.values())
            dropped=sum(n-1 for n in counts.values())
            assert dropped<=sum(n*(n-1)//2 for n in counts.values())
            finite_count+=1
        assert F(total_pairs,len(maps))==F(len(heavy)*(len(heavy)-1),2*M)
        assert total_chi/len(maps)<=M*sum(x*x for x in light.values())/(1-ph)

def tilted(p,t):
    out=[x**(1+t) for x in p]
    Z=sum(out)
    return [x/Z for x in out]

def info(p):
    return [-log(x) for x in p]

def variance(p,vs):
    a=sum(x*v for x,v in zip(p,vs))
    return sum(x*(v-a)**2 for x,v in zip(p,vs))

def logbin(m,k,p):
    return lgamma(m+1)-lgamma(k+1)-lgamma(m-k+1)+k*log(p)+(m-k)*log(1-p)

def p_for(a,h,v):
    return (v-a)/h

lattice_cases=0
for p in (.28,.37):
    beta,th0=.54,.47
    a=-log(1-p)
    h=log((1-p)/p)
    pv=tilted([1-p,p],th0)[1]
    for m in (320,1600,6400):
        k0=round(m*pv)
        for phase in (0.,.27*h,.8*h):
            L=m*a+k0*h-phase
            pt=p_for(a,h,L/m)
            th=(log(p/(1-p))-log(pt/(1-pt)))/h
            var=h*h*pt*(1-pt)
            I=-th*L/m-log((1-p)**(1+th)+p**(1+th))
            scale=beta*sqrt(2*pi*m*var)
            for k in range(k0-6,k0+7):
                U=m*a+k*h-L
                # Exact change of measure in logarithms, marks and mass.
                original=logbin(m,k,p)
                tilt=logbin(m,k,pt)
                assert abs(original-tilt+m*I-th*U)<3e-11*m
                lw=log(scale)+tilt+(1+th)*U
                predicted=log(beta*h)+(1+th0)*U
                assert abs(lw-predicted)<({320:.75,1600:.15,6400:.05}[m])
                lattice_cases+=1

nonlat_cases=0
p=[.5,1/3,1/6]
vs=info(p)
for m in (120,260,520):
    th=.45+1/(m+2)
    pt=tilted(p,th)
    avg=sum(u*v for u,v in zip(pt,vs))
    var=variance(pt,vs)
    logs=[log(x) for x in pt]
    f=[lgamma(k+1) for k in range(m+1)]
    subtotal=0.
    for i in range(m+1):
        for j in range(m-i+1):
            k=m-i-j
            u=i*vs[0]+j*vs[1]+k*vs[2]-m*avg
            if abs(u)>18:
                continue
            ex=f[m]-f[i]-f[j]-f[k]+i*logs[0]+j*logs[1]+k*logs[2]
            subtotal+=exp(ex-u*u)
    assert abs(subtotal*sqrt(2*pi*m*var)-sqrt(pi))<.055
    nonlat_cases+=1

# Direct truncated Poisson expansions vs the compensated moment formula.
moment_cases=0
theta,beta=.42,.11
for h in (.28,.6,1.):
    for phase in (0.,.22*h,.82*h):
        uu=[phase+h*k for k in range(-4,4)]
        W=[exp(-u) for u in uu]
        Lam=[beta*h*exp((1+theta)*u) for u in uu]
        for t in (0.,.45,1.,1.2):
            theory=exp(sum(l*((1+w)**t-1-t*w) for l,w in zip(Lam,W)))
            direct=exp(-t*sum(l*w for l,w in zip(Lam,W)))
            for l,w in zip(Lam,W):
                term=exp(-l)
                total=term
                for j in range(1,220):
                    term*=l*(1+w)**t/j
                    total+=term
                direct*=total
            assert abs(direct-theory)<2e-12*max(1,theory)
            if t==1:
                assert abs(theory-1)<2e-12
            moment_cases+=1

print("PASS exact seed repair / lattice / nonlattice / compensated moments:",
      finite_count,lattice_cases,nonlat_cases,moment_cases)
