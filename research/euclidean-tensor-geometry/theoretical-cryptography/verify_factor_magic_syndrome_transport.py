#!/usr/bin/env python3
"""Exact signed Clifford transports and Bell-frame alignment replay."""
from itertools import product
from random import Random
from verify_factor_product_magic_width import rr, act
from verify_factor_redundant_magic_checks import comm, mul as pmul
from verify_factor_uniform_bell_readout import E, ZERO, cj, plus, mul, dots, weights

I=(0,0,0)


def rows(gs):
    R=[I]
    for q in gs:
        assert all(not comm(q,r) for r in R)
        R += [pmul(q,r) for r in R]
    assert len({r[:2] for r in R})==len(R)
    return R


def physical(x,z,s=0):
    return x,z,((x&z).bit_count()+s)%4


def clip(p,e):
    x,z,k=p
    x1=x^(e&z)
    a=k-(x&z).bit_count()+2*(x&e&~z).bit_count()
    return physical(x1,z,a)


def generate(n,d,rng):
    G=[]
    for _ in range(d):
        old={r[:2] for r in rows(G)}
        for tries in range(500):
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            a=physical(x,z,2*rng.randrange(2))
            if (x,z) not in old and not any(comm(a,b) for b in G):
                G.append(a)
                break
    assert len(G)==d
    return G


def orbit(n,G,b):
    W=rows(G)
    M={p[:2]:(h,p[2]) for h,p in enumerate(W)}
    U={x:(h,k) for (x,z),(h,k) in M.items() if z==0}
    D={}
    for e in range(1<<n):
        possible=all((e&z) in U for x,z,k in G)
        direct=all(clip(p,e)[:2] in M for p in G)
        assert possible==direct
        if not possible: continue
        y=0
        for i,p in enumerate(G):
            x,z,k=p
            bit=(e&z).bit_count()
            assert bit%2==0
            a,t=U[e&z]
            z1=(((b>>i)&1)^dots(a,b)^(t//2)^dots(e,x)^(bit//2))%2
            q=clip(p,e)
            h,pp=M[q[:2]]
            assert (q[2]-pp)%2==0
            z2=(dots(b,h)+(q[2]-pp)//2)%2
            assert z1==z2
            y|=z1<<i
        D[e]=y
    W0={e for e in D if all(not dots(e,x) for x in U)}
    for e,g,h in product(D,W0,W0):
        assert D[e]^D[e^g]^D[e^h]^D[e^g^h]==0
    # Verify all pure-X syndrome equations and each fiber's target set.
    for s in range(1<<len(G)):
        Q=[e for e in D if all(dots(e,x)==dots(s^b,h) for x,(h,k) in U.items())]
        if not Q: assert s not in D.values(); continue
        e0=Q[0]
        diff={D[e0]^D[e] for e in Q}
        assert len(diff)==1<<rr(diff)
        assert (s in D.values())==((s^D[e0]) in diff)
        assert set(Q)=={e0^x for x in W0}
    return D


def tophys(m,p):
    f,z,k=p
    a=(0,0,k)
    for mask,axis in ((f,"X"),(z,"Z")):
        for j in range(2*m):
            if not mask>>j&1: continue
            i=j//2
            if axis=="X":
                q=((2<<(2*i),0,0) if j%2 else (0,1<<(2*i),0))
            else:
                q=((0,3<<(2*i),0) if j%2 else (3<<(2*i),0,0))
            a=pmul(a,q)
    return a


def tobell(m,p):
    x,z,k=p
    f,t=0,0
    for i in range(m):
        xl,xr,zl,zr=x>>(2*i)&1,x>>(2*i+1)&1,z>>(2*i)&1,z>>(2*i+1)&1
        f|=((zl^zr)|((xl^xr)<<1))<<(2*i)
        t|=(xl|(zr<<1))<<(2*i)
    F=tophys(m,(f,t,0))
    assert F[:2]==p[:2]
    return f,t,(k-F[2])%4


def moment(m,A,s,p,D,W):
    f,z,k=p
    return (sum(w for i,w in enumerate(W) if act(A,i)==s),
            plus(mul(mul(u,cj(D[i^f])),E[(2*k+4*dots(z,i))%8])
                 for i,u in enumerate(D) if act(A,i)==act(A,i^f)==s))


def paired(m,A,b,p):
    D,W=weights(m)
    G=[tophys(m,(0,row,0)) for row in A]
    orb=orbit(2*m,G,b)
    prep=moment(m,A,b,p,D,W)
    aligned=set()
    vals={}
    for e,s in orb.items():
        p1=tobell(m,clip(tophys(m,p),e))
        # The specific endpoint choice in the theorem: hard-code light zero and
        # the heavy point for both heavy-light types.
        c=sum((0 if p1[0]>>(2*j)&3==2 else 1)<<(2*j) for j in range(m))
        vals[e]=s^act(A,c)
        R=moment(m,A,s,p1,D,W)
        assert prep==R
        if vals[e]==0:
            aligned.add(e)
            assert R[0]>0
            if R[1]!=ZERO:
                # Compare the sign with an independent summand from the chosen
                # endpoint where all coefficients align.
                f,z,k=p1
                phase=mul(mul(D[c],cj(D[c^f])),E[(2*k+4*dots(z,c))%8])
                assert phase[0] or phase[1]
                from verify_factor_uniform_bell_readout import sign
                assert sign(phase[0],phase[1])==sign(R[1][0],R[1][1])
    assert all(vals[e]^vals[g]^vals[e^g]^vals[0]==0 for e,g in product(orb,repeat=2))
    return len(orb),aligned,prep


def main():
    rng=Random(253)
    generic=0
    for n in range(1,6):
        for _ in range(20):
            d=rng.randrange(n+1)
            generic+=len(orbit(n,generate(n,d,rng),rng.randrange(1<<d)))
    bell=0
    for m in range(1,4):
        for _ in range(25):
            d=rng.randrange(m+1)
            while True:
                A=[rng.randrange(1<<(2*m)) for j in range(d)]
                if rr(A)==d: break
            f=rng.choice([u for u in range(1<<(2*m)) if act(A,u)==0])
            z=rng.randrange(1<<(2*m))
            k=(f&z).bit_count()%4
            count,_,_=paired(m,A,rng.randrange(1<<d),(f,z,k))
            bell+=count
    count,success,(mass,mp)=paired(2,[1,4],2,(0,9,0))
    assert 0 not in success and 1 in success
    assert mp==(mass,0,0,0)
    D,W=weights(2)
    assert moment(2,[1,4],0,(0,9,0),D,W)[1]==ZERO
    print(f"PASS {generic} general masks; {bell+count} exact Bell transports; strict one-branch gap example")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
