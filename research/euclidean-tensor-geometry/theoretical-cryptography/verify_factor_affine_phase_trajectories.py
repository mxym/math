#!/usr/bin/env python3
"""Finite exact checks for FactorAffinePhaseTrajectories.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def dot(u,v,p):
    return sum(x*y for x,y in zip(u,v))%p


def vplus(p,*pts):
    return tuple(sum(xx)%p for xx in zip(*pts))


def affine_set(base,vecs,p):
    return frozenset(tuple((b+sum(c*v[j] for c,v in zip(cs,vecs)))%p
                           for j,b in enumerate(base))
                     for cs in product(range(p),repeat=len(vecs)))


def classify(P,Z,p):
    roots=[(Q(1),Q(0)),(Q(-1),Q(0))]
    scale=1
    if p==3:
        # Imaginary coordinate represents its coefficient of sqrt(3).
        roots=[(Q(1),Q(0)),(Q(-1,2),Q(1,2)),(Q(-1,2),Q(-1,2))]
        scale=3
    vals={}
    for y in Z:
        z0=z1=Q(0)
        for x,w in P.items():
            u,v=roots[dot(x,y,p)]
            z0+=u*w
            z1+=v*w
        if z0*z0+scale*z1*z1 > Q(1,4):
            vals[y]=min(range(p),key=lambda e:(z0-roots[e][0])**2+
                                                scale*(z1-roots[e][1])**2)
    return frozenset(x for x in Z if all(dot(x,y,p)==a for y,a in vals.items())), vals


def fiber_tests():
    rng=Random(172)
    counts=0
    variety=set()
    for p,k in ((2,1),(2,2),(2,4),(3,1),(3,2),(3,3)):
        Z=list(product(range(p),repeat=k))
        for h in range(k+1):
            for _ in range(9):
                base=rng.choice(Z)
                vecs=[rng.choice(Z) for i in range(h)]
                B=affine_set(base,vecs,p)
                variety.add((p,k,len(B)))
                for bad in (None,rng.choice(Z)):
                    eta=Q(1,32*p) if bad is not None else Q(0)
                    PS={x:(1-eta)/len(B) for x in B}
                    if bad is not None:
                        PS[bad]=PS.get(bad,0)+eta
                    BC,vals=classify(PS,Z,p)
                    assert BC==B
                    assert len(vals)*len(B)==len(Z)
                    counts+=1
                for h2 in range(k+1):
                    C=affine_set(rng.choice(Z),[rng.choice(Z) for i in range(h2)],p)
                    if B!=C:
                        m=len(B&C)
                        assert Q(m,max(len(B),len(C))) <= Q(1,p)
                        assert Q(m*m,len(B)*len(C)) <= Q(1,p)
    return counts,len(variety)


def support_switch():
    # Held-out z lie in a nontrivial affine subspace. Active Hadamard
    # switches full fibers to an affine singleton, keeping a mod-4
    # phase whose low digit contains a quadratic.
    roots=[(1,0),(0,1),(-1,0),(0,-1)]
    active=[(0,),(1,)]
    turns=0
    for ah,bh,c in product((0,1),repeat=3):
        for z0,z1 in product((0,1),repeat=2):
            z=(z0,z1,z0^z1)
            a=(ah*z[0]+bh*z[1]+c)%2
            f=z[0]*z[1]+2*((z[0]+z[1]+c)%2)
            ws=[roots[(f+2*a*b)%4] for b in (0,1)]
            out=[(Q(ws[0][0]+(-1)**b*ws[1][0],2),
                  Q(ws[0][1]+(-1)**b*ws[1][1],2)) for b in (0,1)]
            assert out[a]==roots[f]
            P={(b,):re*re+im*im for b,(re,im) in enumerate(out)}
            assert classify(P,active,2)[0]==frozenset({(a,)})
            # Reverse with symbols multiplied by sqrt(2); the
            # row has exactly the input mod-4 phase digits.
            rev=[(out[a][0]*(-1)**(a*b),out[a][1]*(-1)**(a*b)) for b in (0,1)]
            assert rev==ws
            R={(b,):(re*re+im*im)/2 for b,(re,im) in enumerate(rev)}
            assert classify(R,active,2)[0]==frozenset(active)
            turns+=2
    return turns


def repair_affine():
    sets=0
    hits=0
    for p,n,u in ((2,5,2),(3,3,2),(3,2,3)):
        Z=list(product(range(p),repeat=n))
        affine={x:tuple((c+sum((j+c+1)*v for j,v in enumerate(x)))%p
                        for c in range(u)) for x in Z}
        corruption={Z[0],Z[-1]} if len(Z)>=16 else {Z[0]}
        noisy={x:(tuple((v+1)%p for v in h) if x in corruption else h)
               for x,h in affine.items()}
        for x in corruption:
            cnt=Counter()
            for v,w in product(Z,repeat=2):
                vx,wx,y=vplus(p,x,v),vplus(p,x,w),vplus(p,x,v,w)
                ret=tuple((a+b-c)%p for a,b,c in zip(noisy[vx],noisy[wx],noisy[y]))
                cnt[ret]+=1
            assert cnt[affine[x]]*2>len(Z)**2
            assert 2*len(Z)**2-2*cnt[affine[x]] <= 6*len(corruption)*len(Z)
            hits+=len(Z)**2
            sets+=1
    return sets,hits


def phase_delta_tests():
    p=2
    Z=list(product((0,1),repeat=4))
    F={x:x[0]*x[1]+2*x[2]*x[3] for x in Z}
    shift={x:(f+1)%8 for x,f in F.items()}
    # The shift is the same ray but its high digit now has degree four;
    # the top squarefree coefficient is parity over the full cube.
    assert sum(shift[x]>>2 for x in Z)%2 == 1
    asserts=0
    for r in (1,2,3):
        q=2**r
        for a,b in product(range(q),repeat=2):
            G={x:sum((((F[x]>>j)&1)^(((a>>j)&1)*x[0])^(((b>>j)&1)*x[1]*x[2]))<<j
                     for j in range(r)) for x in Z}
            hist=Counter((F[x]-G[x])%q for x in Z)
            for c in range(q):
                if len(hist)>1:
                    assert (len(Z)-hist[c])*2**(4*r) >= len(Z)
                asserts+=1
    return asserts


if __name__ == "__main__":
    print("EXACT perturbed fibers/dimension types",*fiber_tests())
    print("EXACT support changes",support_switch())
    print("EXACT vector corrections/query pairs",*repair_affine())
    print("EXACT digit-separation residues",phase_delta_tests())
    print("PASS")
