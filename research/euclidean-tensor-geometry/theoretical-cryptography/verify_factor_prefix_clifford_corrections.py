#!/usr/bin/env python3
"""Exact finite checks of the prefix-Clifford correction rule (stdlib)."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import (
    combine, comm, commuting_heis, heis, mul, parity, rank_factor,
)


def phase_axis(p, j):
    return p[0],p[1],(p[2]+j)%4


def span(vs):
    s={0}
    for v in vs:
        s |= {u^v for u in s}
    return s


def label(p, n):
    return p[0] | (p[1]<<n)


def relation(axes, out, e, n):
    for i, p in enumerate([*axes, out]):
        z=0
        for j,q in enumerate(axes[:i]):
            if e>>j&1 and comm(p,q):
                z ^= label(q,n)
        if z:
            return False
    return True


def row_space(axes):
    return span(sum(comm(p,q)<<j for j,q in enumerate(axes) if i<j)
                for i,p in enumerate(axes))


def stab_space(axes, n):
    return span(sum(comm((0,1<<i,0),p)<<j for j,p in enumerate(axes))
                for i in range(n))


def signed_prefix(axes, ts, e, tau, out):
    """Actual step-by-step Clifford action on each axis, not the closed phase."""
    m=len(axes)
    got=0
    for i, p in enumerate([*axes,out]):
        current=p
        for j in range(i):
            if e>>j&1 and comm(axes[j],current):
                angle=((1-2*(tau>>j&1))*ts[j])%4
                current=mul(phase_axis(axes[j],angle),current)
        if current[:2]!=p[:2]:
            return None
        assert (current[2]-p[2])%4 in (0,2)
        got |= ((current[2]-p[2])%4//2)<<i
    return (got&((1<<m)-1))^e,got>>m


def closed_phase(axes, ts, e, tau, out):
    m=len(axes)
    got=0
    for i,p in enumerate([*axes,out]):
        a=(0,0,0)
        for j in reversed(range(i)):
            q=axes[j]
            if (e>>j&1) and comm(p,q):
                a=mul(a,phase_axis(q,((1-2*(tau>>j&1))*ts[j])%4))
        assert a[:2]==(0,0) and a[2] in (0,2)
        got |= (a[2]//2)<<i
    return (got&((1<<m)-1))^e,got>>m


def polar_row(axes, e, f):
    return sum(parity(sum(comm(p,q)<<j for j,q in enumerate(axes[:i])) & e & f)<<i
               for i,p in enumerate(axes))


def make_profiles(axes,ts,out,n,rng):
    m=len(axes)
    R=row_space(axes)
    T=stab_space(axes,n)
    A={r^t for r,t in product(R,T)}
    profile={}
    for e in range(1<<m):
        got=signed_prefix(axes,ts,e,0,out)
        assert (got is not None)==relation(axes,out,e,n)
        if not relation(axes,out,e,n):
            continue
        assert got==closed_phase(axes,ts,e,0,out)
        for tau in rng.sample(sorted(A),k=min(4,len(A))):
            assert got==signed_prefix(axes,ts,e,tau,out)
        profile[e]=got
    assert len(set(b for b,_ in profile.values()))==len(profile)
    for e,f in product(profile,repeat=2):
        a,b,c=profile[e][0],profile[f][0],profile[e^f][0]
        assert a^b^c==polar_row(axes,e,f)
        assert a^b^c in R
        if a in A and b in A:
            assert c==a^b
            assert profile[e^f][1]==(profile[e][1]^profile[f][1])
    opts={}
    for e,(b,sg) in profile.items():
        if b in A:
            for c in range(1<<n):
                t=sum(comm((0,c,0),p)<<i for i,p in enumerate(axes))
                if b^t in R:
                    opts.setdefault(b^t,set()).add(sg ^ parity(c&out[0]))
    assert len(opts) and (len(opts)&(len(opts)-1))==0
    return R,T,opts


def check_readout(axes,ts,out,n,rng):
    R,T,opts=make_profiles(axes,ts,out,n,rng)
    m=len(axes)
    val=heis(axes[::-1],ts[::-1],out)
    if any(signs=={0,1} for signs in opts.values()):
        assert val==(0,0)
    else:
        for b, ss in opts.items():
            s=1-2*next(iter(ss))
            for tau in rng.sample(sorted(R),k=min(4,len(R))):
                tp=[t*(1-2*(tau>>i&1))%8 for i,t in enumerate(ts)]
                tb=[t*(1-2*((tau^b)>>i&1))%8 for i,t in enumerate(ts)]
                x,y=heis(axes[::-1],tp[::-1],out)
                assert heis(axes[::-1],tb[::-1],out)==(s*x,s*y)
        rows,_,X,Z,r=rank_factor(axes[::-1])
        ext=[combine(p,q,n) for p,q in zip(axes[::-1],zip(X,Z,[0]*m))]
        vs=[]
        for v in range(1<<r):
            b=sum(parity(X[m-1-i]&v)<<i for i in range(m))
            if b in opts:
                vs.append((v,next(iter(opts[b]))))
        assert len(vs)==len(opts)
        support=[v for v in range(1<<r) if all(parity(v&u)==s for u,s in vs)]
        assert len(support)*len(vs)==(1<<r)
        parts=[0,0]
        for v in range(1<<r):
            a,b=commuting_heis(ext,ts[::-1],combine(out,(v,0,0),n))
            if v not in support:
                assert (a,b)==(0,0)
            else:
                parts[0]+=a
                parts[1]+=b
        assert tuple(parts)==val
    return len(opts)//len(R&T),val


def main():
    rng=Random(230)
    reps,nz,improved=0,0,0
    for n in (1,2,3):
        paulis=[(x,z,parity(x&z)+k)
                for x,z,k in product(range(1<<n),range(1<<n),(0,2))
                if x or z]
        for m in range(8):
            for _ in range(14):
                a=rng.choices(paulis,k=m)
                t=rng.choices((1,3,5,7),k=m)
                v,val=check_readout(a,t,rng.choice(paulis),n,rng)
                reps += 1
                nz += (val!=(0,0))
                improved += (v>1)
    # Anticommuting pair has old d=1 yet all its ancillary outcomes are corrected.
    assert check_readout([(1,0,0),(0,1,0)],[1,1],(0,1,0),1,rng)==(2,(0,1))
    # Strict saving without even one rotation individually removable.
    p=[(2,3,1),(1,1,1),(0,7,0),(6,1,0),(3,4,0),(5,6,1),(6,5,1)]
    o=(4,0,0)
    assert check_readout(p,[1]*7,o,3,rng)==(2,(4,0))
    R,T,opts=make_profiles(p,[1]*7,o,3,rng)
    assert len(R)//len(R&T)==4 and len(R)//len(opts)==2
    for i in range(7):
        a,b=heis((p[:i]+p[i+1:])[::-1],[1]*6,o)
        assert (2*b,a)!=(4,0)
    # Exact nonlinear sign across two 4-word relations intersecting at one axis.
    p=[(1|(x<<1),0,0) for x in (0,1,2,3,4,8,12)] + [(0,1,0)]
    o=(0,1,0)
    e,f=0b00001111,0b01110001
    B,C=(signed_prefix(p,[1]*8,g,0,o)[0] for g in (e,f))
    D=signed_prefix(p,[1]*8,e^f,0,o)[0]
    assert B^C^D==(1<<7)
    # Each nonfinal toggle is obstructed by the next anticommuting axis.
    p=[(1,0,0) if j%2==0 else (0,1,0) for j in range(7)]
    assert all(not relation(p,(0,1,0),e,1) for e in range(1,1<<7))
    print("PASS: %d exact prefix/phase/coset/expectation tests, %d nonzero, "
          "%d strict support savings; both linear and nonlinear examples"
          %(reps,nz,improved))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
