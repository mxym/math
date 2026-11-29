#!/usr/bin/env python3
"""Replay for nonenumerative search of rare affine rank-two checks."""
from itertools import combinations, product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, mul, parity
from verify_factor_bounded_rank_readout_pencil import K, basis, phase, pull, rowrank, xor
from verify_factor_variation_rank_projected_state import coords, folded_h


def rowdiag(rows):
    return sum((r>>j&1)<<j for j,r in enumerate(rows))


def affine(B):
    if not B:
        return None,[]
    y=min(B)
    U=basis(sorted(v^y for v in B))
    assert set(B)=={y^v for v in coords(U)}
    return y,U


def cross(U,V,n):
    return tuple((U if V>>j&1 else 0) ^ (V if U>>j&1 else 0) for j in range(n))


def eval_q(axes,ps,b,y):
    k=phase(axes,ps[b],y)
    assert k in (0,4)
    return k//4


def low_assignment(U):
    for j in range(4):
        for vv in combinations(U,j):
            yield xor(vv)


def find_all(n,axes,ps,d):
    B=range(1<<d)
    KK=[K(n,axes,h[1]) for h in ps]
    D={b for b in B if rowdiag(KK[b])==0}
    Ds=[phase(axes,ps[b],0)//2%2 if b in D else None for b in B]
    assert all(phase(axes,ps[b],0)%2==0 for b in D)
    assert all(Ds[b^v]==(Ds[b]^Ds[v]) for b,v in product(D,repeat=2))
    E={b for b in D if Ds[b]==0}
    assert all((b in E)==all(phase(axes,ps[b],y)%4==0 for y in range(1<<n)) for b in B)
    assert affine(E)[0]==0

    rare={b for b in E if rowrank(KK[b])==2
          and sum(eval_q(axes,ps,b,y)==0 for y in range(1<<n))==(1<<(n-2))}
    all_found=set()
    charts=0
    nonempty=0
    for i in range(n):
        rowset={KK[b][i] for b in E}
        assert affine(rowset)[0]==0
        t=len(rowset).bit_length()-1
        assert len(rowset)==1<<t
        for U in rowset-{0}:
            j=(U&-U).bit_length()-1
            A={b for b in E if KK[b][i]==U and KK[b]==cross(U,KK[b][j],n)}
            p,V=affine(A)
            if p is None:
                continue
            charts+=1
            assert all(rowrank(KK[b])==2 for b in A)
            assert all(not parity(U&ps[v][1]) for v in coords(V))
            Cs={b:eval_q(axes,ps,b,0) for b in A}
            Li={b:sum((eval_q(axes,ps,b,1<<k)^Cs[b]^((U>>k&1)&(KK[b][j]>>k&1)))<<k
                      for k in range(n)) for b in A}
            def project(w):
                return w^(U if w>>j&1 else 0)
            for u,v in product(coords(V),repeat=2):
                assert project(Li[p]^Li[p^u]^Li[p^v]^Li[p^u^v])==0
            for beta in (0,1):
                S={b for b in A if project(Li[b]^(KK[b][j] if beta else 0))==0}
                root,Ubas=affine(S)
                if root is None:
                    continue
                nonempty+=1
                sc={b:Cs[b]^(beta*((Li[b]>>j&1)^(beta*(KK[b][j]>>j&1)))) for b in S}
                witness=next((root^w for w in low_assignment(Ubas) if sc[root^w]),None)
                target={b for b in S if sc[b]}
                assert (witness is not None)==bool(target)
                if witness is not None:
                    assert witness in rare
                all_found |= target
    assert all_found==rare
    return charts,nonempty,len(rare)


def hard_basis_demo(m):
    n=5*m
    axes=[]
    for k in range(m):
        a,b,c,d,e=(1<<(5*k+j) for j in range(5))
        for x,y,z in [(a,b,c),(b,d,e)]:
            axes += [(x,-1),(y,-1),(z,-1),(x^y,1),(x^z,1),(y^z,1),(x^y^z,-1)]
        # Clifford quadratic de (mod eight coefficient 4 = two copies of 2de).
        axes += [(d,-2),(e,-2),(d^e,2)]
    phase_masks=[1<<(5*i) for i in range(m)]
    coded=[3,5,7] + [1^(1<<i) for i in range(3,m)]
    assert rowrank(coded)==m
    signed=[(0,xor(v for i,v in enumerate(phase_masks) if h>>i&1),2*parity(h)) for h in coded]
    assert all(rowrank(K(n,axes,h[1]))>=4 for h in signed)
    for s in range(1<<m):
        h=pull((0,0,0),signed,s)
        kk=K(n,axes,h[1])
        assert rowdiag(kk)==0 and phase(axes,h,0)%4==0
        if rowrank(kk)==2:
            block=next(i for i,v in enumerate(phase_masks) if h[1]&v)
            tiny=range(1<<5)
            assert sum(eval_q(axes,[h],0,y<<(5*block))==0 for y in tiny)==8
    assert all(rowrank(K(n,axes,z))<=2 for z in phase_masks)


def main():
    rng=Random(241)
    cases=charts=systems=hits=0
    for n in range(2,6):
        pool=[(x,z,(x&z).bit_count()%4) for x,z in product(range(1<<n),repeat=2)]
        for i in range(48):
            A=[(rng.randrange(1<<n),rng.randrange(8)) for j in range(rng.randrange(18))]
            # Include some strictly cubic signs to produce more nontrivial candidates.
            if i%4==0 and n>=3:
                a,b,c=1,2,4
                A=[(a,-1),(b,-1),(c,-1),(a^b,1),(a^c,1),(b^c,1),(a^b^c,-1)]
            ds=rng.randrange(n+1)
            H=folded_h(n,ds,rng,pool)
            if i%4==0 and n>=3 and ds>0:
                H[0]=(0,1,2)
                H=H[:1]+[h for h in H[1:] if not comm(H[0],h) and h[1]!=1]
                ds=len(H)
            ps=[pull((0,0,0),H,b) for b in range(1<<ds)]
            assert all(not comm(p,q) for p,q in product(H,repeat=2))
            # Exclude conflicting signed identity in this synthetic test.
            if (0,0,2) in ps:
                continue
            a,b,c=find_all(n,A,ps,ds)
            cases+=1
            charts+=a
            systems+=b
            hits+=c
    hard_basis_demo(3)
    hard_basis_demo(5)
    print("PASS: %d exact subgroups, %d rank-two charts, %d affine filters, "
          "%d rare checks, two hidden-basis families"%(cases,charts,systems,hits))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
