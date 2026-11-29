#!/usr/bin/env python3
"""Exact small synthetic checks of the Gaussian-to-circulation identities.

This does not implement a matching sampler, a Gaussian sampler, or any
cryptographic task. Finite enumerations only exercise the paper's identities.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial, gcd, prod
from random import Random
import sympy as S

RNG=Random(710369)


def bern_shift(p, r, step):
    out=defaultdict(Q)
    for j,w in p.items():
        out[j]+=w*(1-r)
        out[j+step]+=w*r
    return dict(out)


def finite_jacobi():
    count=0
    for theta in (Q(1,2),Q(1,3),Q(1,5)):
        for bc in (-1,0,1):
            for t in (2,5,8,12):
                p={0:Q(1)}
                for j in range(1,t+1):
                    a=theta**(2*j-1-bc)
                    b=theta**(2*j-1+bc)
                    p=bern_shift(p,a/(1+a),1)
                    p=bern_shift(p,b/(1+b),-1)
                assert sum(p.values())==1
                w=2*t+4
                direct={k:theta**(k*k-bc*k) for k in range(-w,w+1)}
                z=sum(direct.values())
                err=sum(abs(p.get(k,0)-v/z) for k,v in direct.items())/2
                direct_tail=2*theta**(w*(w+1))/(1-theta**(2*w+2))
                bit_tail=2*theta**(2*t)/(1-theta**2)
                assert err<=direct_tail+bit_tail
                count+=1
    return count


def incidence(edges,x,vertices):
    y=[0]*vertices
    for (u,v),a in zip(edges,x):
        y[u]+=a
        y[v]-=a
    return tuple(y)


def matching_identities():
    fixtures=[
        (3,((0,1),(1,2),(2,0)),(0,0,0)),
        (3,((0,1),(1,2),(2,0)),(1,0,0)),
        (3,((0,1),(0,2),(2,1),(1,0)),(0,1,-1,0)),
        (4,((0,1),(1,2),(2,3),(3,0)),(0,0,0,0)),
        (2,((0,1),(0,1),(1,0)),(1,-1,1)),
    ]
    assignments=matchings=0
    for nv,edges,h in fixtures:
        micro=[e for e in edges for j in range(2)]
        # One retained positive bit and one complemented negative bit.
        odds=[Q(1+RNG.randrange(5),1+RNG.randrange(5)) for e in micro]
        d=tuple(-a for a in incidence(edges,[a-1 for a in h],nv))
        caps=[sum(v==j for u,v in micro)+d[j] for j in range(nv)]
        assert min(caps)>=0 and sum(caps)==len(micro)
        clones=[v for v,c in enumerate(caps) for j in range(c)]
        multiplicity=prod(factorial(c) for c in caps)
        by_bits=defaultdict(Q)
        for pi in permutations(range(len(clones))):
            b=[]
            for (u,v),j in zip(micro,pi):
                k=clones[j]
                if k not in (u,v): break
                b.append(int(k==u))
            else:
                assert incidence(micro,b,nv)==d
                by_bits[tuple(b)]+=prod(w for w,a in zip(odds,b) if a)
                matchings+=1
        W=Q(0); C=Q(0); expected={}
        for b in product((0,1),repeat=len(micro)):
            z=[r-1+b[2*i]+b[2*i+1] for i,r in enumerate(h)]
            assert (incidence(edges,z,nv)==(0,)*nv)==(incidence(micro,b,nv)==d)
            if incidence(micro,b,nv)!=d: continue
            value=prod(w for w,a in zip(odds,b) if a)
            C+=value/prod(1+w for w in odds)
            W+=value
            expected[b]=multiplicity*value
            assignments+=1
        assert by_bits==expected
        assert C==W/prod(1+w for w in odds)
    return assignments,matchings


def balancing():
    count=0
    for n in range(2,7):
        for trial in range(8):
            u=[RNG.randrange(-20,21) for j in range(n)]
            v=[RNG.randrange(-20,21) for j in range(n)]
            d=[[RNG.randrange(25) if i!=j else 0 for j in range(n)]
               for i in range(n)]
            a=[[u[i]+v[j]-d[i][j] for j in range(n)] for i in range(n)]
            K=10
            total=Q(0); removed=Q(0)
            for pi in permutations(range(n)):
                chi=sum(a[i][pi[i]] for i in range(n))
                slack=sum(d[i][pi[i]] for i in range(n))
                assert chi==sum(u)+sum(v)-slack
                ratio=Q(2)**(-slack)
                total+=ratio
                if max(d[i][pi[i]] for i in range(n))>K:
                    removed+=ratio
                count+=1
            assert total>=1 and removed/total<=factorial(n)*Q(2)**(-K)
    return count


def cyclotomic_chart():
    count=0
    for p,a,r,d,b in ((3,1,5,1,0),(3,1,5,1,2),(3,1,7,1,1),
                       (3,2,5,1,0),(3,1,5,2,0)):
        M=p**a*r**d*2**b
        T=2**max(0,b-1)
        L=p**a*r**d*T
        deg=int(S.totient(M))
        @S.cacheit
        def trace(k):
            return sum(j*S.mobius(M//j) for j in S.divisors(gcd(M,k)))
        def inner(x,y,conjugate=True):
            return sum(a*b*trace((i-j if conjugate else i+j)%M)
                       for i,a in x.items() for j,b in y.items())
        B=[]
        for i,j,k in product(range(p**(a-1)),range(r**(d-1)),range(T)):
            off=(i*(M//p**a)+j*(M//r**d)+k*(M//2**b))
            for g,h in product(range(1,p),range(1,r)):
                vals=defaultdict(Q)
                for dg,ag in ((g,1),(0,-1)):
                    for dh,ah in ((h,1),(0,-1)):
                        vals[(off+dg*(M//p)+dh*(M//r))%M]+=Q(ag*ah,L)
                B.append(((i,j,k),g,h,dict(vals)))
        assert len(B)==deg
        pairing=S.Matrix([[inner(x,{k:Q(1)},False) for k in range(deg)]
                          for _,_,_,x in B])
        assert all(x.q==1 for x in pairing) and abs(pairing.det())==1
        for I,i,j,x in B:
            for J,k,l,y in B:
                want=Q((1+(i==k))*(1+(j==l)),L) if I==J else 0
                assert inner(x,y)==want
                count+=1
    return count


if __name__=="__main__":
    print("PASS finite Jacobi products",finite_jacobi(),flush=True)
    print("PASS weighted flow assignments and matching multiplicities",
          matching_identities(),flush=True)
    print("PASS balancing and codifferent chart",
          balancing(),cyclotomic_chart(),flush=True)
