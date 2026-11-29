#!/usr/bin/env python3
"""Exact triangle traces and affine Pauli-sector reconstructions."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

R = ((1,0),(0,1),(-1,0),(0,-1))


def gadd(a,b):
    return a[0]+b[0],a[1]+b[1]


def gmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def gscale(a,s):
    return a[0]*s,a[1]*s


def gsum(vs):
    s=(0,0)
    for a in vs:
        s=gadd(s,a)
    return s


def p(x):
    return x.bit_count()&1


def lin(B,x):
    s=0
    while x:
        l=x&-x
        s^=B[l.bit_length()-1]
        x^=l
    return s


def dd(x,y):
    return -1 if p(x&y) else 1


def qval(Q,x):
    return sum(a for w,a in Q.items() if x&w==w)&3


def phase_poly(n,rng,grade):
    pol={0:rng.randrange(4)}
    for j in range(1,min(n,grade)+1):
        for S in combinations(range(n),j):
            pol[sum(1<<k for k in S)]=rng.randrange(4) if j==1 else 2*rng.randrange(2)
    return pol


def pauli(p0,q0):
    x,z,a=p0
    y,w,b=q0
    return x^y,z^w,(a+b+2*p(x&w))&3


def pair_form(m,bilinear):
    blocks=[]
    todo=[1<<j for j in range(m)]
    while True:
        pick=next(((u,v) for u in todo for v in todo if bilinear(u,v)),None)
        if pick is None:
            return tuple(blocks),tuple(todo)
        u,v=pick
        blocks += [u,v]
        todo=[x^(u if bilinear(x,v) else 0)^(v if bilinear(x,u) else 0)
              for x in todo if x!=u and x!=v]


def mult_group(gen,x):
    out=(0,0,0)
    for j,g in enumerate(gen):
        if x >> j & 1:
            out=pauli(out,g)
    return out


def complex_fourier(values):
    k=len(values)
    return [gsum(gscale(a,dd(x,v)) for x,a in enumerate(values)) for v in range(k)]


def run(n,m,K,d,rng):
    D=1<<n
    M=1<<m
    BV=tuple(K[:m])
    BV_all=tuple(lin(BV,t) for t in range(M))
    Kinvs={lin(K,x):x for x in range(D)}
    assert len(Kinvs)==D
    qin,qout=(phase_poly(n,rng,2) for _ in range(2))
    # Independent fixed phase per variable; all evaluations arise from one polynomial.
    polys=[phase_poly(n,rng,3) for _ in range(3)]
    aa,ff,bb=([qval(Q,x) for x in range(D)] for Q in polys)

    def q3(x,z):
        return (qval(qin,x)+qval(qout,z) +
                2*p(x & Kinvs[z^d] & (M-1)))&3

    direct=(0,0)
    for x in range(D):
        for a in range(M):
            z=lin(K,x^a)^d
            pref=aa[x]+bb[z]+q3(x,z)
            for y in range(D):
                direct=gadd(direct,R[(pref+ff[y]+2*p(y&(x^z)))&3])

    hat=complex_fourier([R[q] for q in ff])
    slices={}
    for x in range(D):
        u=x^lin(K,x)^d
        rep=min(u^k for k in BV_all)
        slices.setdefault(rep,[]).append(x)
    s=len(slices).bit_length()-1
    assert 1<<s==len(slices)
    assert all(len(xs)==1<<(n-s) for xs in slices.values())
    compressed=(0,0)
    sref=None
    ranks=[]
    project_count=0
    for v0,X in slices.items():
        def q_at(x,t):
            return q3(x,x^v0^BV_all[t])
        c0=q_at(0,0)
        mcols=[]
        for j in range(m):
            a=1<<j
            col=0
            for i in range(n):
                x=1<<i
                dbl=(q_at(x,a)-q_at(x,0)-q_at(0,a)+c0)&3
                assert dbl in (0,2)
                col |= (dbl//2)<<i
            mcols.append(col)
        if sref is None:
            sref=tuple(mcols)
        else:
            assert tuple(mcols)==sref
        Ap=[(aa[x]+q_at(x,0))&3 for x in range(D)]
        Bt=[bb[x^v0] for x in range(D)]
        loc_t=[(q_at(0,t)-c0)&3 for t in range(M)]
        for x in range(D):
            for t in range(M):
                assert q_at(x,t)==(q_at(x,0)+loc_t[t]+2*p(x&lin(mcols,t)))&3

        def jpa(t):
            return BV_all[t],lin(mcols,t),0

        def bilinear(a,b):
            A,Z,_=jpa(a)
            B,S,_=jpa(b)
            return p((A&S)^(B&Z))

        ps,rad=pair_form(m,bilinear)
        dim=len(ps)
        r=dim//2
        c=len(rad)
        ranks.append(r)
        assert dim+c==m and len({lin(ps+rad,t) for t in range(M)})==M
        assert all(bilinear(rad_i,t)==0 for rad_i in rad for t in range(M))
        assert all(bilinear(ps[i],ps[j])==int(i^1==j)
                   for i in range(dim) for j in range(dim))

        def generator(t):
            x,z,_=jpa(t)
            return x,z,p(x&z)

        Gp=tuple(generator(a) for a in ps)
        Gr=tuple(generator(a) for a in rad)
        block=(0,0)
        for u in range(1<<dim):
            Pu=mult_group(Gp,u)
            weights=[]
            overlaps=[]
            for v in range(1<<c):
                t=lin(ps,u)^lin(rad,v)
                Q=pauli(Pu,mult_group(Gr,v))
                assert Q[:2]==jpa(t)[:2]
                shift,zz,q=Q
                weights.append(gmul(R[(loc_t[t]-q)&3],hat[v0^BV_all[t]]))
                overlaps.append(gsum(R[(Ap[x]+Bt[x^shift]+2*p(x&zz)+q)&3] for x in X))
            coeff=complex_fourier(weights)
            sector=complex_fourier(overlaps)
            num=gsum(gmul(a,b) for a,b in zip(coeff,sector))
            assert all(a%(1<<c)==0 for a in num)
            block=gadd(block,tuple(a>>c for a in num))
            project_count+=1<<c
        # A separate explicit regrouping of x,t without Pauli projectors.
        raw=gsum(gmul(R[(aa[x]+bb[x^v0^BV_all[t]]+q_at(x,t))&3],
                     hat[v0^BV_all[t]]) for x in X for t in range(M))
        assert block==raw
        compressed=gadd(compressed,block)
    assert direct==compressed
    assert len(set(ranks))==1
    r=ranks[0]
    # tau = direct * 2^(-2n-m/2); both squared bounds are exact integer tests.
    X=direct[0]**2+direct[1]**2
    assert X <= (1<<(4*n+m-s)) and X <= (1<<(4*n+m-r))
    return s,r,project_count


def main():
    rng=Random(20261129)
    cases=[]
    for a in range(1,4):
        for b in range(1,4):
            if a!=b:
                for m in range(3):
                    cases.append((2,m,(a,b)))
    for n in (1,3,4,5):
        for m in range(n+1):
            for _ in range(3):
                while True:
                    K=tuple(rng.randrange(1,1<<n) for _ in range(n))
                    if len({lin(K,x) for x in range(1<<n)})==1<<n:
                        break
                cases.append((n,m,K))
    pairs=set()
    N=0
    partial=0
    positive_both=0
    for n,m,K in cases:
        s,r,d=run(n,m,K,rng.randrange(1<<n),rng)
        pairs.add((s,r))
        N+=d
        partial+=m<n
        positive_both+=int(s>0 and r>0)
    assert any(s>0 for s,r in pairs) and any(r>0 for s,r in pairs)
    print("PASS triangles=%d nonflat_third=%d joint_positive=%d ranks=%d sectors=%d"
          % (len(cases),partial,positive_both,len(pairs),N))


if __name__=="__main__":
    main()
