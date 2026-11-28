"""Finite artificial identities for covariance comparison; no samples or targets."""
from itertools import product,combinations
from random import Random
import sympy as S
import mpmath as mp

def mat(n,rng):
    X=S.zeros(n)
    for i in range(n):
        for j in range(i,n):
            X[i,j]=X[j,i]=S.Rational(rng.randrange(-4,5),64*n)
    return X

rng=Random(148193)
det=0
noncomm=0
for n in range(2,7):
    for _ in range(15):
        U=mat(n,rng)
        V=mat(n,rng)
        I=S.eye(n)
        B=U*(I+U).inv()
        C=V*(I+V).inv()
        K=I-B-C
        D=K.inv()
        assert (I+U)*K*(I+V)==I-U*V
        assert (I+U).det()*K.det()*(I+V).det()==(I-U*V).det()>0
        assert B==B.T and C==C.T and K==K.T and D==D.T
        if U*V!=V*U:noncomm+=1
        # Formal second-order coefficients of B_j D.
        B1,B2=U,-U*U
        D1=U+V
        assert S.trace(B2+B1*D1)==S.trace(U*V)
        # Pair covariance invariance under ordered cyclic trace.
        assert S.trace(B*D*C*D)==S.trace(C*D*B*D)
        det+=1
assert noncomm>60

A=S.Matrix([[0,1],[1,0]])
B=S.Matrix([[1,0],[0,-1]])
I=S.eye(2)
assert A*B==-B*A
sym=0
orth=0
for k in range(1,4):
    ps=[S.kronecker_product(*xs) for xs in product((I,A,B),repeat=k)]
    for X in ps:
        assert X==X.T and X*X==S.eye(2**k) and S.trace(X*X)==2**k
        sym+=1
    for X,Y in combinations(ps,2):
        assert S.trace(X*Y)==0
        orth+=1

cyc=0
for n in range(3,10):
    for k in range(1,n):
        tot=0
        for e in product((-1,1),repeat=n):
            f=sum(e[i]*e[(i+k)%n]for i in range(n));tot+=f
            j=1%n
            f2=sum(((-1) if i==j or (i+k)%n==j else 1)*e[i]*e[(i+k)%n]
                   for i in range(n))
            assert abs(f-f2)<=4
            cyc+=1
        assert tot==0
dy=0
for j in range(12):
    k=5**(2**j)-1
    assert (k&-k).bit_length()-1==j+2
    dy+=1

mp.mp.dps=40
def Phi(x):
    return mp.erfc(-x/mp.sqrt(2))/2
mf=0
for c in map(mp.mpf,(-2,-1.25,0,0.925,2.8)):
    a=Phi(-c)
    for t in map(mp.mpf,(0.1,0.5,1,2,3.5)):
        z=t/2-mp.log(a)/t
        closed=Phi(z)-a*Phi(z-t)
        ref=mp.quad(lambda q:mp.exp(-q*q/2)*(1-a*mp.exp(t*q-t*t/2)),
                             [-mp.inf,0,z])/mp.sqrt(2*mp.pi)
        assert abs(closed-ref)<mp.mpf("1e-35")
        common=2*Phi(t/2)-1
        slack=mp.mpf("1e-35")
        assert max(1-a,common)-slack<=closed<=1-a+a*common+slack
        if z<6:
            assert max(1-a,common)<closed<1-a+a*common
        mf+=1

# Extracting the empirical common perturbation before any whitening.
groups=0
for k in (2,3):
    n=2**k
    ws=[S.kronecker_product(*xs) for xs in product((I,A,B),repeat=k)]
    common=ws[1]/37
    R=[V/19 for V in ws[2:]]
    m=len(R)
    Us=[V+common for V in R]
    U0=sum(Us,S.zeros(n))/m
    for i,j in product(range(m),repeat=2):
        actual=S.trace((Us[i]-U0)*(Us[j]-U0))
        expected=S.Rational(n,19**2)*(int(i==j)-S.Rational(1,m))
        assert actual==expected
        groups+=1

print("PASS determinant/commutator, symmetric words/pairs, sign shifts, dyadic orders, scalar:",
      det,noncomm,sym,orth,cyc,dy,mf,groups)
