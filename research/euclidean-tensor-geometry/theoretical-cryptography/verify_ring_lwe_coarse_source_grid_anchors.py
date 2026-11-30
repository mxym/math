#!/usr/bin/env python3
"""Exact rational tests of public anchors and the reversible-cleanup norm identity."""
from fractions import Fraction as F
from itertools import product
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def qnorm(x,G):
    return sum(a*b*G[i][j] for i,a in enumerate(x) for j,b in enumerate(x))


def power_square_at_least(s):
    t=1
    while t*t < s:
        t*=2
    return t


def cosets_and_geometry():
    rng=Random(20261130)
    anchors=0
    signs=0
    for n in range(2,9):
        G=tuple(tuple(F(16+n+2*i) if i==j else F((-1)**(i+j),4)
                      for j in range(n)) for i in range(n))
        B2=max(G[i][i] for i in range(n))
        K=n+(2*n-1).bit_length()+4
        q=power_square_at_least((1<<(6*n))*B2)
        qp=power_square_at_least(4*B2*K)
        assert q%qp==0 and qp>2
        assert F(q*q,qp*qp) > F(1<<(5*n-3),K)
        t=q//qp
        coords=tuple(rng.randrange(q) for _ in range(n))
        for _ in range(64):
            a=tuple((c+t//2)%t-t//2 for c in coords)
            assert all((a[i]-coords[i])%t==0 for i in range(n))
            assert -t/2<=min(a) and max(a)<t/2
            assert qnorm(tuple(F(i,q) for i in a),G) <= F(n,16)
            k=tuple(rng.randrange(q) for _ in range(n))
            h=tuple(t*rng.randrange(qp) for _ in range(n))
            assert (dot(k,h)%q)==(dot(tuple(i%qp for i in k),h)%q)
            anchors+=1
            coords=tuple(rng.randrange(q) for _ in range(n))
        vals=[]
        residues=set()
        for s in product((-1,1),repeat=n):
            v=tuple(F(j,qp) for j in s)
            vals.append(qnorm(v,G))
            residues.add(tuple((j*t)%q for j in s))
            signs+=1
        assert len(residues)==2**n
        assert sum(vals)/len(vals)==sum(G[i][i] for i in range(n))/(qp*qp)
        assert sum(x<n for x in vals) >= F(4*K-1,4*K)*len(vals)
    return anchors,signs


def inverse_rotate(w,a):
    return (w[0]*a[0]+w[1]*a[1],-w[0]*a[1]+w[1]*a[0])


def norm_identity():
    Ws=((F(1),F(0)),(F(0),F(1)),(F(-3,5),F(4,5)),(F(-1),F(0)))
    rng=Random(103)
    cases=0
    for q,k in ((16,2),(16,4),(16,8),(32,2),(32,4),(32,8)):
        # Retain the coset modulo k; q' = q/k.
        for _ in range(48):
            mu=tuple(F(rng.randrange(1,7)) for i in range(q))
            total=sum(mu)
            w=tuple(rng.choice(Ws) for i in range(q))
            E=F(0)
            mixed=F(0)
            for c in range(k):
                ids=range(c,q,k)
                z=sum(mu[i] for i in ids)
                mean=tuple(sum(mu[i]*w[i][j] for i in ids)/z for j in range(2))
                E+=z/total*(1-dot(mean,mean))
                for i,j in product(ids,repeat=2):
                    out=inverse_rotate(w[i],w[j])
                    d=(out[0]-1)**2+out[1]**2
                    assert inverse_rotate(w[j],w[j])==(1,0)
                    assert d==sum((a-b)**2 for a,b in zip(w[i],w[j]))
                    mixed+=mu[i]*mu[j]*d/(z*total)
            assert 2*E==mixed
            cases+=1
    return cases


if __name__=="__main__":
    counts=cosets_and_geometry()+(norm_identity(),)
    assert counts==(448,508,288),counts
    print("PASS source-grid anchors: public cosets, short sign points, inverse norm", counts)
