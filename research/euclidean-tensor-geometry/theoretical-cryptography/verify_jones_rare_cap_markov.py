#!/usr/bin/env python3
"""Exact fixed-sector and ideal control checks, with no SK/QPU dependency."""
from fractions import Fraction as F
from collections import defaultdict


def paths(n, start=1):
    p = [(start,)]
    for _ in range(n):
        p = [x+(j,) for x in p for j in (x[-1]-1,x[-1]+1) if 1 <= j <= 4]
    return p


P10 = paths(10)
d = {a:sum(p[-1]==a for p in P10) for a in (1,3)}
r = {a:sum(p[-1]==a for p in paths(8)) for a in (1,3)}
assert d=={1:34,3:55} and r=={1:13,3:21}
for i in range(1,10):
    for a in (1,3):
        backtracks={p[:i]+p[i+2:] for p in P10 if p[-1]==a and p[i-1]==p[i+1]}
        assert len(backtracks)==r[a]
assert [(4*r[a]-d[a])%5 for a in (1,3)]==[3,4]
assert len([p for p in P10 if p[8:]==(1,2,1)])==13
assert all(p[-1]==1 for p in P10 if p[8:]==(1,2,1))
print("ten-strand two-sector dimensions, determinant phases and gated embedding")


def inverse(w):
    return tuple(-x for x in reversed(w))


def reduce_free(w):
    a=[]
    for x in w:
        if a and a[-1]==-x: a.pop()
        else: a.append(x)
    return tuple(a)


def substitute(a,w):
    return reduce_free(z for x in w for z in (a[x-1] if x>0 else inverse(a[-x-1])))


def artin(w,n=4):
    a=[(i,) for i in range(1,n+1)]
    for s in w:
        i,j=abs(s),abs(s)+1
        m=[(u,) for u in range(1,n+1)]
        if s>0:
            m[i-1],m[j-1]=(i,j,-i),(i,)
        else:
            m[i-1],m[j-1]=(j,),(-j,i,j)
        a=[substitute(a,z) for z in m]
    return a


s=(2,1,3,2)
assert artin(s+(1,))==artin((3,)+s)
assert artin(s+(3,))==artin((1,)+s)
print("exact two-strand-block transport in the free-group Artin action")


# Z[phi] in the basis (1,phi), with phi^2=1+phi. Fractions are exact.
def plus(x,y):
    return (x[0]+y[0],x[1]+y[1])


def times(x,y):
    a,b=x
    c,d=y
    return (a*c+b*d,a*d+b*c+b*d)


def power(x,n):
    z=(1,0)
    for _ in range(n): z=times(z,x)
    return z


phi=(0,1)
phiinv=(-1,1)
assert times(phi,phiinv)==(1,0)
weights={1:(1,0),2:phi,3:phi,4:(1,0)}


def cap_diagonal(p,j):
    # j is the middle-height position of a two-step pair.
    a,u,b=p[j-1:j+2]
    if a!=b: return (0,0)
    inv_a=phiinv if a in (2,3) else (1,0)
    return times(phiinv,times(weights[u],inv_a))


def weight_sum(ps,predicate):
    out=(0,0)
    for p in ps:
        out=plus(out,times(weights[p[-1]],predicate(p)))
    return out


for active in (8,10,12):
    for h in (1,2,3):
        N=active+2*h
        ps=paths(N)
        def mask(p):
            z=(1,0)
            for j in range(active+1,N,2):
                z=times(z,cap_diagonal(p,j))
            return z
        assert weight_sum(ps,lambda p:(1,0))==power(phi,N)
        assert weight_sum(ps,mask)==power(phi,active)
        # Q is the minus-eigenspace of the ideal determinant-one marker:
        # one antisymmetric logical pair and one unused local direction.
        local_vac=[p for p in paths(8) if p[-1]==1]
        code=[p for p in local_vac if p[4]==1]
        changing=code[:2]
        unused=next(p for p in local_vac if p not in code)
        def two_q_mask(p):
            q2=1 if p[:9] in changing else 2 if p[:9]==unused else 0
            return times((q2,0),mask(p))
        # 2 Tr(QP)=4 phi^(active-8) in the unnormalized path weights.
        want=times((4,0),power(phi,active-8))
        assert weight_sum(ps,two_q_mask)==want
        j=1
        pin=lambda p:mask(p[:N+1])
        assert weight_sum(paths(N+j),pin)==times(phi,power(phi,active))
print("exact suffix Markov weights, cap conjunction trace and rank-two defect")


# Exact Gaussian-integral entries (ordinary complex integers are exact for
# these +/-1, +/-i matrices). Anti-commuting determinant-one generators have
# commutator -I; the control limits it to the intersection.
def mm(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]


def star(A):
    return [[x.conjugate() for x in r] for r in zip(*A)]


def comm(A,B):
    return mm(mm(mm(A,B),star(A)),star(B))


I=[[1,0],[0,1]]
X=[[0,1j],[1j,0]]
Z=[[1j,0],[0,-1j]]
for p in (False,True):
    for q in (False,True):
        z=comm(X if p else I,Z if q else I)
        assert z==([[-1,0],[0,-1]] if p and q else I)
# A balanced repeated conjunction also exercises a shared true/false bit.
for p in range(8):
    a,b,c=[bool(p&(1<<i)) for i in range(3)]
    assert ((a and b) and (a and c)) == (a and b and c)
print("exact nontrivial commutator restricted to the intersection of controls")
