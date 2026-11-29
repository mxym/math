#!/usr/bin/env python3
"""Exact finite regressions for the mean-scaled operator-Renyi construction."""
from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")

def mul(u, v):
    w = {}
    for i, a in u.items():
        for j, b in v.items():
            k = i ^ j
            w[k] = w.get(k, Q(0)) + a*b
    return {k: a for k, a in w.items() if a}

def at(u, bits):
    return sum(a * (-1)**((k & bits).bit_count()) for k, a in u.items())

def moments():
    count = 0
    for m in range(2, 9):
        choices = [
            (1<<m)-1,
            sum(1<<k for k in range(0,m,2)),
            (1<<(m-1))-1,
            1<<(m-1),
            0,
        ]
        f = {j:{1<<k:Q(1,m) for k in range(m) if (j>>k)&1} for j in choices}
        for j in choices:
            assert at(f[j], 0) == Q(j.bit_count(),m)
            if j == (1<<m)-1:
                assert at(f[j],0) == 1
        for i, j, k in product(choices, repeat=3):
            for exps in [(2,0,0),(1,1,0),(1,2,1),(3,0,3),(2,2,3)]:
                u = {0:Q(1)}
                for x,n in zip((i,j,k),exps):
                    for _ in range(n):
                        u = mul(u,f[x])
                d = sum(exps)
                assert all(a >= 0 for a in u.values())
                assert sum(u.values()) == prod(Q(x.bit_count(),m)**n for x,n in zip((i,j,k),exps))
                v = [at(u,bits) for bits in range(1<<m)]
                # Independent direct evaluations (not a second XOR expansion).
                w = [prod(Q(x.bit_count()-2*(x&bits).bit_count(),m)**n
                          for x,n in zip((i,j,k),exps)) for bits in range(1<<m)]
                assert v == w
                l2_sq = sum(a*a for a in u.values())
                assert l2_sq == sum(q*q for q in w)/(1<<m)
                assert l2_sq <= Q(2*d,m)**d
                count += 1
    return count

O = (Q(0),Q(0))
I = (Q(1),Q(0))
def ca(a,b):
    return (a[0]+b[0],a[1]+b[1])
def cm(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def mprod(a,b):
    return tuple(tuple(ca(cm(a[i][0],b[0][j]),cm(a[i][1],b[1][j])) for j in range(2)) for i in range(2))
def zsign(s):
    return ((I,O),(O,(Q(s),Q(0))))
def inst(s,c,k,axis):
    if axis == "X":
        off_u, off_l = (Q(0), -s*k),(Q(0), -s*k)
    else:
        off_u, off_l = (-s*k,Q(0)),(s*k,Q(0))
    return (((c,Q(0)),off_u),(off_l,(c,Q(0))))

def rotations():
    count = 0
    for eta0 in [Q(1,7),Q(2,13),Q(-3,31),Q(1,19)]:
        # Same rational unit-circle parameter used for the whole source gate.
        c = (1-eta0*eta0)/(1+eta0*eta0)
        k = 2*eta0/(1+eta0*eta0)
        assert c*c+k*k == 1
        for zj,zc in product((1,-1),repeat=2):
            for axis in ("X","Y"):
                base = inst(1,c,k,axis)
                assert mprod(mprod(zsign(zj),base),zsign(zj)) == inst(zj,c,k,axis)
                inverse = inst(-1,c,k,axis)
                sign_word = mprod(zsign(zj),zsign(zc))
                full = mprod(inst(zj,c,k,axis),mprod(mprod(sign_word,inverse),sign_word))
                want = inst(zj,c*c-k*k,2*c*k,axis) if zc == -1 else zsign(1)
                assert full == want
                count += 1
    return count

def budgets():
    count = 0
    for s,tol,q in product((1,5,11),(Q(1,100),Q(1,1000),Q(1,3000)),(3,4,6)):
        # Test a=1/q (p=q/(q-1)) using exact perfect powers.
        need = 40*(10*s+1)/tol
        base = int(need)+1
        m = base**q
        assert m >= 1000/tol
        ratio = Q(50*s,base)
        assert ratio <= tol/8
        err = ratio/(1-ratio)
        assert err < tol/4
        # exp(x) <= (1-x)^(-1), for x in [0,1), as formal series.
        assert (1+err)/(1-Q(20,m))-1 < tol
        count += 1
    return count

if __name__ == "__main__":
    print("PASS",moments(),"mixed moments,",rotations(),"exact Pauli rotation branches,",budgets(),"rational budgets")
