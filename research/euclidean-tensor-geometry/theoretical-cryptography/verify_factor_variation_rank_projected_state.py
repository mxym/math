#!/usr/bin/env python3
"""Exact checker for variation-rank chart states and dense-spectrum readout."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity
from verify_factor_bounded_rank_readout_pencil import (
    K, acc, basis, common_W, conjugate, mul8, phase, pull, reps, rowrank, scale, xor,
)


def coords(a):
    u=[0]
    for v in a:
        u += [t^v for t in u]
    return u


def extract_qf(vals):
    assert vals
    s=len(vals).bit_length()-1
    q=vals[0]
    l=[(vals[1<<j]-q)%8 for j in range(s)]
    t=[((i,j),(vals[(1<<i)^(1<<j)]-q-l[i]-l[j])%8) for i in range(s) for j in range(i)]
    assert all(x%2==0 for x in l) and all(v%4==0 for _,v in t)
    out=[(q+sum(v for j,v in enumerate(l) if mask>>j&1)
             +sum(v for (i,j),v in t if (mask>>i&1) and (mask>>j&1)))%8
         for mask in range(len(vals))]
    assert out==vals
    return out


def check_ray(raw):
    non={x:a for x,a in raw.items() if a!=(0,0,0,0)}
    if not non:
        return 0
    y=min(non)
    span=basis(sorted(x^y for x in non))
    assert {y^u for u in coords(span)}==set(non)
    a=non[y]
    rr=[]
    for v in coords(span):
        b=non[y^v]
        phase=[z for z in range(0,8,2) if mul8(a,acc([z]))==b]
        assert len(phase)==1
        rr+=phase
    extract_qf(rr)
    return 1


def addB(bucket,point,phase):
    bucket.setdefault(point,[]).append(phase)


def charts(n,axes,q,H):
    m=len(H)
    pt=[pull(q,H,b) for b in range(1<<m)]
    Z=[p[1]^pt[0][1] for p in pt]
    Kdir=[K(n,axes,Z[1<<j]) for j in range(m)]
    W,it=common_W(n,Kdir)
    u=max(rowrank(K(n,axes,z)) for z in Z)
    c=n-(len(W).bit_length()-1)
    assert c<=u*u and it<=u
    BV={b for b,zz in enumerate(Z) if zz in W}
    B=reps(list(range(1<<m)),BV)
    return pt,W,BV,B,c


def verify(n,axes,H,Q,U,y0,ip):
    """Support U+y0, with supplied stabilizer phase ip on ambient coordinates."""
    m=len(H)
    rays=0
    pt,W,BV,B,c=charts(n,axes,(0,0,0),H)
    sup={y^y0 for y in U}
    star={}
    actual={}
    for b0 in B:
        for y in reps(list(range(1<<n)),W):
            allowed=sorted(w^y for w in W if w^y in sup)
            if not allowed:
                continue
            z=allowed[0]
            ww=coords(basis(a^z for a in allowed))
            bb=coords(basis(sorted(BV)))
            p=phase
            f=[(p(axes,pt[b^b0],w^z)+2*ip(w^z))%8 for b in bb for w in ww]
            pfit=extract_qf(f)
            raw={}
            for j,b in enumerate(bb):
                for i,w in enumerate(ww):
                    target=w^z^pt[b^b0][1]
                    val=pfit[j*len(ww)+i]
                    addB(raw,target,val)
                    addB(star,target,val)
            rays += check_ray({p:acc(fs) for p,fs in raw.items()})
    for b in range(1<<m):
        for y in sup:
            addB(actual,y^pt[b][1],(phase(axes,pt[b],y)+2*ip(y))%8)
    assert {p:acc(fs) for p,fs in star.items()}=={p:acc(fs) for p,fs in actual.items()}

    # Readout-only chart uses QH instead; keep high-rank constant pencil.
    pt,W,BV,B,c=charts(n,axes,Q,H)
    for b0 in B:
        for y in reps(list(range(1<<n)),W):
            bb=coords(basis(sorted(BV)))
            ww=coords(basis(sorted(W)))
            extract_qf([phase(axes,pt[b^b0],w^y) for b in bb for w in ww])
    return rays


def folded_h(n,m,rng,pool):
    b=[(0,1<<j,2*rng.randrange(2)) for j in range(m)]
    for p in rng.choices(pool,k=5):
        b=[mul((p[0],p[1],(p[2]+1)%4),q) if comm(p,q) else q for q in b]
    assert all(not comm(p,q) for p,q in product(b,repeat=2))
    return b


def dense_bent(m):
    n=4*m+1
    A=[]
    for i in range(m):
        a,b,c=1,1<<(i+1),1<<(i+m+1)
        A += [(a,-1),(b,-1),(c,-1),(a^b,1),(a^c,1),(b^c,1),(a^b^c,-1)]
    H=[(1<<i,1<<(i+2*m),0) for i in range(1,2*m+1)]
    Q=(0,1,0)
    P,W,BV,B,c=charts(n,A,Q,H)
    assert c==0 and rowrank(K(n,A,1))==2*m
    got=[]
    for b,q in enumerate(P):
        a=acc(phase(A,q,y) for y in range(1<<n))
        assert mul8(a,conjugate(a))==(1<<(2*n-2*m),0,0,0)
        assert a==scale((1,0,0,0),(-1 if parity((b>>m)&b) else 1)*(1<<(n-m)))
        got.append(a)
    assert tuple(sum(a[j] for a in got) for j in range(4))==(1<<n,0,0,0)


def main():
    rng=Random(238)
    cases=rays=0
    for n in range(1,5):
        paulis=[(x,z,parity(x&z)+2*sg) for x,z,sg in
                product(range(1<<n),range(1<<n),(0,1))]
        for j in range(42):
            d=rng.randrange(n+1)
            A=[(rng.randrange(1<<n),rng.randrange(8)) for i in range(rng.randrange(12))]
            if j%3==0:
                A=[(v^((v>>1)<<1),t) for v,t in A]
            H=folded_h(n,d,rng,paulis)
            U=coords(basis(rng.choices(list(range(1<<n)),k=rng.randrange(n+1))))
            ql=[rng.randrange(4) for _ in range(n)]
            qq={(i,j):rng.randrange(2) for i in range(n) for j in range(i)}
            def ip(y):
                return (sum(t for i,t in enumerate(ql) if y>>i&1)
                        +2*sum(t for (i,j),t in qq.items() if y>>i&1 and y>>j&1))%4
            rays+=verify(n,A,H,rng.choice(paulis),U,rng.randrange(1<<n),ip)
            cases+=1
    for m in (1,2):
        dense_bent(m)
    print("PASS: %d variation-pencil circuits, %d nonzero exact chart stabilizer rays, "
          "two dense bent spectra"% (cases,rays))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
