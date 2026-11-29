#!/usr/bin/env python3
"""Exact normal-mode checker for a bounded-rank Clifford readout pencil."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import mul, parity, word


def sx(rows,x):
    return sum(parity(r&x)<<i for i,r in enumerate(rows))


def xor(vs):
    ans=0
    for v in vs:
        ans ^= v
    return ans


def rowrank(rows):
    B={}
    for w in rows:
        while w:
            j=w.bit_length()
            if j not in B:
                B[j]=w
                break
            w^=B[j]
    return len(B)


def basis(vs):
    S={0}
    B=[]
    for a in vs:
        if a not in S:
            B.append(a)
            S|={a^v for v in S}
    return B


def K(n,axes,z):
    return tuple(xor(a for a,t in axes if t&1 and parity(a&z) and a>>i&1)
                 for i in range(n))


def common_W(n,mats):
    W=set(range(1<<n))
    pairs=0
    for M in tuple(mats):
        if any(parity(w & sx(M,u)) for w,u in product(W,repeat=2)):
            W={w for w in W if sx(M,w)==0}
            pairs+=1
    assert all(not parity(w&sx(M,u)) for M in mats for w,u in product(W,repeat=2))
    return W,pairs


def reps(ambient,sub):
    have=set()
    ans=[]
    for a in ambient:
        if a not in have:
            ans.append(a)
            have|={a^u for u in sub}
    assert len(have)==len(ambient)
    return ans


def acc(values):
    out=[0]*4
    for v in values:
        out[v%4]+=1 if v%8<4 else -1
    return tuple(out)


def mul8(a,b):
    return tuple(sum(u*v*(1 if i+j<4 else -1)
                     for i,u in enumerate(a) for j,v in enumerate(b) if (i+j)%4==k)
                 for k in range(4))


def scale(a,s):
    return tuple(s*x for x in a)


def conjugate(a):
    return a[0],-a[3],-a[2],-a[1]


def phase(axes,p,y):
    x,z,k=p
    return (2*k+4*parity(x&(y^z))
            +sum(t*(1-2*parity(a&y)) for a,t in axes if parity(a&z)))%8


def pull(q,H,b):
    return mul(q,word(H,b))


def verify(n,axes,q,H,start_phase=None):
    d=len(H)
    pt=[pull(q,H,b) for b in range(1<<d)]
    z0=pt[0][1]
    Z=[p[1] for p in pt]
    zs=[z^z0 for z in Z]
    assert all(zs[u^v]==(zs[u]^zs[v]) for u,v in product(range(1<<d),repeat=2))
    ranks=[rowrank(K(n,axes,z)) for z in Z]
    def phase_plus(axes,p,y):
        return (phase(axes,p,y) +
                (0 if start_phase is None else 2*(start_phase(y)-start_phase(y^p[1]))))%8
    k=max(ranks)
    M=[K(n,axes,z0)]+[K(n,axes,Z[1<<j]^z0) for j in range(d)]
    W,it=common_W(n,M)
    c=n-(len(W).bit_length()-1)
    assert it<=2*k and c<=4*k*k
    Y=reps(list(range(1<<n)),W)
    BV={b for b in range(1<<d) if zs[b] in W}
    B=reps(list(range(1<<d)),BV)
    assert len(B)<=len(Y)==1<<c
    wb=basis(sorted(W))
    bb=basis(sorted(BV))
    found=[[] for _ in pt]
    for b0 in B:
        for y0 in Y:
            def vec(b):
                out=[]
                for w in wb:
                    dd=(phase_plus(axes,pt[b],y0^w)-phase_plus(axes,pt[b],y0))%8
                    assert dd in (0,4)
                    out.append(dd//4)
                return tuple(out)
            anchor=vec(b0)
            L=[tuple(a^b for a,b in zip(anchor,vec(b0^u))) for u in bb]
            q0=phase_plus(axes,pt[b0],y0)
            l=[(phase_plus(axes,pt[b0^u],y0)-q0)%8 for u in bb]
            qq={(i,j):(phase_plus(axes,pt[b0^u^v],y0)-q0-l[i]-l[j])%8
                for i,u in enumerate(bb) for j,v in enumerate(bb[:i])}
            assert all(x%2==0 for x in l) and all(x%4==0 for x in qq.values())
            for mask in range(1<<len(bb)):
                b=b0^xor(u for j,u in enumerate(bb) if mask>>j&1)
                lam=tuple(a^parity(sum(v<<j for j,v in enumerate(col))&mask)
                          for a,col in zip(anchor,zip(*L))) if bb else anchor
                assert vec(b)==lam
                actual=(q0+sum(x for j,x in enumerate(l) if mask>>j&1)
                        +sum(x for (i,j),x in qq.items()
                             if (mask>>i&1) and (mask>>j&1)))%8
                assert actual==phase_plus(axes,pt[b],y0)
                direct=acc(phase_plus(axes,pt[b],y0^w) for w in W)
                assert direct==((0,)*4 if any(lam) else scale(acc([actual]),len(W)))
                if not any(lam):
                    found[b].append(actual)
    good=[]
    for b,p in enumerate(pt):
        g=acc(phase_plus(axes,p,y) for y in range(1<<n))
        assert g==scale(acc(found[b]),len(W))
        mass=mul8(g,conjugate(g))
        assert mass==(0,)*4 or mass==(1<<(2*n-ranks[b]),0,0,0)
        good.append(mass[0]!=0)
    for j in range(d+1):
        for pre in range(1<<j):
            bs=[b for b in range(1<<d) if b% (1<<j)==pre]
            mass=acc(t-u for b in bs for t,u in product(found[b],repeat=2))
            direct=sum(mul8(v,conjugate(v))[0] for b in bs for v in
                       [acc(phase_plus(axes,pt[b],y) for y in range(1<<n))])
            assert scale(mass,len(W)**2)==(direct,0,0,0)
    return k,c,len(B),sum(good)


def main():
    rng=Random(237)
    trials=0
    while trials<240:
        n=rng.randrange(1,5)
        d=rng.randrange(5)
        pool=[(x,z,parity(x&z)+sg)
              for x,z,sg in product(range(1<<n),range(1<<n),(0,2))]
        axes=[]
        for j in range(rng.randrange(10)):
            w=rng.randrange(1,1<<n)
            if trials%3==0 and n>1:
                w&=3
            axes.append((w,rng.randrange(1,8)))
            if trials%5==0:
                axes.append((w,1))
        L=[rng.randrange(4) for j in range(n)]
        J={(i,j):rng.randrange(2) for i in range(n) for j in range(i)}
        def init(y):
            return (sum(t for i,t in enumerate(L) if y>>i&1)
                   +2*sum(t for (i,j),t in J.items() if y>>i&1 and y>>j&1))%4
        verify(n,axes,rng.choice(pool),rng.choices(pool,k=d),init if trials%2==0 else None)
        trials+=1
    n=7
    axes=[(1<<i,1) for i in range(n) for _ in range(2)]
    H=[(0,1<<i,0) for i in range(n)]
    q=(0,29,0)
    assert verify(n,axes,q,H)==(0,0,1,1)
    print("PASS: %d exact affine-pencil readouts, all prefix masses, "
          "rank-zero physical 128-sector example"%trials)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
