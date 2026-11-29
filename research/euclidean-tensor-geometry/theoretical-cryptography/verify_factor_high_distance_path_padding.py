#!/usr/bin/env python3
"""Exact replay for Reed-Muller replacement and projection-support inflation."""
from itertools import combinations, product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, parity


def columns(level):
    r=3*level+1
    mon=[sum(1<<j for j in S) for d in range(1,level+1)
         for S in combinations(range(r),d)]
    vals=[sum(int((x&s)==s)<<j for j,s in enumerate(mon))
          for x in range(1<<r)]
    return r,mon,vals


def binary_rank(vs):
    st={}
    for v in vs:
        while v:
            k=v.bit_length()
            if k not in st:
                st[k]=v
                break
            v^=st[k]
    return len(st)


def kernel(cols):
    piv={}
    out=[]
    for i,u in enumerate(cols):
        v=1<<i
        while u:
            key=u.bit_length()
            if key not in piv:
                piv[key]=u,v
                break
            b,z=piv[key]
            u^=b
            v^=z
        if not u:
            out.append(v)
    return out


def xor(vals):
    z=0
    for v in vals:
        z^=v
    return z


def eval_matrix(rows,a):
    return sum(parity(r&a)<<j for j,r in enumerate(rows))


def width(axes):
    rows=[sum(comm(p,q)<<j for j,q in enumerate(axes[:i]))
          for i,p in enumerate(axes)]
    K=kernel([p[0] for p in axes])
    return (rows,K,binary_rank(rows),binary_rank(eval_matrix(rows,e) for e in K))


def full_code_checks():
    rng=Random(194)
    n=0
    for s in (1,2,3):
        r,mon,tags=columns(s)
        assert tags[0]==0 and len(set(tags))==len(tags)
        nc=len(mon)
        cov=[(1<<nc)|v for v in tags]
        degree=s+1
        assert xor(cov[x] for x in range(1<<degree))==0
        assert xor(cov[x^(1<<degree)] for x in range(1<<degree))==0
        if s==1:
            for d in range(1,1<<degree):
                assert all(xor(cov[x] for x in a) for a in combinations(range(1<<r),d))
        fm=[0]+mon
        # Every first/second/third inclusion-exclusion term has divisible measure.
        for j in range(1,4):
            if s<=2:
                pick=combinations(fm,j)
            else:
                pick=(rng.sample(fm,j) for _ in range(500))
            for a in pick:
                mask=0
                for u in a:
                    mask|=u
                assert (1<<(r-mask.bit_count()+j-1))%8==0
        for bit in range(2):
            coefficients=range(1<<nc) if s==1 else [rng.getrandbits(nc) for x in range(30)]
            for a in coefficients:
                wt=sum(parity(v&a)^bit for v in tags)
                assert wt%8==0
                for ang in (1,3,5,7):
                    whole=ang*((1<<r)-2*wt)
                    removed=ang*(1-2*bit)
                    assert whole%16==0 and (-(whole-removed)-removed)%16==0
                    n+=1
    return n


def test(axes,n,lev):
    r,mon,tags=columns(lev)
    g=1<<(lev+1)
    M=len(tags)-1
    m=len(axes)
    w=len(mon)
    full=[(p[0] | (tag<<(n+w*i)),p[1],p[2])
          for i,p in enumerate(axes) for tag in tags[1:]]
    F,K,er,ed=width(axes)
    f,k,rr,dd=width(full)
    assert (er,ed)==(rr,dd)
    assert len(full)-len(k)==w*m + m-len(K)
    masks=[((1<<M)-1)<<(M*j) for j in range(m)]
    for i in range(len(full)):
        j=i//M
        assert f[i]==xor(masks[k] for k in range(j) if F[j]>>k&1)
    for e in [*k,(xor(k[::2])),xor(k)]:
        B=sum(parity(e&mask)<<j for j,mask in enumerate(masks))
        assert xor(p[0] for j,p in enumerate(axes) if B>>j&1)==0
        image=eval_matrix(F,B)
        assert eval_matrix(f,e)==xor(masks[j] for j in range(m) if image>>j&1)
    low_tag_xor=sum(1<<(x-1) for x in range(1,g))
    explicit_lift=lambda e: xor(low_tag_xor<<(M*j) for j in range(m) if e>>j&1)
    for B in [*K,xor(K)]:
        e=explicit_lift(B)
        assert e.bit_count()==(g-1)*B.bit_count()
        assert xor(p[0] for j,p in enumerate(full) if e>>j&1)==0
        image=eval_matrix(F,B)
        z=eval_matrix(f,e)
        assert (z|e).bit_count()==M*image.bit_count()+(g-1)*(B&~image).bit_count()
    if m:
        pick=sum(1<<((x^g)-1) for x in range(g))
        assert xor(p[0] for j,p in enumerate(full) if pick>>j&1)==0
        assert eval_matrix(f,pick)==0 and pick.bit_count()==g


def main():
    n=full_code_checks()
    rng=Random(236)
    t=0
    for q in (1,2,3):
        axes=[(x,z,parity(x&z)+k)
              for x,z,k in product(range(1<<q),range(1<<q),(0,2))]
        for m in range(7):
            for run in range(6):
                test(rng.choices(axes,k=m),q,1)
                t+=1
        for m in (1,2):
            test(rng.choices(axes,k=m),q,2)
            t+=1
    print("PASS: %d exact eigenphase checks (levels 1--3), %d rank/lift/support tests"
          %(n,t))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
