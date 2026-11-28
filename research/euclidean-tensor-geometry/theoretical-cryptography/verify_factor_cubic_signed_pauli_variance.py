#!/usr/bin/env python3
"""Exact finite ranks and trace identities for the signed Pauli boundary."""
from fractions import Fraction as Q
from random import Random
from verify_factor_cubic_global_parity import (
    basis, dot, circ, mat, trans, phase_conj, pauli, rand_circ, rand_phase)

if not __debug__:
    raise RuntimeError("run without -O")

def quad(c):
    x,y,z,w=[(c>>j)&1 for j in range(4)]
    return y*z | ((x^w)*z)<<1 | ((x^y)*w)<<2 | (x*z)<<3

def f(x):
    c,t=x&15,x>>4
    return dot(t,quad(c))

def polar(a,b,x):
    return f(x^a^b)^f(x^a)^f(x^b)^f(x)

def replay_block():
    assert all(not dot(c,quad(c)) for c in range(16))
    assert len(basis([quad(c) for c in range(16)]))==4
    for b in range(1,16):
        assert any(quad(c)^quad(c^b)^quad(0)^quad(b) for c in range(16))
    minrank=8
    for u in range(1,256):
        row=[]
        for j in range(8):
            s=0
            for k in range(8):
                e=1<<j; h=1<<k
                s|=(polar(e,h,u)^polar(e,h,0))<<k
            row.append(s)
        r=len(basis(row))
        assert r>=2
        minrank=min(minrank,r)
    ranks=[]
    totalabs=total2=signed=Q(0)
    for a in range(16):
        vals=[Q(sum((-1)**(dot(a,quad(c))^dot(v,c))
                    for c in range(16)),16) for v in range(16)]
        hits=[x for x in vals if x]
        r=len(hits).bit_length()-1
        assert len(hits)==1<<r and r%2==0
        assert all(abs(w)==Q(1,2**(r//2)) for w in hits)
        assert sum(w*w for w in vals)==1
        signs=[v*(-1)**dot(a,j) for j,v in enumerate(vals)]
        assert sum(signs)==1
        ranks.append(r)
        totalabs+=sum(map(abs,vals))/16
        total2+=sum(w*w for w in vals)
        signed+=sum(signs)/16
    assert ranks.count(0)==1 and ranks.count(2)==11 and ranks.count(4)==4
    assert [a for a,r in enumerate(ranks) if r==4]==[5,6,12,15]
    assert (totalabs,total2,signed)==(Q(39,16),16,1)
    for c in range(16):
        for a in range(16):
            assert Q(sum((-1)**dot(v,c^a) for v in range(16)),16)==int(a==c)
    return ranks,minrank,totalabs,total2

def replay_fourier():
    rng=Random(9058)
    tests=0
    for n in (2,3,4):
        D=1<<n
        for j in range(23):
            C0,d0=circ(n,rand_circ(n,rng))
            C1,d1=circ(n,rand_circ(n,rng))
            d1f=rand_phase(n,rng); d2f=rand_phase(n,rng)
            u,v=rng.randrange(D),rng.randrange(D)
            while (u&v).bit_count()%2: v=rng.randrange(D)
            E=phase_conj(pauli(n,u,v),d2f)
            B=mat(mat(trans(C1),E),C1)
            W=phase_conj(B,d1f)
            H=mat(mat(trans(C0),W),C0)
            g=[Q(H[i][i],d0*d1) for i in range(D)]
            for a in range(D):
                S=[[x*((-1)**dot(a,j)) for j,x in enumerate(row)] for row in C0]
                A=phase_conj(mat(S,trans(C0)),d1f)
                s=Q(sum(A[i][j]*B[j][i] for i in range(D) for j in range(D)),
                    d0*d1*D)
                t=sum(x*((-1)**dot(a,i)) for i,x in enumerate(g))/D
                assert s==t
                tests+=1
    return tests

if __name__=="__main__":
    print("PASS cubic signed Pauli variance:",replay_block(),
          "exact Fourier trace coefficients:",replay_fourier())
