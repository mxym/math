#!/usr/bin/env python3
"""Exact synthetic checks of the one-width lifting identities, not a sampler."""
from fractions import Fraction as F
from itertools import product
import random

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def minus(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(t,a): return tuple(t*x for x in a)
def tr(A): return [list(r) for r in zip(*A)]
def mm(A,B): return [[dot(r,c) for c in tr(B)] for r in A]
def mv(A,u): return tuple(dot(r,u) for r in A)
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def msum(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mscale(t,A): return [[t*x for x in r] for r in A]

def invdet(A):
    n=len(A)
    R=[list(map(F,a))+b for a,b in zip(A,eye(n))]
    d=F(1)
    for i in range(n):
        j=next(j for j in range(i,n) if R[j][i])
        if j!=i: R[j],R[i]=R[i],R[j]; d=-d
        p=R[i][i];d*=p
        R[i]=[x/p for x in R[i]]
        for j in range(n):
            if j!=i:
                q=R[j][i]
                R[j]=[x-q*y for x,y in zip(R[j],R[i])]
    return [r[n:] for r in R],d

def gs(basis):
    out=[]
    for x in basis:
        v=x
        for b in out: v=minus(v,scale(dot(v,b)/dot(b,b),b))
        assert dot(v,v)>0
        out.append(v)
    assert all(dot(x,y)==0 for i,x in enumerate(out) for y in out[:i])
    return out

def period_fixtures(rng):
    count=proper=0
    for n in (1,2,3,5,8):
        for _ in range(45):
            # Given lattice basis L and n candidate periods with odd
            # coordinate determinant, often spanning a proper sublattice.
            L=[[F(rng.randrange(-3,4),rng.randrange(1,16)) if j>i
                    else F(rng.randrange(1,8),11) if i==j else F(0)
                for j in range(n)] for i in range(n)]
            Z=[[F(rng.randrange(-7,8)) if j>i
                   else F(rng.randrange(1,12,2)) if i==j else F(0)
                for j in range(n)] for i in range(n)]
            basis=tr(mm(L,Z))
            _,detZ=invdet(Z)
            assert detZ.denominator==1 and detZ.numerator%2==1
            if detZ>1: proper+=1
            U=gs(basis)
            orig=tuple(F(rng.randrange(-13,14)*2**117,rng.randrange(1,21))
                       +F(1,2**175) for _ in range(n))
            residue=orig
            a=(F(0),)*n
            for i in range(n-1,-1,-1):
                t=dot(residue,U[i])/dot(U[i],U[i])
                k=(t+F(1,2))//1
                change=scale(k,basis[i])
                a=plus(a,change)
                residue=minus(residue,change)
            assert plus(a,residue)==orig
            Linv,_=invdet(L)
            assert all(x.denominator==1 for x in mv(Linv,a))
            assert all(abs(dot(residue,x))<=dot(x,x)/2 for x in U)
            assert dot(residue,residue)<=sum(dot(x,x) for x in U)/4
            count+=1
    return count,proper

def telescoping_fixtures(rng):
    ratios=completed=clip_large=0
    for n,steps in product((1,2,3),(1,2,3,4,5,7)):
        for _ in range(12):
            # Formal base-two Gaussian weights on a finite synthetic grid
            # keep the exact AIS cancellation rational.
            delta=tuple(rng.randrange(-2,3) for i in range(n))
            points=list(product(range(-2,3),repeat=n))
            center=lambda j:scale(j,delta)
            weight=lambda x,j:F(2)**(-dot(minus(x,center(j)),minus(x,center(j))))
            target=sum(weight(x,steps) for x in points)/sum(weight(x,0) for x in points)
            est=F(1)
            for j in range(steps):
                base=sum(weight(x,j) for x in points)
                moment=F(0)
                for x in points:
                    log_weight=2*dot(minus(x,center(j)),delta)-dot(delta,delta)
                    a=F(2)**log_weight
                    assert a==weight(x,j+1)/weight(x,j)
                    moment+=weight(x,j)*a/base
                est*=moment;ratios+=1
            assert est==target
            if n==1 and steps<=4:
                chain=[[(x,weight(x,j)/sum(weight(y,j) for y in points))
                        for x in points] for j in range(steps)]
                exact=clipped=over=F(0)
                for u in product(*chain):
                    W=prob=F(1)
                    for j,(x,p) in enumerate(u):
                        W*=weight(x,j+1)/weight(x,j);prob*=p
                    exact+=prob*W
                    clipped+=prob*min(W,2)
                    over+=prob*max(W-2,0)
                assert exact==target and exact-clipped==over
                if over>0: clip_large+=1
                completed+=1
    return ratios,completed,clip_large

def complete_square(rng):
    gaussian=tilts=0
    for n,cols in product((1,2,3,5),(1,2,4)):
        for trial in range(25):
            r2=F(rng.randrange(1,22),rng.randrange(1,12))
            T=[[F(rng.randrange(-10,11),19) if trial%3!=0 or j==0 else F(0)
                for j in range(cols)] for _ in range(n)]
            TT=tr(T)
            S=msum(mscale(r2,eye(n)),mm(T,TT))
            SI,detS=invdet(S)
            J=msum(eye(cols),mscale(1/r2,mm(TT,T)))
            Ji,detJ=invdet(J)
            assert detS==r2**n*detJ
            x=tuple(F(rng.randrange(-20,21),17) for _ in range(n))
            z=mv(Ji,scale(1/r2,mv(TT,x)))
            y=minus(x,mv(T,z))
            assert dot(y,y)/r2+dot(z,z)==dot(x,mv(SI,x))
            gaussian+=1
            v=tuple(F(rng.randrange(-11,12),13) for _ in range(n))
            k=F(rng.randrange(-25,26),23)
            w=minus(x,scale(r2*k,v))
            assert -dot(x,x)/r2+2*k*dot(x,v)==-dot(w,w)/r2+r2*k*k*dot(v,v)
            tilts+=1
    return gaussian,tilts

def constant_checks():
    # log(2)>2/3 follows from the positive expansion of
    # 2 atan h(1/3); log(2)<1 follows from the exponential series.
    ell=F(2,3); p=F(22,7)
    assert 16*p*p/F(2**16) < F(1,128)
    for H in (1,2,7,100,73_191):
        v=F(1,128*(H+1))
        assert v<=ell/4 and 2*v/ell<1
        assert ell*ell/(4*v)>H
    e=F(1,8)
    assert e/(1-e)==F(1,7)
    assert F(1,2)-F(1,7)-F(1,64)>F(1,4)
    assert (1-e)/(2*(1+e))==F(7,18)
    # e^2>5 and e^10>64 certify the A=4 net bound with pi>3.
    assert 1+2+2+F(8,6)>5 and 1+10+50+F(1000,6)>64
    return 10

def main():
    rng=random.Random(8032)
    print("PASS short-period representatives/proper sublattices",period_fixtures(rng))
    print("PASS AIS steps/full trajectories/actual clipping",telescoping_fixtures(rng))
    print("PASS wider Gaussian completion/center tilts",complete_square(rng))
    print("PASS rational bound families",constant_checks())

if __name__=="__main__": main()
