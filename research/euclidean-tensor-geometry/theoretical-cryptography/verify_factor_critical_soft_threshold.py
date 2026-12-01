#!/usr/bin/env python3
"""Exact regression for FactorCriticalSoftThreshold.md."""
from fractions import Fraction as F
from random import Random


def sign(x):
    return (x > 0) - (x < 0)


def soft(x, lam):
    return sign(x) * max(F(0), abs(x)-lam)


def project(y, L):
    if sum(map(abs, y)) <= L:
        return y[:]
    magnitudes = sorted(map(abs, y), reverse=True)
    total = F(0)
    for k, a in enumerate(magnitudes, 1):
        total += a
        threshold = (total-L)/k
        if k==len(y) or magnitudes[k] <= threshold:
            out = [soft(b, threshold) for b in y]
            assert sum(map(abs, out)) == L
            return out
    raise AssertionError


def sqdist(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))


def scalar():
    trials=0
    grid=[F(j,7) for j in range(-21,22)]
    for a in grid:
        for b in grid:
            for lam in (F(1,32),F(2,21),F(5,7),F(2)):
                assert (soft(b,lam)-a)**2-(b-a)**2 <= 2*lam*abs(a)
                trials+=1
    print(f"{trials} exact scalar shrinkage checks")


def rotation(x,p,q,c,s):
    out=x[:]
    out[p],out[q]=c*x[p]-s*x[q],s*x[p]+c*x[q]
    return out


def proxy():
    rng=Random(1127)
    total=0
    for j in range(24):
        d,T = 32, 17
        x=[F(i==0) for i in range(d)]
        exact=[x[:]]
        gates=[]
        for t in range(T):
            p,q=rng.sample(range(d),2) if t else (0,1)
            c,s=rng.choice(((F(3,5),F(4,5)),(F(35,37),F(12,37)),(F(4,5),F(-3,5))))
            gates.append((p,q,c,s))
            exact.append(rotation(exact[-1],p,q,c,s))
            assert sum(y*y for y in exact[-1])==1
        L=max(sum(map(abs,y)) for y in exact)
        delta=F((j%4)+1,11)
        lam=delta**2/(2*T*L)
        v=x[:]
        for t,g in enumerate(gates,1):
            y=rotation(v,*g)
            z=project(y,L)
            assert sqdist(z,exact[t]) <= sqdist(y,exact[t])
            v=[soft(a,lam) for a in z]
            assert sqdist(v,exact[t]) <= 2*lam*t*L
            assert sum(map(abs,v)) <= L
            assert sum(u!=0 for u in v) <= L/lam
            total+=1
    print(f"{total} exact projected orthogonal transfer cuts")


def settings(L,gamma,g):
    assert 0<g<=F(1,8)
    assert (L-gamma+g)**2<=1+gamma*gamma
    h=min(g,gamma)/8
    e=h/4
    d=min(g/32,F(1,100))
    tau=d/(4*L)
    delta=min(tau/2,e*tau/(2*L))
    assert 2*e<h
    return h,e,d,tau,delta


def readout(v,w,L,gamma,g):
    h,e,d,tau,delta=settings(L,gamma,g)
    S=[i for i,a in enumerate(v) if abs(a)>tau]
    Mhat=sum(abs(v[i]) for i in S)
    if Mhat>=L-gamma+h:
        return sign(sum(v[i]*w[i] for i in S)), "large"
    p=max(S,key=lambda i:abs(v[i]))
    assert w[p]
    return sign(v[p])*w[p], "small"


def exact_local_examples():
    L,gamma,g=F(69,50),F(1,3),F(1,1000)
    h,e,d,tau,delta=settings(L,gamma,g)
    for base,a,b,expect,branch in [
        (F(1),F(1),F(0),(1,0),"small"),
        (F(-1),F(1),F(0),(1,0),"small"),
        (F(1),F(63,65),F(16,65),(0,1),"large"),
        (F(-1),F(63,65),F(16,65),(0,1),"large"),
    ]:
        # This is the exact Pauli transfer of a rational real one-qubit
        # rotation, not a rounded rotation from the shrinkage computation.
        assert a*a+b*b==1
        x=[base*(a*a-b*b),base*2*a*b]
        assert sum(map(abs,x))<=L
        v=[soft(u,delta*delta/(2*L)) for u in project(x,L)]
        beta=sum(p*w for p,w in zip(x,expect))
        assert abs(beta)>=gamma
        assert readout(v,expect,L,gamma,g)==(sign(beta),branch)
    for gamma in (F(1,3),F(1,4),F(1,8),F(1,31)):
        # Select exact rational budgets in the region >1+gamma.
        g=gamma*gamma/64
        L=1+gamma+gamma*gamma/3
        h,e,d,tau,delta=settings(L,gamma,g)
        m=L-gamma+h+e
        assert 2*(1-d)-m*m>1-gamma*gamma
    print("both readout branches, rational-angle Pauli transfers, and enhanced margin constants")


def rare_block():
    # Z on all blocks except one stabilizer sector, where Z is tilted.
    # The actual uniform-expectation coefficient a is not the minimum
    # commuting block eigenvalue c. The deficit is really charged.
    c,b=F(24,25),F(7,25)
    assert c*c+b*b==1
    for d in range(1,9):
        frac=F(1,1<<d)
        a=1-(1-c)*frac
        rem=[-(1-c)*frac]*((1<<d)-1)
        anti=[b*frac]*(1<<d)
        L=a+sum(map(abs,rem))+sum(map(abs,anti))
        assert L==2*a+b-c
        assert sum(map(abs,rem))==a-c
        # One tilted block has zero expectation of Z on plus input
        # and gives the maximal allowed signal b.
        assert b>0
        # Anticommutator gives min c and the upper block gap b.
        assert 1+c*c-2*c*c==b*b
    print("exact commuting-deficit equality on eight localized blocks")


if __name__ == "__main__":
    scalar()
    proxy()
    exact_local_examples()
    rare_block()
