#!/usr/bin/env python3
"""Finite torsion-divisor tables and common-radix exact forward-shift controls."""
from fractions import Fraction as F
from itertools import product
from random import Random


def plus(A,B,c=1):
    C=dict(A)
    for k,v in B.items():
        C[k]=C.get(k,0)+c*v
    return {k:v for k,v in C.items() if v}


def preimage(x,b):
    return [(x+j)/b for j in range(b)]


def pull(D,b):
    return {y:e for x,e in D.items() for y in preimage(x,b)}


def delta(D,b,mu):
    return plus(D,pull(D,b),-mu)


def solve(E,b,mu):
    if not E:
        return {},0,0
    bn,n=b,1
    while bn<=len(E):
        bn*=b
        n+=1
    C=set(E)
    R=set(E)
    for _ in range(n):
        R={(b*x)%1 for x in R}
        C.update(R)
    cols=sorted(C)
    rows=sorted(set(E)|C|set(pull(dict.fromkeys(C,1),b)))
    M=[[F((x==y)-mu*((b*x)%1==y)) for y in cols]+[F(E.get(x,0))] for x in rows]
    for j in range(len(cols)):
        k=next(k for k in range(j,len(rows)) if M[k][j])
        M[j],M[k]=M[k],M[j]
        a=M[j][j]
        M[j]=[x/a for x in M[j]]
        for l in range(len(rows)):
            if l!=j and M[l][j]:
                fac=M[l][j]
                M[l]=[x-fac*y for x,y in zip(M[l],M[j])]
    if any(row[-1] for row in M[len(cols):]):
        return None,len(rows),len(cols)
    return {c:row[-1] for c,row in zip(cols,M) if row[-1]},len(rows),len(cols)


def test_finite_model():
    pool=sorted({F(i,j) for j in range(1,15) for i in range(j)})
    rng=Random(172981)
    passed=reject=rcount=ccount=0
    for b,mu,j in product(range(2,7),range(1,5),range(1,8)):
        S={x:rng.choice((-4,-3,-2,-1,1,2,3,4)) for x in rng.sample(pool,j)}
        E=delta(S,b,mu)
        assert (b-1)*len(S)<=len(E)
        X,r,c=solve(E,b,mu)
        assert X==S
        rcount+=r
        ccount+=c
        passed+=1
        # A divisor at the identity cannot stand alone in the image:
        # its nontrivial preimages would force infinitely many support sites.
        X,r,c=solve(plus(E,{F(0):1}),b,mu)
        assert X is None
        rcount+=r
        ccount+=c
        reject+=1
    return passed,reject,rcount,ccount


def torsion_binomial(m,s,angle):
    return {((F(k)-m*angle)/(m*s))%1:1 for k in range(m*s)}


def composed_label(label,b,tau,steps,s,angle):
    D={}
    for v in range(steps):
        for m,e in label.items():
            D=plus(D,torsion_binomial(m*b**v,s,angle),e*tau**v)
    return D


def written_iterate(label,b,tau,steps):
    D={}
    for v in range(steps):
        D=plus(D,{m*b**v:e for m,e in label.items()},tau**v)
    return D


def log_coeff(label,b,tau,j,n):
    out=0
    k=0
    while n%b**k==0:
        for m,e in label.items():
            if (n//b**k)%m==0:
                out-=n**(j-1)*(m*b**k)*e*tau**k
        k+=1
    return out


def test_common_radix():
    torsion=coeffs=0
    for b,d,tau in product(range(2,5),range(2,4),range(1,4)):
        B=b**d
        label={1:1,b+1:2}
        expanded=written_iterate(label,b,tau,d)
        for s in range(1,4):
            for num in range(B-1):
                angle=F(num,B-1)
                assert (B*angle)%1==angle
                A=composed_label(label,b,tau,d,s,angle)
                R=composed_label(expanded,B,tau**d,1,s,angle)
                assert A==R
                torsion+=1
        for n,j in product(range(1,60),range(1,5)):
            assert log_coeff(label,b,tau,j,n)==log_coeff(expanded,B,tau**d,j,n)
            coeffs+=1
    # A -z phase is killed by one step at radix two; the normalized unweighted
    # products at -z and z^2 then differ exactly by 1+z.  The ordinary D_z^j
    # derivative of z↦F(z^2) includes 2^j, independently of the value shift.
    L={1:1}
    for n,j in product(range(1,100),range(1,5)):
        old=log_coeff(L,2,1,j,n)*(-1)**n
        label=-n**(j-1)*(-1)**n
        new=2**j*log_coeff(L,2,1,j,n//2) if n%2==0 else 0
        assert old==label+new
        coeffs+=1
    return torsion,coeffs


if __name__=="__main__":
    print("Torsion finite solutions / exact obstructions / row and column checks:",*test_finite_model())
    print("Common-radix phased labels, including iterated weights / shift coefficients:",
          *test_common_radix())
