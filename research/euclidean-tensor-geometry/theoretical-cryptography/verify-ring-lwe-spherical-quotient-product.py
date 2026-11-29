#!/usr/bin/env python3
"""Finite algebra checks for the known spherical quotient heat-kernel proof."""
from fractions import Fraction as Fr
from itertools import product
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mul(a,b,q):
    n=len(a)
    out=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            u=i+j
            out[u%n]+=x*y*(1 if u<n else -1)
    return tuple(x%q for x in out)


def bar(a,q):
    return (a[0],)+tuple((-x)%q for x in a[:0:-1])


def code(A,R,q):
    return {sum((mul(a,x,q) for a in A),()) for x in R}


def discrete_checks():
    rng=Random(321)
    atoms=hull=tally=0
    for n,q,count in ((2,3,None),(2,5,None),(4,3,80),(4,5,30),(8,3,4)):
        # At n=8 keep the code as a generator test, not a full mask enumeration.
        R=list(product(range(q),repeat=n))
        zero=(0,)*n
        en=(tuple(tuple(int(i==j) for i in range(n)) for j in range(n)))
        Aseq=(product(R,repeat=2) if count is None else ((rng.choice(R),rng.choice(R)) for _ in range(count)))
        for A in Aseq:
            C=code(A,R,q)
            gens=[sum((mul(a,x,q) for a in A),()) for x in en]
            observed={v for v in C if all(dot(v,w)%q==0 for w in gens)}
            norm=[mul(bar(a,q),a,q) for a in A]
            S=tuple(sum(x)%q for x in zip(*norm))
            predicted={sum((mul(a,x,q) for a in A),()) for x in R if mul(S,x,q)==zero}
            assert predicted==observed
            hull+=len(C)
            if n<=4 and mul(*A,q)!=zero:
                N=2*n
                has_partition=False
                for mask in range(1,(1<<N)-1):
                    if all(tuple(x if mask>>j&1 else 0 for j,x in enumerate(w)) in C for w in gens):
                        has_partition=True
                        break
                if has_partition:
                    for eps in product((1,-1),repeat=2):
                        B=tuple(tuple((eps[i]*(-1)**j*x)%q for j,x in enumerate(a)) for i,a in enumerate(A))
                        if code(B,R,q)==C:
                            break
                    else:
                        raise AssertionError("Missing forced sign symmetry")
                    atoms+=1
                tally+=1
    return hull,tally,atoms


def local_probabilities():
    # F_9 with conjugation z -> -z, all fixed-row signs.
    r,q,ell=3,3,2
    R=list(product(range(q),repeat=2))
    zero=(0,0)
    units=R[1:]
    Q=len(R)
    expect=1+(Q-1)*(r**ell-1)//(r-1)
    for eps in product((1,-1),repeat=ell):
        survived=0
        for A in product(R,repeat=ell):
            B=tuple(tuple(e*x%q for x in bar(a,q)) for e,a in zip(eps,A))
            survived+=((all(v==zero for v in A)) or
                        any(tuple(mul(a,u,q) for a in A)==B for u in units))
        assert survived==expect
    # Zero-probability in the split dot-product sectors and the norm fibers.
    cases=0
    for q in (3,5,7):
        for ell in (2,3):
            labels=list(product(range(q),repeat=ell))
            assert sum(dot(a,b)%q==0 for a,b in product(labels,repeat=2))==q**ell+(q**ell-1)*q**(ell-1)
            cases+=len(labels)**2
    fibers={b:0 for b in range(3)}
    for v in R:
        n=mul(v,bar(v,3),3)
        assert n[1]==0
        fibers[n[0]]+=1
    assert fibers=={0:1,1:4,2:4}
    return cases


def matrix_mul(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]


def mat_eye(N):
    return [[int(i==j) for j in range(N)] for i in range(N)]


def oblique_axes():
    rng=Random(7151)
    passed=0
    for N in range(2,8):
        for q in (3,5,7):
            for _ in range(50):
                decl=[rng.choice((1,q)) for _ in range(N)]
                U=[[decl[i] if i==j else 0 for j in range(N)] for i in range(N)]
                V=[[Fr(1,decl[i]) if i==j else 0 for j in range(N)] for i in range(N)]
                for _ in range(9):
                    i,j=rng.sample(range(N),2)
                    c=rng.choice((-2,-1,1,2))
                    E,F=mat_eye(N),mat_eye(N)
                    E[i][j],F[i][j]=c,-c
                    U,V=matrix_mul(U,E),matrix_mul(F,V)
                s=rng.randrange(1,N)
                P=matrix_mul([x[:s] for x in U],V[:s])
                assert matrix_mul(P,P)==P
                qt=list(zip(*P))
                vals=[dot([q*x for x in u],[q*(int(i==j)-y) for j,y in enumerate(u)])
                      for i,u in enumerate(qt)]
                assert all(x.denominator==1 for u in qt for x in (q*z for z in u))
                defect=sum((P[i][j]-P[j][i])**2 for i in range(N) for j in range(N))
                assert 2*sum(vals)==-q*q*defect
                if defect:
                    assert min(vals)<=-1
                    passed+=1
    return passed


def small_hull_boundary():
    # Repetition hull provides a genuine noncoordinate orthogonal split.
    q=3
    P=[[Fr(1,3)]*3 for _ in range(3)]
    assert matrix_mul(P,P)==P
    tested=0
    for x in product(range(-3,4),repeat=3):
        if sum(x)%3==0:
            y=[dot(p,x) for p in P]
            assert all(z.denominator==1 for z in y) and sum(y)%3==0
            tested+=1
    return tested


if __name__=="__main__":
    print("PASS finite hulls and forced sign symmetry:",discrete_checks())
    print("PASS independent sector and conjugation counts:",local_probabilities())
    print("PASS oblique negative-axis certificates:",oblique_axes())
    print("PASS noncoordinate small-hull example:",small_hull_boundary())
