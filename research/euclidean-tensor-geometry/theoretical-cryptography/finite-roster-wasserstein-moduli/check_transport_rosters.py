#!/usr/bin/env python3
"""Exact transport-tree roster and weighted cost checks."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from math import lcm


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def connected(n,edges):
    seen={0}
    while True:
        nxt=seen|{u for u,v in edges if v in seen}|{v for u,v in edges if u in seen}
        if nxt==seen:
            return len(seen)==n
        seen=nxt


def trees(a,b):
    for E in combinations(((i,a+j) for i in range(a) for j in range(b)),a+b-1):
        if connected(a+b,E):
            yield E


def margins(x,a,b):
    A=list(x[:a-1]); A.append(1-sum(A))
    B=list(x[a-1:]); B.append(1-sum(B))
    return A+B


def flow(a,b,E,x):
    vals=margins(x,a,b)
    F={}
    for u,v in E:
        S={u}
        while True:
            T=S|{i for i,j in E if j in S and (i,j)!=(u,v)}|{j for i,j in E if i in S and (i,j)!=(u,v)}
            if T==S:
                break
            S=T
        F[u,v]=sum(vals[i] if i<a else -vals[i] for i in S)
    assert [sum(z for e,z in F.items() if j in e) for j in range(a+b)]==vals
    return F


def forms_of_tree(a,b,E):
    n=a+b-2
    z=flow(a,b,E,[0]*n)
    ys=[flow(a,b,E,[int(i==j) for j in range(n)]) for i in range(n)]
    return [(c,)+tuple(y[e]-c for y in ys) for e,c in z.items()]


def solve(rows):
    M=[list(map(Q,row[1:]))+[-Q(row[0])] for row in rows]
    for j in range(len(M)):
        k=next((i for i in range(j,len(M)) if M[i][j]),None)
        if k is None:
            return None
        M[j],M[k]=M[k],M[j]
        size=M[j][j]
        M[j]=[x/size for x in M[j]]
        for i,row in enumerate(M):
            if i != j:
                p=row[j]
                M[i]=[a-p*b for a,b in zip(row,M[j])]
    return tuple(row[-1] for row in M)


def vertex_set(a,b,Es):
    n=a+b-2
    simplex=[tuple([0]+[int(i==j) for i in range(n)]) for j in range(n)]
    simplex += [(1,)+(-1,)*(a-1)+(0,)*(b-1),(1,)+(0,)*(a-1)+(-1,)*(b-1)]
    forms=list(set(simplex+sum([forms_of_tree(a,b,E) for E in Es],[])))
    out=set()
    for I in combinations(forms,n):
        v=solve(I)
        if v is not None and all(c+dot(r,v)>=0 for c,*r in forms):
            out.add(v)
    return sorted(out)


def main():
    rng=Random(320817)
    polytopes=vertices=checks=weights=degenerate=denom=0
    ARR={(Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)),(Q(1),Q(1)),(Q(1,2),Q(1,2))}
    R=[(0,1,0),(0,0,1),(-1,1,0),(-1,0,1),(0,1,-1),(-1,1,1)]
    assert {x for I in combinations(R,2) if (x:=solve(I)) is not None and all(0<=z<=1 for z in x)}==ARR
    for a,b in ((2,2),(2,3),(3,3)):
        ts=list(trees(a,b))
        for m in range(1,4):
            for _ in range(18):
                Es=[rng.choice(ts) for j in range(m)]
                V=vertex_set(a,b,Es)
                assert V
                for v in V:
                    n=a+b-2
                    q=lcm(*(x.denominator for x in v))
                    assert q*q<=n**n
                    denom+=1
                    if a==b==2:
                        assert v in ARR
                polytopes+=1
                vertices+=len(V)
                costs=[{e:Q(rng.randrange(15),9) for e in E} for E in Es]
                fl=[[flow(a,b,E,v) for E in Es] for v in V]
                cmin=min(x for row in fl for F in row for x in F.values() if x>0)
                assert all(x>=0 for row in fl for F in row for x in F.values())
                degenerate+=sum(x==0 for row in fl for F in row for x in F.values())
                for _ in range(4):
                    taus=[rng.randrange(1,13) for v in V]
                    t=[Q(s,sum(taus)) for s in taus]
                    A=tuple(sum(s*v[j] for s,v in zip(t,V)) for j in range(a+b-2))
                    O=[flow(a,b,E,A) for E in Es]
                    rates=[max(D[e] for F,D in zip(row,costs) for e,x in F.items() if x>0)
                           for row in fl]
                    assert max(rates)==max(D[e] for F,D in zip(O,costs) for e,x in F.items() if x>0)
                    for p in (1,2,3,6):
                        tot=sum(x*D[e]**p for F,D in zip(O,costs) for e,x in F.items())
                        alt=sum(s*sum(x*D[e]**p for F,D in zip(row,costs) for e,x in F.items())
                                for s,row in zip(t,fl))
                        assert tot==alt and tot>=cmin*sum(s*r**p for s,r in zip(t,rates))
                        checks+=1
                    weights+=1
    print(f"Tree intersections / rational vertices / degenerate edge masses: {polytopes} / {vertices} / {degenerate}")
    print(f"Roster mixtures / exact powered cost inequalities / denominator rows: {weights} / {checks} / {denom}")
    print("PASS complete two-by-two arrangement")


if __name__=="__main__":
    main()
