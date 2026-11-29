#!/usr/bin/env python3
"""Finite exact checks of Choi check-code cuts and readout constants."""
from fractions import Fraction as F
from random import Random


def parity(a):
    return a.bit_count()%2


def rr(a):
    piv={}
    for u in a:
        while u:
            r=u.bit_length()
            if r not in piv:
                piv[r]=u
                break
            u^=piv[r]
    return len(piv)


def act(B,a):
    return sum(parity(a&u)<<i for i,u in enumerate(B))


def mul(p,q):
    x,z,t=p
    y,w,u=q
    return x^y,z^w,(t+u+2*parity(z&y))%4


def comm(p,q):
    return parity((p[0]&q[1])^(q[0]&p[1]))


def pool(B):
    return [(1<<i,0,0) for i in range(len(B))]+[(1<<i,z,0) for i,z in enumerate(B)]


def W(P,a):
    cur=(0,0,0)
    for j,p in enumerate(P):
        if a>>j&1: cur=mul(cur,p)
    return cur


def check_word(B):
    n=len(B)
    P=pool(B)
    mask=(1<<n)-1
    words={a:W(P,a) for a in range(1<<(2*n))}
    ret={}
    for a in range(1<<n):
        c=a|(a<<n)
        p=(0,act(B,a),0)
        assert words[c][:2]==p[:2]
        base=(-words[c][2])%4
        ret[a]=c,act(B,a)<<n
        for t,w in words.items():
            z=mul(w,p)
            ref=words[t^c]
            assert z[:2]==ref[:2]
            assert (z[2]-ref[2])%4==(base+2*parity((t>>n)&act(B,a)))%4
    assert len({p[:2] for p in words.values()})==1<<(2*n)
    return ret


def formula(B,C):
    n=len(B)
    mask=(1<<n)-1
    E,L=C&mask,C>>n
    S,T=E&L,mask^(E|L)
    J=E^L
    x=rr([u&S for i,u in enumerate(B) if not L>>i&1])
    y=rr([u&T for i,u in enumerate(B) if L>>i&1])
    return J.bit_count()+x+y


def check_cuts(B,G):
    n=len(B)
    cases=0
    qs=range(1<<(2*n))
    for a in qs:
        aa=a^(len(qs)-1)
        nA=sum(not ((x|z)&aa) for x,z in G.values())
        nB=sum(not ((x|z)&a) for x,z in G.values())
        f=formula(B,a)
        assert nA*nB==1<<(n-f)
        cases+=1
    return cases


def exact(B,i):
    R={(0,1<<i,0):(F(1),F(0))}
    for p in pool(B):
        S={}
        def add(q,Z):
            x,y=S.get(q,(F(0),F(0)))
            S[q]=(x+Z[0],y+Z[1])
        for q,v in R.items():
            if not comm(q,p):
                add(q,v)
                continue
            v=v[1],v[0]/2
            add(q,v)
            t=mul(q,p)
            add((t[0],t[1],(t[2]+1)%4),v)
        R=S
    V=[F(0),F(0)]
    for (x,z,k),v in R.items():
        if x: continue
        assert k%2==0
        for j in range(2): V[j]+=(1 if k==0 else -1)*v[j]
    d=B[i].bit_count()+2
    assert tuple(V)==((F(1,2)-F(1,1<<(d//2)),F(0)) if not d%2
                      else (F(1,2),-F(1,1<<((d+1)//2))))


def graph(q):
    A=[0]*(q*q)
    for x in range(q):
        for y in range(q):
            i=q*x+y
            for u,v in ((x+2*y,y),(x+2*y+1,y),(x,y+2*x),(x,y+2*x+1)):
                j=q*(u%q)+v%q
                if i!=j:
                    A[i]|=1<<j
                    A[j]|=1<<i
    return A


def with_leaves(A):
    n=len(A)
    return [z|(1<<(i+n)) for i,z in enumerate(A)]+[1<<i for i in range(n)]


def test_expand(A,rng):
    B=with_leaves(A)
    n=len(B)
    assert rr(B)==n
    assert A[0].bit_count()>=4
    C=[]
    for _ in range(200):
        z=rng.randrange(1<<(2*n))
        C.append(formula(B,z))
        S=(z&((1<<n)-1))&(z>>n)
        T=((1<<n)-1)^((z&((1<<n)-1))|(z>>n))
        assert C[-1]>=2*rr([t&T for i,t in enumerate(B) if S>>i&1])
    return len(C)


def main():
    rng=Random(246)
    count=0
    for B in [(2,1),with_leaves([0b10,0b01]),with_leaves([6,5,3])]:
        assert rr(B)==len(B)
        count+=check_cuts(B,check_word(B))
        for i in range(len(B)): exact(B,i)
    # Check the r >= 4 constants on a small dense source without the grid.
    B=[((1<<6)-1)^(1<<i) for i in range(6)]
    assert rr(B)==len(B)
    count+=check_cuts(B,check_word(B))
    for i in range(len(B)): exact(B,i)
    compare=sum(test_expand(graph(q),rng) for q in (3,4,5))
    print(f"PASS exact right-word conjugations and {count} exhaustive cuts; "
          f"all exact readout means and {compare} explicit graph cuts")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal mode without -O")
    main()
