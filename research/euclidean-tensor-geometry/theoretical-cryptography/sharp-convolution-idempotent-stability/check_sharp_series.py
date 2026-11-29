from fractions import Fraction as F
from math import comb

def calculate(M,p):
    d=(4*p-2*p*p)*(1-F(1,M))
    h=2*p**3-p**4
    z=(p-p*p)**2-(p-p*p)
    other=p-2*p*p
    assert h>0 and other>0 and z+h/M<0
    delta=2*p-4*p*p+2*h*(1-F(1,M))
    return d,delta,(h,z,other)

def convolution(a,b,M):
    C=[F(0)]*(2*M)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: C[((i//M)^(j//M))*M+((i%M+j%M)%M)]+=x*y
    return tuple(C)
def plus(a,b,k=1): return tuple(x+k*y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def norm(a): return sum(map(abs,a))
def witness(M,p):
    I=(F(1),)+(F(0),)*(2*M-1)
    U=(F(1,M),)*M+(F(0),)*M
    V=U[M:]+U[:M]
    mu=plus(plus(scale(1-2*p+p*p,U),I,p-p*p),V,p)
    return I,U,V,mu

checks=spectra=0
for M in (3,4,7,11):
    for k in (7,9,11):
        p=F(1,1<<k)
        I,U,V,mu=witness(M,p)
        mu2=convolution(mu,mu,M)
        D=plus(mu2,mu,-1)
        d,delta,(h,z,other)=calculate(M,p)
        assert norm(plus(mu,U,-1))==d and norm(D)==delta
        assert D==plus(plus(scale(h,U),I,z),V,other)
        assert sum(mu)==1 and all(x>=0 for x in mu) and d<F(1,8)
        assert {g for g in range(2*M) if norm(tuple(
               mu[(((i//M)^(g//M))*M)+((i%M-g%M)%M)]-mu[i] for i in range(2*M)))<1}==set(range(M))
        checks+=1
        # Truncated central binomial functional calculus; true residual tail bound.
        # Independence from the general proof: actual cyclic-group coefficient arrays.
        E=I
        W=I
        for j in range(1,7):
            W=convolution(W,scale(-1,D),M)
            E=plus(E,W,comb(2*j,j))
        P=scale(F(1,2),plus(I,convolution(plus(scale(2,mu),I,-1),E,M)))
        tail=F(3,2)*(4*delta)**7/(1-4*delta)
        assert norm(plus(P,U,-1))<=tail
        spectra+=1
print('Cyclic product arrays / certified Taylor replays:',checks,spectra)

# Exact formula at divergent group order, avoiding creation of a large table.
n=0
prev=None
for k in range(4,45):
    p=F(1,1<<k)
    M=(1<<k)**2+3
    d,delta,_=calculate(M,p)
    ratio=(d-2*delta)/(delta*delta)
    assert abs(ratio-F(3,2))<=20*p
    assert abs(d/delta-2)<=10*p
    if k>=30: assert delta<F(1,10**8)
    if prev is not None: assert delta<prev
    prev=delta
    n+=1
print('Exact sharp coefficients on diverging groups:',n)

# The numerical initialization in the proof uses only these rational comparisons.
delta=F(1,10**8)
root_upper=F(1,5000)
assert 3*delta<root_upper*root_upper
a=6*delta+11*root_upper
assert a<F(1,400) and (delta+3*a)/2<F(1,32) and 31*a+10*delta<F(1,8)
print('Uniform initialization checks:',3)
