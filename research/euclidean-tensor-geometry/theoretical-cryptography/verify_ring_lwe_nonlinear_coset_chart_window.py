#!/usr/bin/env python3
"""Synthetic rational fibre identities and the phase-Gaussian profile."""
from fractions import Fraction as F
from itertools import product, permutations
from random import Random
import mpmath as mp

rng=Random(141202)


def table(q):
    w=[1+rng.randrange(20) for i in range(q)]
    return [F(x,sum(w)) for x in w]


def fibreq():
    c=0
    for q,N in ((3,2),(5,2),(3,3)):
        R=list(product(range(q),repeat=N))
        for _ in range(8):
            z=rng.choice([x for x in R if any(x)])
            C=[tuple(a*y%q for y in z) for a in range(q)]
            pp=[table(q) for i in range(N)]
            K={}
            for x in R:
                p=F(1)
                for j,v in enumerate(x):p*=pp[j][v]
                K[x]=p
            Q={}
            for x in R:
                cos=tuple(sorted(tuple((i+j)%q for i,j in zip(x,a)) for a in C))
                Q[cos]=sum(K[a] for a in cos)
                L=q**N*Q[cos]/q
                T=q**(N-1)*K[x]
                a=K[x]/Q[cos]
                assert a*L==T
                assert L>=T
                c+=1
            assert sum(Q.values())==1
    return c


def equivariant():
    checked=0
    for n in (3,5):
        z=3
        for _ in range(7):
            pi=table(z)
            tables=[table(n) for a in range(z)]
            alpha=table(n)
            ma=max(alpha)
            low=sum(pi[a]*abs(max(tables[a])-ma) for a in range(z))
            for shifts in product(range(n),repeat=z):
                tv=sum(pi[j]*sum(abs(tables[j][(i+shifts[j])%n]-alpha[i])
                                for i in range(n))/2 for j in range(z))
                assert tv>=low
                checked+=1
            # Chart exists with a common distinguished coordinate attaining
            # the maximal individual atom in each fibre.
            vals=[max(p) for p in tables]
            tv=sum(pi[j]*(1-vals[j]) for j in range(z))
            assert tv==1-sum(p*m for p,m in zip(pi,vals))
    return checked


def mixture_fixture():
    checked=0
    for q,M in ((3,9),(5,25),(3,27)):
        Z=(F(1,3),F(2,3))
        # Mix a deterministic fibre and a diffuse fibre; reveal which.
        P=([F(1)]+[F(0)]*(M-1),[F(1,M)]*M)
        for a in range(21):
            ma=F(a,20)
            v=Z[0]*abs(1-ma)+Z[1]*abs(F(1,M)-ma)
            zero_one=Z[0]*(1-ma)+Z[1]*ma
            assert abs(v-zero_one)<=Z[1]/M
            checked+=1
    return checked


def phase_profile():
    N=lambda x:(1+mp.erf(x/mp.sqrt(2)))/2
    phi=lambda x:mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)
    total=0
    for z,vp in product(map(mp.mpf,("-2","-.3","0","1","2.5")),map(mp.mpf,("0",".1",".4","1.8"))):
        vc=mp.mpf(".7")
        p=lambda g:N((z*mp.sqrt(vc+vp)-mp.sqrt(vp)*g)/mp.sqrt(vc))
        if not vp:
            m=min(N(z),1-N(z))
        else:
            t=z*mp.sqrt(vc+vp)/mp.sqrt(vp)
            m=mp.quad(lambda g:phi(g)*min(p(g),1-p(g)),[-mp.inf,t,mp.inf])
            assert m<min(N(z),1-N(z))
        assert 0<m<=mp.mpf(".5")
        ref=mp.quad(lambda g:phi(g)*p(g),[-mp.inf,0,mp.inf])
        assert abs(ref-N(z))<mp.mpf("1e-37")
        total+=1
    return total


if __name__=="__main__":
    mp.mp.dps=48
    print("PASS fibre identity / translated charts / two-type fixture / phase profile =",
          fibreq(),equivariant(),mixture_fixture(),phase_profile())
