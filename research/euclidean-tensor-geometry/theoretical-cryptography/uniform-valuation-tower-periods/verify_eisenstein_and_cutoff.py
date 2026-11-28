#!/usr/bin/env python3
"""Finite Eisenstein quotient and characteristic-two cutoff checks."""
from itertools import product

def ring(p,b,n):
    m=p**n
    def const(q):
        return (q%m,)+(0,)*(b-1)
    def add(x,y):
        return tuple((a+c)%m for a,c in zip(x,y))
    def sub(x,y):
        return tuple((a-c)%m for a,c in zip(x,y))
    def mult(x,y):
        if b==1:return ((x[0]*y[0])%m,)
        # X^2+X+1, irreducible at p=2.
        a,c=x;d,e=y
        return ((a*d-c*e)%m,(a*e+c*d-c*e)%m)
    def vp(x):
        j=0
        while j<n and all(a%p==0 for a in x):
            x=tuple(a//p for a in x)
            j+=1
        return j
    return const,add,sub,mult,vp,list(product(range(m),repeat=b))

tests=0;counts=[]
for p,b,e,n in [(2,1,2,2),(2,2,2,2),(2,1,3,2),(3,1,3,2),(3,1,2,2)]:
    cn,add,sub,mult,vp,V=ring(p,b,n)
    zero=cn(0);one=cn(1)
    # X^e + p*(X + unit), with a genuinely noninteger coefficient
    # over the unramified quadratic base in the second panel.
    c0=cn(p) if b==1 else (0,p)
    cc=(c0,cn(p))+(zero,)*(e-2)
    xs=list(product(V,repeat=e))
    def by_pi(v):
        a=v[-1]
        return tuple(sub(z,mult(a,c)) for z,c in zip((zero,)+v[:-1],cc))
    power=xs
    for k in range(1,e*n+1):
        power={by_pi(v) for v in power}
        via_coeff={v for v in xs
                   if all(e*vp(a)+i>=k for i,a in enumerate(v))}
        assert power==via_coeff
        assert len(xs)==len(power)*p**(b*k)
        tests+=1
    counts.append(len(xs))
print("Eisenstein quotient threshold checks / finite algebra sizes:",tests,counts)

# All finite fields of characteristic 2 through degree 6.
F={1:0b10,2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011}
def red(a,b):
    while a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
    return a
def mul(a,b,f):
    z=0
    while b:
        if b&1:z^=a
        a<<=1;b>>=1
    return red(z,F[f])

bits=0
for f,P in F.items():
    for d in range(1,f//2+1):
        assert all(red(P,c) for c in range(1<<d,1<<(d+1)))
    for H in range(1,6):
        values=[]
        for a in range(1<<f):
            x=a;w=1
            for j in range(1,H+1):
                x=mul(x,x,f)
                w=mul(w,x^a,f)
            values.append(w)
            bits+=1
        assert any(values)==(f>H)
print("characteristic-two cutoff panels / residue products:",30,bits)
