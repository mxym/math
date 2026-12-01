"""Gate-only visibility certificate and minimal color-covariant width survey."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
from collections import Counter
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary Python without -O")


def canon(A):
    return tuple(sorted(tuple(sorted(T)) for T in A))


def legs(S):
    return {tuple(sorted(e)) for T in S for e in combinations(T,2)}


def relabel(A,S):
    return canon(tuple(tuple(S[i] for i in T) for T in A))


def sq(S):
    return tuple(S[S[i]] for i in range(len(S)))


def cycles(n,k):
    return tuple(3*(i//3)+(i+1)%3 if i<3*k else i for i in range(n))


def covariant(A,S):
    return A,relabel(A,S),relabel(A,sq(S))


def pairlinear(M):
    A,B,C=map(legs,M)
    return not (A&B or B&C or A&C)


def partitions(U):
    if not U:
        yield ()
    else:
        for P in combinations(U[1:],2):
            for R in partitions(tuple(x for x in U[1:] if x not in P)):
                yield (U[:1]+P,)+R


def centralizer(n,k):
    return [tuple(3*x[i//3]+(i+v[i//3])%3 for i in range(3*k))
        + tuple(3*k+j for j in w)
        for x in permutations(range(k)) for v in product(range(3),repeat=k)
        for w in permutations(range(n-3*k))]


def bank_orbits(n,k):
    S=cycles(n,k)
    Fset={A for A in partitions(tuple(range(n))) if pairlinear(covariant(A,S))}
    N=len(Fset)
    G=centralizer(n,k)
    assert len(set(G))==len(G)
    assert all(all(P[S[i]]==S[P[i]] for i in range(n)) for P in G)
    O=[]
    while Fset:
        a=min(Fset)
        cl={relabel(a,P) for P in G}
        assert cl<=Fset
        Fset-=cl
        O.append((a,len(cl)))
    assert sum(q for _,q in O)==N
    return S,len(G),N,O


def color_preserving_wire_group(M):
    """Each independent permutation of row/column triple labels forces the third."""
    m=len(M[0])
    I=[{x:i for i,T in enumerate(A) for x in T} for A in M]
    R=[tuple(L[x] for L in I) for x in range(3*m)]
    D={(a,b):(c,i) for i,(a,b,c) in enumerate(R)}
    assert len(D)==3*m
    G=[]
    for P,Q in product(list(permutations(range(m))),repeat=2):
        Z=[None]*m;V=[]
        for a,b,c in R:
            d=D.get((P[a],Q[b]))
            if d is None or Z[c] not in (None,d[0]):
                break
            Z[c]=d[0]
            V.append(d[1])
        else:
            if len(set(Z))==m:
                Pwire=tuple(V)
                assert all(relabel(A,Pwire)==A for A in M)
                G.append(Pwire)
    return G


def third_motif(A,B,C,t):
    a_id={i:g for g,T in enumerate(A) for i in T}
    b_id={i:T for T in B for i in T}
    u,v=next(tuple(i for i in T if i!=t) for T in C if t in T)
    Bu=set(b_id[u])-{u}
    Bv=set(b_id[v])-{v}
    left=[i for i in Bu if a_id[i]==a_id[v]]
    right=[i for i in Bv if a_id[i]==a_id[u]]
    if not left or not right:
        return F(1,4)
    a,=left
    c,=right
    b,=Bu-{a}
    d,=Bv-{c}
    if a_id[t] in (a_id[b],a_id[d]):
        return F(1,4)
    return F(1,4)-F(1,128 if a_id[b]==a_id[d] else 256)


def walsh(v):
    v=v[:]
    h=1
    while h<len(v):
        for a in range(0,len(v),2*h):
            for j in range(a,a+h):
                x,y=v[j],v[j+h]
                v[j],v[j+h]=x+y,x-y
        h*=2
    return v


def dense_small(M,n,dmax):
    """Only for the finite examples, never either frozen schedule."""
    N=1<<n
    assert n<=15 and dmax<=4
    v=[1]*N
    Ds=[[sum(1<<i for i in T) for T in A] for A in M]
    for j in range(dmax):
        for x in range(N):
            v[x]*=(-1)**sum(x&T==T for T in Ds[j%3])
        v=walsh(v)
        sq=[x*x for x in v]
        den=N**(j+2)
        assert sum(sq)==den
        yield [F(den-2*sum(x for i,x in enumerate(sq) if i>>w&1),den) for w in range(n)]


def gap(b,S):
    return max(abs(b[i]-b[P[i]]) for P in (S,sq(S)) for i in range(len(S)))


def verify():
    assert sum(1 for _ in partitions(tuple(range(12))))==15400
    answer={
        3:[(972,1,1,F(25,1024)),(324,12,12,F(0))],
        4:[(486,4,4,F(5,1024)),(648,12,12,F(0)),(162,12,12,F(0))],
    }
    for k in (3,4):
        S,g,n,O=bank_orbits(12,k)
        assert g in (972,1944) and n==1296
        row=[]
        for A,size in O:
            M=covariant(A,S)
            W=color_preserving_wire_group(M)
            orbit_sizes={len({P[w] for P in W}) for w in range(12)}
            assert len(orbit_sizes)==1
            b=list(dense_small(M,12,4))
            assert all(b[i]==[f]*12 for i,f in enumerate([F(1,2),F(0),F(1,4)]))
            assert b[2]==[third_motif(*M,t) for t in range(12)]
            row.append((size,len(W),orbit_sizes.pop(),gap(b[3],S)))
        assert row==answer[k]
        print("12 wires, three-cycles",k,"centralizer size",g,"valid",n,"class results",row)
    # Independent exact evolution of the gate-only motif on a different 15-wire word.
    S=cycles(15,4)
    A=canon(((1,3,5),(4,10,12),(2,7,13),(0,9,14),(6,8,11)))
    M=covariant(A,S)
    assert pairlinear(M)
    b=[third_motif(*M,t) for t in range(15)]
    assert b==list(dense_small(M,15,3))[-1]
    assert gap(b,S)==F(1,128)
    assert {x:b.count(x) for x in set(b)}=={F(1,4):11,F(63,256):2,F(31,128):2}
    # Extra independent random legal controls at a non-frozen width.
    r=Random(2026120105)
    hist=Counter()
    for _ in range(5):
        M=[]
        forbid=set()
        while len(M)<3:
            p=list(range(15))
            r.shuffle(p)
            T=canon(tuple(tuple(p[i:i+3]) for i in range(0,15,3)))
            E=legs(T)
            if not E&forbid:
                M.append(T)
                forbid|=E
        b=[third_motif(*M,t) for t in range(15)]
        assert b==list(dense_small(M,15,3))[-1]
        hist.update(b)
    print("depth-three motif positives in one covariant and five random independent 15-wire controls:",hist)
    print("No pulse reachability, long wait, frozen circuit, or .05 certification claimed.")


if __name__=="__main__":
    verify()
