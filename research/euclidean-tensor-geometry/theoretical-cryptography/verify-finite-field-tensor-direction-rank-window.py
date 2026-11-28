#!/usr/bin/env python3
"""Exact binary fixtures for tensor-direction kernel laws."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product


def span(vecs):
    S={0}
    for x in vecs:
        if x not in S:
            S|={x^y for y in S}
    return frozenset(S)


def rank(vecs):
    return len(span(vecs)).bit_length()-1


@lru_cache(None)
def subspaces(d):
    carry={frozenset({0})}
    queue=list(carry)
    for U in queue:
        for v in range(1<<d):
            if v in U:
                continue
            V=U|{u^v for u in U}
            if V not in carry:
                carry.add(V)
                queue.append(V)
    return sorted(carry, key=lambda x:(len(x),sorted(x)))


def dim(S):
    return len(S).bit_length()-1


def tens(v,u,t):
    out=0
    j=0
    while v:
        if v&1:
            out|=u<<(t*j)
        v>>=1
        j+=1
    return out


def check_equalities():
    alls=lefts=0
    for vs,weights,den in (((1,2,3),(2,2,2),3),((1,1,2,3),(1,1,3,3),4)):
        for t in (1,2,3):
            bases=subspaces(t)
            for L in product(bases,repeat=len(vs)):
                rd=rank(tens(v,u,t) for v,M in zip(vs,L) for u in M)
                av=sum(k*dim(M) for k,M in zip(weights,L))
                assert rd*den>=av
                assert (rd*den==av)==all(M==L[0] for M in L)
                alls+=1
            for S in subspaces(2*t):
                L=[frozenset(u for u in range(1<<t) if tens(v,u,t) in S) for v in vs]
                av=sum(k*dim(M) for k,M in zip(weights,L))
                assert dim(S)*den>=av
                if dim(S)*den==av:
                    assert all(M==L[0] for M in L)
                    assert S==span(tens(v,u,t) for v in (1,2) for u in L[0])
                lefts+=1
    return alls,lefts


def J(t,d):
    if t>d:
        return 0
    p=1
    for j in range(t):
        p*=2**d-2**j
    return p


def xor(vectors):
    out=0
    for v in vectors:
        out^=v
    return out


def apply(cols,x):
    return xor(v for k,v in enumerate(cols) if x>>k&1)


def moment_fixture():
    vs=(1,2,3)
    m=(1,1,2)
    n=2
    brute=[Q(0)]*4
    for C in product(range(1<<n),repeat=sum(m)):
        K=[tens(v,g,n) for v,g in zip((1,2,3,3),C)]
        d=len(K)-rank(K)
        for t in range(len(brute)):
            brute[t]+=Q(J(t,d),2**(n*sum(m)))
    for t,vv in enumerate(brute):
        model=Q(0)
        for L in product(subspaces(t),repeat=len(vs)):
            if rank(u for G in L for u in G)!=t:
                continue
            d=rank(tens(v,u,t) for v,G in zip(vs,L) for u in G)
            term=Q(1,2**(n*d))
            for G,c in zip(L,m):
                term*=J(dim(G),c)
            model+=term
        assert vv==model
    return brute


def marked_fixture():
    # Two prefix covectors pick the first and second copy coordinates.
    # The suffix has one shared line e1+e2 above its diagonal projection.
    hist=[{} for _ in (1,2)]
    pairs=0
    for A in product(range(8),repeat=2):
        for B in product(range(8),repeat=2):
            D=[a^b for a,b in zip(A,B)]
            for t in (1,2):
                if any(D[:t]):
                    continue
                y=tuple(x&3 for x in B[:t])
                hist[t-1][y]=hist[t-1].get(y,0)+1
                pairs+=1
    for t in (1,2):
        assert len(hist[t-1])==4**t
        assert set(hist[t-1].values())=={2**t * 8**(2*(2-t))}
    return pairs


def subset_moment_fixture():
    tests=0
    target=subspaces(2)
    for d in (0,1,2,3):
        images={Z:0 for Z in target}
        cumulative={Z:0 for Z in target}
        tuples={t:[v for v in product(range(1<<d),repeat=t) if rank(v)==t]
                for t in range(d+1)}
        for cols in product(range(4),repeat=d):
            I=span(cols)
            images[I]+=1
            for Z in target:
                e=dim(frozenset(x for x in range(1<<d) if apply(cols,x) in Z))
                cumulative[Z]+=(e==d)
                for t in range(d+1):
                    for s in range(t+1):
                        brute=sum(all(apply(cols,x) in Z for x in v[:s])
                                  for v in tuples[t])
                        ana=J(s,e)*2**(s*(t-s))*J(t-s,d-s)
                        assert brute==ana
                        tests+=1
        recovered={}
        for Z in target:
            recovered[Z]=cumulative[Z]-sum(c for Y,c in recovered.items() if Y<Z)
        assert recovered==images
    return tests


def two_layer_identity():
    tests=0
    for a,b,c,d in product(range(4),repeat=4):
        # F^2 copy coordinates, each of three directions rank one.
        A=[a,b<<2]
        B=[0,d|(d<<2)]
        D=[c,d]
        total=A+[B[i]|(D[i]<<4) for i in range(2)]
        z=0
        for x in range(4):
            if apply(D,x)==0 and apply(B,x) in span(A):
                z+=1
        pred=2-rank(A)+(z.bit_length()-1)
        assert 4-rank(total)==pred
        tests+=1
    return tests


if __name__=="__main__":
    print("tensor equality / annihilator types:",check_equalities())
    print("exact finite right moments:",moment_fixture())
    print("uniform shared-spill tuples:",marked_fixture())
    print("marked count and subspace inversion:",subset_moment_fixture())
    print("two-layer nullity identities:",two_layer_identity())
