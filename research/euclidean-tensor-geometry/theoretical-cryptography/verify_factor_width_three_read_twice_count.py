#!/usr/bin/env python3
"""Exact finite checks for FactorWidthThreeReadTwiceCount.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def zpower(e):
    # z = exp(i pi/6), z^4 = z^2 - 1.
    a = [0]*12
    a[e%12] = 1
    for j in range(11,3,-1):
        a[j-2] += a[j]
        a[j-4] -= a[j]
        a[j] = 0
    return tuple(a[:4])


def phase_checks():
    ct=0
    for a,b,u,v in product((1,-1),repeat=4):
        s=a*u+b*v
        eq=(a*u==b*v)
        lhs=tuple(x+y for x,y in zip(zpower(0),zpower(4*s)))
        rhs=tuple(2*x//2**eq for x in zpower(-s))
        assert lhs==rhs
        ct+=1
    return ct


def graph_schedule(t,J,m):
    assert m%4==0
    refs=[[] for _ in range(t)]
    loops=0
    for a,b,w in J:
        for j in range(m*abs(w)):
            refs[a].append((loops,1))
            refs[b].append((loops,1 if w>0 else -1))
            loops+=1
    layers=[]
    for c,obs in enumerate(refs):
        j=sum(sign for i,sign in obs)
        assert j%4==0
        # Cycle layer P^(i + s*x); incorporate offset into first step.
        for h,(x,s) in enumerate(obs):
            layers.append((x,("C", (j//4 if h==0 else 0)%3,s)))
        layers.append((loops+c,("S",0,0)))
    C=Counter(x for x,op in layers)
    assert all(C[x]==2 for x in range(loops))
    assert all(C[x]==1 for x in range(loops,loops+t))
    return loops+t,layers


def accept_count(N,layers):
    out=0
    for z in range(1<<N):
        state=0
        for x,(k,a,sgn) in layers:
            b=(z>>x)&1
            if k=="C":
                state=(state+a+b*sgn)%3
            elif b:
                state=(-state)%3
        out+=state==0
    return out


def ising_histogram(t,J):
    C=Counter()
    for s in product((1,-1),repeat=t):
        C[sum(abs(w)*(s[a]==(s[b] if w>0 else -s[b]))
              for a,b,w in J)]+=1
    return C


def direct():
    cnt=0
    for t,J,m in (
        (2,[(0,1,1)],4),
        (2,[(0,1,-1)],4),
        (2,[(0,1,1)],12),
        (3,[(0,1,1),(1,2,-1)],4),
        (3,[(0,1,-1),(1,2,1),(0,2,1)],4),
        (2,[],4),
    ):
        n,pr=graph_schedule(t,J,m)
        A=accept_count(n,pr)
        f_hist=ising_histogram(t,J)
        scalar=(3*Q(A,2**n)-1)/2
        assert scalar==sum(Q(v,2**(t+m*h)) for h,v in f_hist.items())
        cnt+=2**n
    return cnt


def dig():
    rng=Random(175)
    total=0
    max_bits=0
    for t in range(2,8):
        for j in range(10):
            J=[(a,b,rng.choice((-2,-1,1,2)))
               for a in range(t) for b in range(a+1,t) if rng.randrange(3)==0]
            m=4*(t+1)
            R=2**m
            n,l=graph_schedule(t,J,m)
            B=sum(abs(w) for a,b,w in J)
            C=ising_histogram(t,J)
            K=sum(Q(v,2**(t+m*h)) for h,v in C.items())
            acc=(1+2*K)*Q(2**n,3)
            assert acc.denominator==1
            obs=(3*acc/2**n-1)/2
            integer=obs*2**t*R**B
            assert integer.denominator==1
            for h in range(B+1):
                assert (integer.numerator//R**(B-h))%R==C[h]
                total+=1
            max_bits=max(max_bits,n)
    return total,max_bits


if __name__ == "__main__":
    print("EXACT edge phase values",phase_checks())
    print("EXACT literal program inputs",direct())
    print("EXACT digits and largest circuit input-bit count",*dig())
    print("PASS")
