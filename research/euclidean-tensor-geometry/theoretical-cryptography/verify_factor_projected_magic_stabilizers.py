#!/usr/bin/env python3
"""Exact replay for stabilizer discovery after bounded-rank magic projection."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import comm, heis, mul, parity, word


def q_from_local(loc):
    x=sum(int(c in (1,3))<<i for i,c in enumerate(loc))
    z=sum(int(c in (2,3))<<i for i,c in enumerate(loc))
    return x,z,loc.count(3)%4


def sign(q,sg):
    return q[0],q[1],(q[2]+2*int(sg==-1))%4


def magic(p,ts):
    x,z,k=p
    if x&~z:
        return 0,0
    assert (k-x.bit_count())%2==0
    s=1-((k-x.bit_count())%4)
    for i,t in enumerate(ts):
        if not(z>>i&1):
            continue
        s *= (1 if t in (1,3) else -1) if x>>i&1 else (1 if t in (1,7) else -1)
    d=len(ts)-z.bit_count()
    w=s*(1<<(d//2))
    return (0,w) if d%2 else (w,0)


def proj(p,ts,G):
    if any(comm(p,g) for g in G):
        return 0,0
    vals=[magic(mul(p,g),ts) for g in G]
    return tuple(sum(pair[j] for pair in vals) for j in (0,1))


def from_action(m,t,phase):
    k=phase(0)%4
    z=0
    for i in range(m):
        d=(phase(1<<i)-k)%4
        assert d in (0,2)
        z|=(d//2)<<i
    assert all((k+2*parity(z&a))%4==phase(a)%4 for a in range(1<<m))
    return t,z,k


def group(ps):
    m=len(ps)
    # Exact Gram-action route, separate from the Clifford construction in the proof.
    data=[word(ps,a) for a in range(1<<m)]
    G=[]
    for t in range(1<<m):
        if data[t][0]==0:
            Q=from_action(m,t,lambda a:data[a][2]-data[a^t][2])
            assert mul(Q,Q)==(0,0,0)
            G.append(Q)
    assert all(mul(p,q) in G for p,q in product(G,repeat=2))
    assert all(t==0 or (t&-t)&~z for t,z,k in G)  # first nonzero slot is X-only
    return G,data


def closure(gs):
    span={(0,0,0)}
    for g in gs:
        if g not in span:
            assert all(not comm(g,h) for h in span)
            span|={mul(g,h) for h in span}
            assert (0,0,2) not in span
    return span


def templates(blocks,limit,order=0):
    if order==len(blocks):
        yield []
        return
    n=len(blocks[order])
    for y in range(min(n,limit)+1):
        for z in range(min(n-y,limit-y)+1):
            for rest in templates(blocks,limit-y-z,order+1):
                yield [(0,)*(n-y-z)+(2,)*z+(3,)*y]+rest


def find_all(ts,G):
    m=len(ts)
    k=len(G).bit_length()-1
    ty={}
    for i,t in enumerate(ts):
        key=(t,tuple((x>>i&1,z>>i&1) for x,z,ph in G))
        ty.setdefault(key,[]).append(i)
    blocks=list(ty.values())
    goal=(0,1<<(m//2)) if m%2 else (1<<(m//2),0)
    neg=tuple(-x for x in goal)
    gen=G[:]
    nt=0
    for inst in templates(blocks,2*k):
        loc=[0]*m
        for nodes,v in zip(blocks,inst):
            for i,j in zip(nodes,v):
                loc[i]=j
        q=q_from_local(loc)
        expect=proj(q,ts,G)
        if expect not in (goal,neg):
            continue
        nt+=1
        gen.append(sign(q,1 if expect==goal else -1))
        # Generate the orbit span via two-position Pauli differences.
        for nodes,v in zip(blocks,inst):
            labels=sorted(set(v))
            for a,b in product(labels,repeat=2):
                if a>=b:
                    continue
                i=nodes[0]
                for j in nodes[1:]:
                    u=list(v)
                    u.remove(a)
                    u.remove(b)
                    p=loc[:]
                    p[i],p[j]=a,b
                    for w,s in zip((w for w in nodes if w not in (i,j)),u):
                        p[w]=s
                    A=q_from_local(p)
                    p[i],p[j]=p[j],p[i]
                    B=q_from_local(p)
                    assert proj(A,ts,G)==proj(B,ts,G)==expect
                    gg=mul(A,B)
                    assert proj(gg,ts,G)==goal
                    gen.append(gg)
    return closure(gen),nt


def cross_check(ps,ts,n):
    m=len(ps)
    G,dp=group(ps)
    goal=(0,1<<(m//2)) if m%2 else (1<<(m//2),0)
    neg=tuple(-x for x in goal)
    assert proj((0,0,0),ts,G)==goal
    got,ct=find_all(ts,G)
    want=set()
    for loc in product(range(4),repeat=m):
        q=q_from_local(loc)
        v=proj(q,ts,G)
        if v in (goal,neg):
            want.add(sign(q,1 if v==goal else -1))
    assert got==want
    # Pull back an actual physical Pauli, comparing the entire data expectation.
    for loc in product(range(4),repeat=n):
        o=q_from_local(loc)
        lifts=[t for t,v in enumerate(dp) if v[0]==o[0]]
        if lifts:
            t=lifts[0]
            V=from_action(m,t,lambda a:dp[a][2]+o[2]+2*parity(o[1]&dp[a][0])-dp[a^t][2])
            assert all(not comm(V,h) for h in G)
            v=proj(V,ts,G)
        else:
            v=(0,0)
        assert v==heis(ps,ts,o)
    return ct


def main():
    rng=Random(234)
    count=templates_found=0
    for n in (1,2,3):
        axes=[q_from_local(list(loc)) for loc in product(range(4),repeat=n)]
        for m in range(6):
            for _ in range(6):
                ps=rng.choices(axes,k=m)
                ts=rng.choices((1,3,5,7),k=m)
                templates_found+=cross_check(ps,ts,n)
                count+=1
    assert cross_check([(1,0,0),(1,2,0)],[1,1],2)>1
    assert heis([(1,0,0),(1,2,0)],[1,1],(1,1,1))==(2,0)
    print("PASS: %d exact complete stabilizer and physical-readout checks, "
          "%d successful orbit templates, extra Y example"%(count,templates_found))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
