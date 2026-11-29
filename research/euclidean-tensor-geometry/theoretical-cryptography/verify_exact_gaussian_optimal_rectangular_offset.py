#!/usr/bin/env python3
"""Numerical finite checks for the abstract Gaussian-width proof, not a sampler."""
from collections import defaultdict
from math import cos, exp, floor, log, pi, sqrt
import cmath

def phi(z, eta, R):
    zz=z-1.5j
    w=cmath.exp(pi*zz/3)
    def fac(u):
        return ((u-1j)/(u-1j+eta))*((u+1j)/(u+1j+eta))
    return 1j*cmath.tanh(pi*zz/6)*fac(w)*fac(1/w)*cos(1.5/R)/cmath.cosh(zz/R)

eta,R,L=0.016,13.0,128
a=2-sqrt(3)
assert abs(phi(1j,eta,R).imag)<1e-12 and 0.24<phi(1j,eta,R).real<a
assert abs(phi(0,eta,R))<1e-13 and abs(phi(3j,eta,R))<1e-13
reflection_count=0
for u in range(-28,29):
    for h in range(13):
        z=u/3+1j*h/4
        s=phi(z,eta,R)
        assert abs(s)<=1+1e-13
        assert abs(phi(z.conjugate()+3j,eta,R)+s.conjugate())<1e-13
        assert abs(phi(-z.conjugate(),eta,R)-s.conjugate())<1e-13
        reflection_count+=1

