#!/usr/bin/env python3
"""Toy algebraic Fourier expansions and theta-transform checks; requires mpmath."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import random
import mpmath as mp

mp.mp.dps=66

def formal(q,scale,a,L,mode):
    # Finite integer series in the group algebra of C_q, through w^L.
    if mode=="denom": a=0
    D=defaultdict(int)
    for j in range(-L,L+1):
        if scale*j*j<=L: D[(scale*j*j,(a*j)%q)]+=1
    return D

def multiply(q,A,B,L):
    C=defaultdict(int)
    for (h,g),a in A.items():
        for (k,x),b in B.items():
            if h+k<=L: C[(h+k,(g+x)%q)]+=a*b
    return C

def canonical(q,row):
    return Counter((s,min(a%q,(-a)%q)) for s,a in row if a%q)

def formal_checks():
    n=0
    rng=random.Random(67)
    for q in (2,3,4,5,6,8,9,11):
        for j in range(15):
            A=[(rng.randrange(1,12),rng.randrange(q)) for _ in range(4)]
            B=[(s,(-a)%q) for s,a in A]
            rng.shuffle(B)
            if j%3==1: B.append((rng.randrange(1,12),1))
            if j%3==2: B[-1]=(rng.randrange(1,12),rng.randrange(q))
            C,D=canonical(q,A),canonical(q,B)
            L=16
            U,V={(0,0):1},{(0,0):1}
            for s,a in A:
                U=multiply(q,U,formal(q,s,a,L,"num"),L)
                V=multiply(q,V,formal(q,s,a,L,"denom"),L)
            for s,a in B:
                U=multiply(q,U,formal(q,s,a,L,"denom"),L)
                V=multiply(q,V,formal(q,s,a,L,"num"),L)
            dif={x:U[x]-V[x] for x in U.keys()|V.keys() if U[x]!=V[x]}
            if C==D:
                assert not dif
            else:
                exp=min(s for s,a in C.keys()|D.keys() if C[s,a]!=D[s,a])
                first=Counter()
                for row,sgn in ((A,1),(B,-1)):
                    for s,a in row:
                        if s==exp:
                            first[a%q]+=sgn;first[-a%q]+=sgn;first[0]-=2*sgn
                assert min(k for k,g in dif)==exp
                assert {g:d for (k,g),d in dif.items() if k==exp}=={g:d for g,d in first.items() if d}
            n+=1
    return n

def theta(a,b,tau):
    return mp.fsum(mp.exp(mp.pi*1j*(n+a)**2*tau+2*mp.pi*1j*(n+a)*b)
                   for n in range(-34,35))

def modular_checks():
    n=0
    tau0s=[mp.mpc(".17","1.19"),mp.mpc("-.29","1.63"),mp.mpc(".24",".74")]
    for d in (2,3,5,7):
        for i,j in product(range(d),repeat=2):
            a,b=mp.mpf(i)/d,mp.mpf(j)/d
            for tau in tau0s:
                T=mp.exp(-mp.pi*1j*a*(a-1))*theta(a,b+a-mp.mpf(".5"),tau)
                S=mp.sqrt(-1j*tau)*mp.exp(2*mp.pi*1j*a*b)*theta(b,-a,tau)
                assert abs(theta(a,b,tau+1)-T)<mp.mpf("1e-61")
                assert abs(theta(a,b,-1/tau)-S)<mp.mpf("1e-61")
                n+=2
    return n

def parity(t):
    u=mp.fsum((-1)**k*mp.exp(-t*k*k) for k in range(-34,35))
    v=mp.fsum(mp.exp(-t*k*k) for k in range(-34,35))
    return u/v

def sign_checks():
    for t in (mp.mpf(".11"),mp.mpf(".27"),mp.mpf(".4")):
        assert parity(2*t)>parity(3*t)**2
    for t in (mp.mpf("1"),mp.mpf("2"),mp.mpf("6")):
        assert parity(2*t)<parity(3*t)**2
    return 6

if __name__=="__main__":
    print("PASS",formal_checks(),"integer group-series identities;",
          modular_checks(),"theta-transform evaluations;",
          sign_checks(),"crossing signs")
