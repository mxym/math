#!/usr/bin/env python3
"""Exact checks of coherent kernel peeling, including long-support checks."""
from itertools import product
from random import Random
from verify_factor_redundant_magic_checks import comm, mul, single
from verify_factor_product_magic_width import rr

I=(0,0,0)


def group(gs):
    h={I}
    for g in gs:
        assert all(not comm(g,p) for p in h)
        h |= {mul(g,p) for p in h}
    return h


def weight(p):
    return (p[0]|p[1]).bit_count()


def physical(x,z,s=0):
    return x,z,((x&z).bit_count()+s)%4


def decode(a,B):
    return sum(((a>>i)&1)<<j for j,i in enumerate(B))


def encode(a,B):
    return sum(((a>>j)&1)<<i for j,i in enumerate(B))


def choose_core(H,e):
    J=0
    count=0
    while True:
        W=[p[0]|p[1] for p in H if 0<((p[0]|p[1])&~J).bit_count()<=4*(J.bit_count()+2*e+6)]
        if not W: break
        J|=min(W)
        count+=1
    assert count<=e and J.bit_count()<=(2*e+6)*(5**e-1)
    return J,{p for p in H if not ((p[0]|p[1])&~J)}


def expectation(n,H,p):
    if any(comm(h,p) for h in H): return (0,0)
    q=[single(n,mul(p,h),0,0) for h in H]
    return sum(x for x,y in q),sum(y for x,y in q)


def core_stab(n,J,H0):
    ids=[i for i in range(n) if J>>i&1]
    j=len(ids)
    H={(decode(x,ids),decode(z,ids),k) for x,z,k in H0}
    scale=1<<((j+1)//2)
    S=set()
    for x,z in product(range(1<<j),repeat=2):
        p=physical(x,z)
        u=expectation(j,H,p)
        if u in ((scale,0),(-scale,0)):
            S.add((encode(x,ids),encode(z,ids),(p[2]+2*(u[0]<0))%4))
    return S


def turn(q,hg,direction):
    if not comm(q,hg): return q
    x,z,k=mul(q,hg)
    return x,z,(k+2*direction)%4


def apply(q,DS,direction):
    for p in DS: q=turn(q,p,direction)
    return q


def cut_log_rank(labels,A,n):
    t=[p[0]|(p[1]<<n) for p in labels]
    MA=A|(A<<n)
    return rr([v&MA for v in t])+rr([v&~MA for v in t])-rr(t)


def big(r,s,rng,tail=130):
    n=2*r+s+r*tail
    H0gens=[physical(3<<(2*i),0) for i in range(r)]
    H0gens += [physical(1<<(2*r+i),0) for i in range(s)]
    P=[physical(1<<(2*i),((1<<tail)-1)<<(2*r+s+i*tail),
                rng.choice((0,2))) for i in range(r)]
    H=group(H0gens+P)
    GG=[physical(1<<(2*i),3<<(2*i)) for i in range(r)]
    assert len(H)==1<<(2*r+s)
    assert all(p==I or p[0]&~p[1] for p in H)
    J,H0=choose_core(H,2*r+s)
    assert J==(1<<(2*r+s))-1 and H0==group(H0gens)
    S=core_stab(n,J,H0)
    assert S==group(H0gens+GG) and len(S)==len(H)
    assert {p for p in H if not any(comm(q,p) for q in S)}==H0
    DS=[mul(h,g) for h,g in zip(P,GG)]
    assert all(p[2]%2==1 for p in DS)  # exactly one local anticommuting factor
    assert {apply(q,DS,1) for q in S}==H
    checked=0
    for _ in range(160):
        seed=rng.choice(tuple(sorted(S)))
        for j in rng.sample(range(2*r+s,n),rng.randrange(6)):
            seed=mul(seed,physical(rng.randrange(2)<<j,1<<j))
        w=apply(seed,DS,1)
        assert expectation(n,H,w)==expectation(n,H0,seed)
        assert expectation(n,H,physical(w[0]^1,w[1]))==expectation(n,H0,apply(physical(w[0]^1,w[1]),DS,0))
        checked+=2
    # Combine with genuine nonlocal additional checks: an ordinary graph-state
    # stabilizer on some outside sites. Compare the exact cut ranks.
    B=sorted(rng.sample(range(2*r+s,n),20))
    extra=[]
    for j,a in enumerate(B):
        b=[B[(j+1)%len(B)],B[(j-1)%len(B)]]
        extra.append(physical(1<<a,sum(1<<i for i in b)))
    C0=H0gens+GG+extra
    C1=[apply(p,DS,1) for p in C0]
    for _ in range(100):
        A=rng.randrange(1<<n)
        assert abs(cut_log_rank(C0,A,n)-cut_log_rank(C1,A,n))<=2*r
    return checked


def small(rng):
    positives=0
    for n in (2,3,4,5):
        for _ in range(24):
            K=rng.randrange(1,n+1)
            H={I}
            for __ in range(K):
                for ___ in range(100):
                    p=physical(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(2)*2)
                    Q={mul(p,h) for h in H}
                    if all(not comm(p,q) for q in H) and not H&Q and all(q[0]&~q[1] for q in Q):
                        H|=Q
                        break
            e=len(H).bit_length()-1
            if not e: continue
            S=core_stab(n,(1<<n)-1,H)
            if len(S)!=len(H): continue
            largest=[]
            goal=1<<(((n+1)//2)-1)
            alts={(x,z) for x,z,k in H}
            for x,z in product(range(1<<n),repeat=2):
                if (x,z) in alts or (x,z)!=min((x^u,z^v) for u,v in alts): continue
                p=physical(x,z)
                a,b=expectation(n,H,p)
                if (a,b) in ((0,goal),(0,-goal)): largest.append(p)
            # A disjoint-edge full-size set by itself implies pure single-site
            # marginals after a Clifford; no numerical moment comparisons.
            if len(largest)!=2*(n-e) or any(sum(comm(p,q) for q in largest)!=1 for p in largest): continue
            J,H0=choose_core(H,e)
            Hc={p for p in H if not any(comm(q,p) for q in core_stab(n,J,H0))}
            assert H0==Hc
            positives+=1
    return positives


def main():
    rng=Random(248)
    check=sum(big(r,s,rng) for r,s in ((1,0),(1,1),(2,0),(3,1)))
    cases=small(rng)
    assert cases>0
    print(f"PASS {check} exact coherent moment comparisons, 400 cut checks, "
          f"{cases} independent complete toy product signatures")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
