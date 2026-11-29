#!/usr/bin/env python3
"""Exact finite checks for FactorLowDegreePhaseTrajectories.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def indices(p,n,d):
    def enum(n,d):
        if n == 0:
            yield ()
        else:
            for a in range(min(p-1,d)+1):
                for x in enum(n-1,d-a):
                    yield (a,)+x
    return sorted(enum(n,d),key=lambda x:(sum(x),x))


def val(F,y,p):
    acc=0
    for a,c in F.items():
        t=c
        for x,e in zip(y,a):
            t=t*pow(x,e,p)%p
        acc+=t
    return acc%p


def newton(a,y,p):
    v=1
    for e,x in zip(a,y):
        for i in range(e):
            v=v*(x-i)%p
    return v


def interpolate(values,p,n,d):
    N={}
    for a in indices(p,n,d):
        dd=newton(a,a,p)
        assert dd
        u=values[a]-sum(v*newton(b,a,p) for b,v in N.items())
        N[a]=u*pow(dd,-1,p)%p
    return N


def expand_terms(F,n,k,p):
    f0={}
    rem={}
    for a,c in F.items():
        if any(a[:k]):
            rem.setdefault(a[:k],{})[a[k:]]=c
        else:
            f0[a[k:]]=c
    return f0,rem


def reconstruct(F,n,k,p,b,z):
    f0,rem=expand_terms(F,n,k,p)
    return (val(f0,z,p)+val({a:val(P,z,p) for a,P in rem.items()},b,p))%p


def cube_predict(oracle,p,n,d,x,A):
    v=0
    for mask in range(1,1<<(d+1)):
        Y=[a for i,a in enumerate(A) if (mask>>i)&1]
        y=tuple((x[j]+sum(a[j] for a in Y))%p for j in range(n))
        v+=(-1 if len(Y)%2==0 else 1)*oracle[y]
    return v%p


def polynomial_tests():
    rng=Random(170)
    pols=pts=cubes=0
    for p,n,d in ((2,3,1),(2,4,3),(2,5,4),(3,3,2),(3,3,4),(5,3,3)):
        allx=list(product(range(p),repeat=n))
        for _ in range(8):
            F={a:rng.randrange(p) for a in indices(p,n,d)}
            vals={y:val(F,y,p) for y in allx}
            order=indices(p,n,d)
            N=interpolate({y:vals[y] for y in order},p,n,d)
            for y in allx:
                assert vals[y] == sum(c*newton(a,y,p) for a,c in N.items())%p
                cut=rng.randrange(n+1)
                assert vals[y] == reconstruct(F,n,cut,p,y[:cut],y[cut:])
                pts+=1
            for _ in range(20):
                x=rng.choice(allx)
                A=tuple(rng.choice(allx) for _ in range(d+1))
                assert cube_predict(vals,p,n,d,x,A) == vals[x]
                cubes+=1
            pols+=1
    return pols,pts,cubes


def one_repair_experiment(p,n,d,F,errors,selected):
    xs=list(product(range(p),repeat=n))
    true={x:val(F,x,p) for x in xs}
    noisy={x:(v+int(x in errors))%p for x,v in true.items()}
    assert true[selected] != noisy[selected]
    counts=Counter()
    for dirs in product(xs,repeat=d+1):
        counts[cube_predict(noisy,p,n,d,selected,dirs)]+=1
    bad=sum(counts.values())-counts[true[selected]]
    assert 2*bad < sum(counts.values())
    # The exact marginal union bound applies, even including degenerate cubes.
    assert bad*len(xs) <= (2**(d+1)-1)*len(errors)*sum(counts.values())
    return sum(counts.values()),bad


def repairs():
    T=E=0
    for p,n,d,F,errors in (
      (2,4,2,{(1,1,0,0):1,(0,1,0,1):1},{(0,0,0,0)}),
      (2,4,2,{(0,0,1,1):1,(0,0,0,0):1},{(1,0,0,1)}),
      (3,3,1,{(0,1,0):2,(0,0,1):1},{(0,0,0),(2,1,2)}),
      (3,2,1,{(1,0):1,(0,1):2},{(1,0)})):
        for x in sorted(errors):
            j,k=one_repair_experiment(p,n,d,F,errors,x)
            T+=j
            E+=k
    return T,E


def re_inner(a,b):
    return a[0]*b[0]+a[1]*b[1]


def bin_transitions():
    # Exact 2-qubit Walsh, followed by c I + i s X on one wire.
    # Also use a nontrivial common rational unit phase.
    checked=0
    overlaps=0
    m=1000
    c=Q(m*m-1,m*m+1)
    s=Q(2*m,m*m+1)
    phase=Q(3,5),Q(4,5)
    keys=list(product((0,1),repeat=2))
    zs=list(product((0,1),repeat=3))
    for a0,a1,b0,b1 in product((0,1),repeat=4):
        def A(z):
            return (z[0]*z[1]+a0*z[0]+a1*z[2])%2
        def B(z):
            return (b0*z[0]+z[1]+b1*z[2])%2
        def C(z):
            return z[0]*z[1]*z[2]
        expected={}
        phases={}
        err=Q(0)
        for u,v in keys:
            for z in zs:
                normal=Q(sum((-1)**(x*y+A(z)*x+B(z)*y+C(z)+u*x+v*y)
                             for x,y in keys),2)
                sign=(-1)**((A(z)+u)*(B(z)+v)+C(z))
                assert normal == sign
                plus=Q(sum((-1)**(x*y+A(z)*x+B(z)*y+C(z)+(u^1)*x+v*y)
                           for x,y in keys),2)
                aa,bb=c*normal,s*plus
                ar=phase[0]*aa-phase[1]*bb
                ai=phase[0]*bb+phase[1]*aa
                out=u,v,*z
                expected[out]=sign
                phases[out]=ar,ai
                err+=(ar-phase[0]*sign)**2+(ai-phase[1]*sign)**2
                checked+=1
        assert err/32 < Q(1,128)**2
        # The mathematical angle grid has a near-correct phase;
        # using an explicit rational unit phase certificate, check the
        # exact target recovered even after the perturbation.
        for y,amp in phases.items():
            assert expected[y]*re_inner(phase,amp) > Q(9,10)
        def score(label):
            re=sum(label(x)*amp[0] for x,amp in phases.items())/32
            im=sum(label(x)*amp[1] for x,amp in phases.items())/32
            return re*re+im*im
        right=score(expected.__getitem__)
        wrong=score(lambda y: expected[y]*(-1)**(y[0]*y[1]*y[2]))
        assert right-wrong > Q(3,4)*Q(1,8)**2
        overlaps+=1
    return checked,overlaps


def support_tests():
    # Verify the elementary degree support bound on complete binary
    # families in tiny dimension, including loss of the constant term.
    n=3
    xs=list(product((0,1),repeat=n))
    cases=0
    for d in (0,1,2,3):
        terms=indices(2,n,d)
        for v in product((0,1),repeat=len(terms)):
            if not any(v):
                continue
            F=dict(zip(terms,v))
            vals=[val(F,x,2) for x in xs]
            assert sum(vals)*2**d >= len(xs)
            cases+=1
    return cases


if __name__ == "__main__":
    print("EXACT polynomial/interpolation points/cubes",*polynomial_tests())
    print("EXACT adversarial recovery cubes/incorrect",*repairs())
    print("EXACT perturbed local phase coordinates/overlap choices",*bin_transitions())
    print("EXACT nonzero support families",support_tests())
    print("PASS")
