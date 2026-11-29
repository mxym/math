#!/usr/bin/env python3
"""Brute-force complete labeled distance laws on small exact examples."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, perm, prod

def gadget(v, checks):
    groups=[[(i,(0,)),(i,(1,))] for i in range(v)]
    for j,R in enumerate(checks):
        groups.append([(v+j,z) for z in product((0,1),repeat=len(R))
                       if sum(z)%2==0])
    pts=[p for g in groups for p in g]
    M=[]
    for a,x in pts:
        row=[]
        for b,y in pts:
            if (a,x)==(b,y):
                row.append(0)
                continue
            c,d=sorted((a,b))
            val=1
            if c<v<=d and c in checks[d-v]:
                if a>b:
                    val+=y[0]^x[checks[d-v].index(c)]
                else:
                    val+=x[0]^y[checks[d-v].index(c)]
            row.append(val)
        M.append(row)
    return pts,groups,M

def dist_tv(M, tuples, A, B, k):
    signed=defaultdict(int)
    positions=list(combinations(range(k),2))
    for t in product(tuples,repeat=k):
        v=prod(A[i] for i in t)-prod(B[i] for i in t)
        if v:
            atom=tuple(M[t[i]][t[j]] for i,j in positions)
            signed[atom]+=v
    assert all(not v or v*(-1)**a.count(2)>0 for a,v in signed.items())
    return Fraction(sum(abs(v) for v in signed.values()),2*sum(A)**k)

def exact_denominator_gram(M):
    # Strict positivity on the centered subspace by integral entrywise norm.
    n=len(M)
    q=8*n
    sq=[[0 if i==j else (q+v-1)**2 for j,v in enumerate(row)]
        for i,row in enumerate(M)]
    assert all(sq[i][j]==sq[j][i] for i in range(n) for j in range(n))
    bound=max(abs(sq[i][j]-(0 if i==j else q*q))
              for i in range(n) for j in range(n))
    assert 2*n*bound<q*q
    return q

def expected(groups, checks, t, flip):
    flips=set(flip)
    rows=[set(R) for R in checks]
    mass=[]
    for k in range(1,len(rows)+1):
        for J in combinations(range(len(rows)),k):
            odd=set()
            for j in J:
                odd^=rows[j]
            if odd<=t and len(odd&flips)%2:
                U=set().union(*(rows[j] for j in J))
                size=len(U)+len(J)
                num=prod(len(groups[j]) for j in U)
                num*=prod(len(groups[len(groups)-len(rows)+j]) for j in J)
                mass.append((size,num,len(odd)))
    if not mass:
        return None,None,0
    L=min(x[0] for x in mass)
    n=sum(map(len,groups))
    total=sum(Fraction(factorial(L)*num,n**L*2**card)
              for cost,num,card in mass if cost==L)
    return L,total,sum(cost==L for cost,_,_ in mass)

def main():
    cases=[
        (2,((0,1),),{0,1},{0},3,1),
        (3,((0,1,2),),{0,1,2},{1},4,1),
        (3,((0,1,2),),{0,1,2},{0,2},None,0),
        (3,((0,1,2),),{1},{1},None,0),
        (3,((0,1),(1,2)),{0,2},{0},5,1),
        (5,((0,1,2),(0,3,4)),{0,1,2,3,4},{0},4,2),
    ]
    tuple_counts=0
    heads=[]
    for v,checks,T,s,L,count in cases:
        pts,G,M=gadget(v,checks)
        assert len(pts)==sum(map(len,G))
        q=exact_denominator_gram(M)
        assert q>0
        A=[(3 if x[0]==0 else 1) if a in T else 2 for a,x in pts]
        B=[4-w if a in s else w for w,(a,_) in zip(A,pts)]
        assert sorted(A)==sorted(B)
        ell,tv,howmany=expected(G,checks,T,s)
        assert (ell,howmany)==(L,count)
        for k in range(1, (L or 4)+1):
            got=dist_tv(M,range(len(pts)),A,B,k)
            tuple_counts+=len(pts)**k
            assert got == (tv if k==L else 0)
        heads.append(str(tv))
    print("Exact full-law panels / ordered iid tuples:",len(cases),tuple_counts)
    print("First total variations:",", ".join(heads))


def lift(M,u):
    labels=list(range(len(M)))+[u]
    return [[0 if i==j else 1 if a==b else M[a][b]
             for j,b in enumerate(labels)] for i,a in enumerate(labels)]

def pair_distance(M,N,k,injective):
    signed=defaultdict(int)
    pairs=list(combinations(range(k),2))
    count=0
    for A,s in ((M,1),(N,-1)):
        words=permutations(range(len(A)),k) if injective else product(range(len(A)),repeat=k)
        for t in words:
            atom=tuple(A[t[i]][t[j]] for i,j in pairs)
            signed[atom]+=s
            count+=1
    assert all(not v or v*(-1)**a.count(2)>0 for a,v in signed.items())
    return Fraction(sum(abs(v) for v in signed.values()),count),count

def clone_panels():
    pts,G,M=gadget(3,((0,1),(0,1,2)))
    i,j=pts.index((2,(0,))),pts.index((2,(1,)))
    A,B=lift(M,i),lift(M,j)
    n=len(A)
    assert n==len(M)+1
    assert all(a[:-1]==b[:-1]==r for a,b,r in zip(A[:-1],B[:-1],M))
    for Q,u in ((A,i),(B,j)):
        assert Q[-1][u]==1
        assert all(Q[-1][v]==Q[u][v] for v in range(n-1) if v!=u)
        exact_denominator_gram(Q)
    tails=[]
    count=0
    for k in range(1,6):
        iid,nu=pair_distance(A,B,k,False)
        inj,sig=pair_distance(A,B,k,True)
        count+=nu+sig
        if k<5:
            assert iid==inj==0
        if k==5:
            assert iid==Fraction(factorial(k)*2*2*2*4,n**k)
            assert inj==iid*n**k/perm(n,k)
            tails=[str(iid),str(inj)]
    print("False-twin iid/injective tuples:",count)
    print("False-twin first iid / deck total variation:",", ".join(tails))

if __name__=="__main__":
    main()
    clone_panels()
