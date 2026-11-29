#!/usr/bin/env python3
"""Exact replay of single/pair fusion of unbiased product-magic checks."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity
from verify_factor_projected_magic_stabilizers import (
    closure, group, magic, proj, q_from_local, sign,
)


def unit(m):
    return (0,1<<(m//2)) if m%2 else (1<<(m//2),0)


def all_paulis(m):
    for loc in product(range(4),repeat=m):
        yield q_from_local(loc)


def rank(vals):
    G={0}
    for v in vals:
        if v not in G:
            G|={u^v for u in G}
    return len(G).bit_length()-1


def sign_y(t):
    return 1 if t in (1,3) else -1


def sign_z(t):
    return 1 if t in (1,7) else -1


def pair_stab(h,ts):
    mask=h[0]
    inds=[i for i in range(len(ts)) if mask>>i&1]
    if len(inds)==1:
        return closure([h]),None
    j,l=inds
    yj,yl=sign_y(ts[j]),sign_y(ts[l])
    zj,zl=sign_z(ts[j]),sign_z(ts[l])
    v=[0]*len(ts)
    v[j]=3
    if (1-h[2])*yj*yl*zj*zl==1:
        v[l]=2
        sg=yj*zl
    else:
        v[l]=3
        sg=yj*yl
    g=sign(q_from_local(v),sg)
    return closure([h,g]),g


def squeeze(x,inds):
    return sum((x>>j&1)<<r for r,j in enumerate(inds))


def strip(Q,fr,keep,S):
    x,z,k=Q
    a,b=x&fr,z&fr
    p=(a&b).bit_count()%4
    local=(a,b,p)
    if local in S:
        sg=0
    elif sign(local,-1) in S:
        sg=2
    else:
        return None
    return squeeze(x,keep),squeeze(z,keep),(k-p+sg)%4


def scale(a,extra):
    u,v=a
    for _ in range(extra):
        u,v=2*v,u
    return u,v


def fuse(ts,H,h,check=True):
    m=len(ts)
    fr=h[0]
    keep=[i for i in range(m) if not(fr>>i&1)]
    live=[ts[i] for i in keep]
    S,g=pair_stab(h,ts)
    active=[x for x in H if any(comm(x,s) for s in S)]
    P=active[0] if active else None
    H0=[x for x in H if all(not comm(x,s) for s in S)]
    R={strip(u,fr,keep,S) for u in H0}
    assert None not in R and len(H0)==2*len(R)
    assert all(magic(q,live)==(0,0) for q in R if q!=(0,0,0))
    assert rank(q[1] for q in R)<=rank(q[1] for q in H)
    if check:
        # Exhaust every full-state Pauli and compare normalized readout.
        for q in all_paulis(m):
            Q=q
            if P is not None:
                axis=mul(P,g)
                if comm(axis,Q):
                    Q=sign(mul(axis,Q),-1)
            clean=strip(Q,fr,keep,S)
            a=proj(q,ts,H)
            b=(0,0) if clean is None else proj(clean,live,R)
            assert a==scale(b,len(ts)-len(live))
    return live,R,int(P is not None)


def classify():
    rng=Random(591)
    n=0
    for m in range(1,5):
        for h in all_paulis(m):
            if not(h[0]&~h[1]):
                continue
            ts=rng.choices((1,3,5,7),k=m)
            h=sign(h,rng.choice((1,-1)))
            H=closure([h])
            size=sum(proj(q,ts,H) in (unit(m),scale((-1,0),m)) for q in all_paulis(m))
            assert size==(4 if h[1]==0 and h[0].bit_count()==2 else 2)
            n+=1
    return n


def excisions():
    rng=Random(235)
    trial=metrics=anti=0
    for m in range(1,6):
        paulis=list(all_paulis(2))
        for i in range(14):
            ps=rng.choices(paulis,k=m)
            ts=rng.choices((1,3,5,7),k=m)
            H,_=group(ps)
            while True:
                elig=[q for q in H if q[1]==0 and 1<=q[0].bit_count()<=2]
                if not elig:
                    break
                ts,H,r=fuse(ts,H,rng.choice(elig))
                anti+=r
                metrics+=1
            trial+=1
    # Distinct stage: second X-pair only appears after first projection.
    H,_=group([(1,0,0),(1,2,0),(2,0,0),(2,0,2)])
    ts=[1]*4
    assert rank(q[1] for q in H)==1
    assert [q for q in H if q[1]==0 and q[0].bit_count()==2]==[(12,0,2)]
    ts,H,r=fuse(ts,H,(12,0,2))
    assert r==0 and (3,0,0) in H and len(H)==2
    ts,H,r=fuse(ts,H,(3,0,0))
    assert not ts and H=={(0,0,0)} and r==0
    return trial,metrics,anti


def main():
    classifications=classify()
    cases,fusions,anti=excisions()
    print("PASS: %d rank-one classifications; %d circuits; "
          "%d exact full-Pauli fusion replays (%d coherent check removals); 2-stage cascade"
          %(classifications,cases,fusions,anti))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