def FFT(values, inverse=False):
    v=list(map(complex,values))
    n=len(v)
    j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:
            j^=bit
            bit>>=1
        j^=bit
        if i<j:
            v[i],v[j]=v[j],v[i]
    h=2
    while h<=n:
        w=cmath.exp((2j*pi/h)*(1 if inverse else -1))
        for i in range(0,n,h):
            z=1+0j
            for j in range(h//2):
                lo=v[i+j]
                hi=z*v[i+j+h//2]
                v[i+j]=lo+hi
                v[i+j+h//2]=lo-hi
                z*=w
        h*=2
    return v

# Finite Fourier example: periodize a decaying analytic function first.
NN,MM=32768,11000
samples=[]
for j in range(NN):
    x=L*(j if j<NN//2 else j-NN)/NN
    samples.append(sum(phi(x+b*L,eta,R) for b in range(-4,5)))
coef=FFT(samples)
c={k:(coef[k].real/NN)*(1-k/(MM+1)) for k in range(1,MM+1)}
assert max(abs(coef[k].imag/NN) for k in range(1,MM+1))<2e-10

def fejer_at_height(c, y):
    return sum(v*(exp(-2*pi*y*k/L)-exp(-2*pi*(3-y)*k/L)) for k,v in c.items())

c[L]-=fejer_at_height(c,0)/(1-exp(-6*pi))
assert abs(fejer_at_height(c,0))<2e-13
coeff=[0j]*NN
for k,v in c.items():
    coeff[k]+=v
    coeff[-k]-=exp(-6*pi*k/L)*v
bottom=FFT(coeff,inverse=True)
norm=max(map(abs,bottom))
assert norm<1.03
assert fejer_at_height(c,1)/(1.03*max(1,norm))>0.23

# A low-complexity two-band input checks the exact-restoration matrix.
# It is for a comfortable offset and does not estimate the optimal threshold.
tau=log(2)/(2*pi)
def damp0(k):
    return exp(-6*pi*k*tau)
ratio=(1-damp0(1))/(1-damp0(3))
aa={1:1.0,3:-ratio}
norm_bound=sum(abs(w)*(1+damp0(k)) for k,w in aa.items())
amp=sum(w*(exp(-2*pi*k*tau)-exp(-4*pi*k*tau)) for k,w in aa.items())/norm_bound
delta=.46
alpha=3*delta
rr=exp(-pi*alpha)/amp
assert 0<rr<.5
aa={k:-rr*w/norm_bound for k,w in aa.items()}
F={k:w for k,w in aa.items()}
F.update({-k:-w*damp0(k) for k,w in aa.items()})
assert abs(sum(F.values()))<1e-15
assert abs(sum(w*exp(-2*pi*k*tau) for k,w in F.items())+exp(-pi*alpha))<1e-15
M=8
polys={1:F}
for m in range(2,M+1):
    p=defaultdict(float)
    for i,v in polys[m-1].items():
        for j,w in F.items():
            p[i+j]+=v*w
    polys[m]=p

def make_pair(coeff,lamb,mu,omega):
    return [(coeff,lamb,0.),(-coeff,mu,omega*(lamb*lamb-mu*mu))]

def first_terms(D,A,cc,omega,weights):
    terms=[]
    for k,w in weights.items():
        lamb=cc+k*tau/D
        terms+=make_pair(2*w,lamb,lamb-A,omega)
    return terms

def b_row(D,j,ts):
    scale=int(j==1)
    return sum(w*.5*(exp(-pi*(D*((j-lamb)**2-scale)+damp))
                    +exp(-pi*(D*((j+lamb)**2-scale)+damp)))
               for w,lamb,damp in ts)

def b_eval(ts,x):
    return sum(w*exp(-pi*d)*cos(2*pi*lamb*x) for w,lamb,d in ts)

def solve(M,b):
    N=len(b)
    Q=[list(r)+[t] for r,t in zip(M,b)]
    for j in range(N):
        m=max(range(j,N),key=lambda i:abs(Q[i][j]))
        Q[j],Q[m]=Q[m],Q[j]
        a=Q[j][j]
        assert abs(a)>1e-10
        Q[j]=[v/a for v in Q[j]]
        for i in range(N):
            if i!=j and Q[i][j]!=0:
                m=Q[i][j]
                Q[i]=[p-m*q for p,q in zip(Q[i],Q[j])]
    return [r[-1] for r in Q]

alias_count,row_count,pos_count=0,0,0
past=None
for D in (80.,200.,800.,4000.,32000.):
    A=4-alpha/D
    cc=A/2
    omega=(1-1/A)*D
    first=first_terms(D,A,cc,omega,aa)
    second=first_terms(D,A,cc,omega,{1:1.})
    base=[(1.,0.,0.)]+first
    for m in range(2,M+1):
        for k,w in polys[m].items():
            lamb=m*cc+k*tau/D
            j=floor(lamb/A+.5)
            mu=lamb-j*A
            pair=make_pair(2*w,lamb,mu,omega)
            assert abs((lamb-mu)/A-j)<2e-15
            assert pair[1][2]>=4*D
            # Verify the alias equality at sample sites after exact cancellation
            # of the Gaussian damping in the exponents (no tiny-number division).
            assert abs(omega*mu*mu+pair[1][2]-omega*lamb*lamb)<5e-10*D
            for z in (-5,-2,0,1,5):
                assert abs(cos(2*pi*lamb*z/A)-cos(2*pi*mu*z/A))<8e-14
                alias_count+=1
            base+=pair
    J=2*M+6
    cols=[first,second]+[make_pair(2.,j,j-A,omega) for j in range(3,J+1)]
    B=[[b_row(D,j,col) for col in cols] for j in range(1,J+1)]
    f=[b_row(D,j,base) for j in range(1,J+1)]
    cuts=solve(B,[-y for y in f])
    solved=base[:]
    for a0,col in zip(cuts,cols):
        solved += [(a0*w,l,d) for w,l,d in col]
    for j in range(1,J+1):
        assert abs(b_row(D,j,solved))<1e-12
        row_count+=1
    bound=sum(abs(z) for z in cuts)
    if past is not None:
        assert bound<past*.65
    past=bound
    P0=(1-rr)/(1+rr)
    assert 2*rr**(M+1)/(1-rr)<P0/4
    for m in range(-80,81):
        for l in range(11):
            x=D*m/17+l/(11*cc)
            assert b_eval(solved,x)>P0/2
            pos_count+=1
assert past<.001
print("PASS reflections / Fourier coefficients / alias phases / corrected rows / positivity grid:",
      reflection_count,MM,alias_count,row_count,pos_count)
