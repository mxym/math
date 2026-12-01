#!/usr/bin/env python3
"""Clifford-slice witnesses of dense readout spectra in the two frozen words."""
from itertools import combinations
from random import Random


def parity(a):
    return a.bit_count() & 1


def bit(g):
    return sum(1 << x for x in g)


def spaces(m):
    t = m
    while t:
        yield t
        t = (t - 1) & m


def fixture(n):
    rng=Random(2026113000+n)
    for _ in range(200000):
        T=[];edges=set()
        for k in range(3):
            v=list(range(n));rng.shuffle(v)
            M=[tuple(v[i:i+3]) for i in range(0,n,3)]
            E={tuple(sorted(e)) for g in M for e in combinations(g,2)}
            if E & edges:
                break
            edges |= E
            T.append(M)
        if len(T)==3:
            return [[bit(g) for g in M] for M in T]
    raise AssertionError("no frozen fixture")


def h_step(P):
    a,b,p=P
    return b,a,(p+2*parity(a&b))%4


def rotations(P, terms):
    """Adjoint for R(-i*theta*Z_mask/2), theta=pi*k/2."""
    a,b,p=P
    for g,k in terms.items():
        if parity(a&g):
            p=(p-k)%4
            if k%2:
                b^=g
    return a,b,p


def make(a,b,want,triples):
    """Realize b -> want by local symmetric binary shears, then check."""
    setting={}
    def toggle(g):
        setting[g]=1-setting.get(g,0)
    for m in triples:
        d=(b^want)&m
        v=a&m
        if not v:
            assert not d
            continue
        e= v & -v
        # K_{ej}=d_j off diagonal, plus one pivot diagonal.
        remaining=d & ~e
        while remaining:
            j=remaining & -remaining
            remaining^=j
            toggle(e|j)
            toggle(e)
            toggle(j)
        if bool(d&e)^bool(parity(d&v&~e)):
            toggle(e)
    setting={k:v for k,v in setting.items() if v}
    assert rotations((a,b,0),setting)[1]==want
    return setting


def build(T,n,d):
    Q=(1<<(n//2),0,0)
    out=[{} for _ in range(d)]
    volumes=[]
    for j in reversed(range(1,d)):
        a,b,p=Q
        touched=0
        for m in T[j%3]:
            if a&m:
                touched|=m
        assert not(b&~touched)
        out[j]=make(a,b,touched,T[j%3])
        Q=h_step(rotations(Q,out[j]))
        volumes.append(Q[0].bit_count())
    a,b,p=Q
    # Clear all remaining b bits by singleton offsets; every b bit
    # is already in the x-support after the monotone reachability sweep.
    assert not (b & ~a)
    out[0]={1<<i:1 for i in range(n) if b>>i&1}
    Q=rotations(Q,out[0])
    assert Q[0]==a and Q[1]==0 and Q[2]%2==0
    return out,Q,volumes


def flat_check(T,n,d,out,angles):
    P=(1<<(n//2),0,0)
    A=[row.copy() for row in out]
    for g,k in angles.items():
        A[0][g]=(A[0].get(g,0)+k)%4
    for j in reversed(range(d)):
        assert set(A[j]) <= {e for m in T[j%3] for e in spaces(m)}
        P=rotations(P,A[j])
        if j:
            P=h_step(P)
    a,b,p=P
    if b:
        return 0
    assert p%2==0
    return (-1)**(p//2)


def controls():
    rng=Random(2026120107)
    for _ in range(100):
        a=rng.randrange(1,8)
        b,want=[rng.randrange(8) for j in range(2)]
        S=make(a,b,want,[7])
        assert rotations((a,b,0),S)[1]==want


if __name__=="__main__":
    assert __debug__
    controls()
    rng=Random(2026120109)
    for n,d in ((15,16),(18,10)):
        T=fixture(n)
        out,Q,counts=build(T,n,d)
        full=(1<<n)-1
        assert Q[0]==full and Q[1]==0
        sign=(-1)**(Q[2]//2)
        assert flat_check(T,n,d,out,{})==sign
        for j in range(200):
            theta={1<<i:(2*rng.randrange(2) if j&1 else rng.randrange(4))
                   for i in range(n)}
            val=sign
            for k in theta.values():
                val*=(1,0,-1,0)[k]
            assert flat_check(T,n,d,out,theta)==val
        need=((19<<n)+19)//20
        assert need=={15:31130,18:249037}[n]
        print(n,d,"suffix X sizes",counts,"phase sign",sign,
              "literal Fourier support floor",1<<n,".05 l1 terms floor",need)
        print("first-bank nonzero singleton offsets",sorted((g.bit_length()-1,k) for g,k in out[0].items()))
        for j,k in enumerate(out[1:],1):
            print("bank",j,"Clifford quarter-turn masks",sorted(k))
